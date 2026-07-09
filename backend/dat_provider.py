"""从 dat 文件直接聚合大屏数据（MySQL 不可用时的回退方案）"""

import csv
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from functools import lru_cache

from config import DAT_FILES

TZ_CN = timezone(timedelta(hours=8))


def _load_tsv(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


@lru_cache(maxsize=1)
def _data():
    hosts = _load_tsv(DAT_FILES['host'])
    pref = _load_tsv(DAT_FILES['pref'])
    disk = _load_tsv(DAT_FILES['disk'])
    return hosts, pref, disk


def _now_iso() -> str:
    return datetime.now(tz=TZ_CN).isoformat()


def _latest_pref(mod: str) -> dict[str, float]:
    latest: dict[str, tuple[int, float]] = {}
    for row in _data()[1]:
        if row['mod'] != mod:
            continue
        ts = int(row['ts'])
        hostid = row['hostid']
        val = float(row['value'])
        if hostid not in latest or ts > latest[hostid][0]:
            latest[hostid] = (ts, val)
    return {k: v[1] for k, v in latest.items()}


def _latest_disk_util() -> dict[str, float]:
    latest: dict[str, tuple[int, float]] = {}
    for row in _data()[2]:
        if not row['mod'].endswith('_util'):
            continue
        ts = int(row['ts'])
        hostid = row['hostid']
        val = float(row['value'])
        key = hostid
        if key not in latest or ts > latest[key][0]:
            latest[key] = (ts, val)
    return {k: v[1] for k, v in latest.items()}


def _host_map() -> dict[str, dict]:
    return {h['hostid']: h for h in _data()[0]}


def build_summary() -> dict:
    hosts = _data()[0]
    cpu_map = _latest_pref('cpu_usage')
    disk_map = _latest_disk_util()
    avg_cpu = round(sum(cpu_map.values()) / len(cpu_map), 2) if cpu_map else 0
    avg_disk = round(sum(disk_map.values()) / len(disk_map), 2) if disk_map else 0
    alert_count = sum(1 for v in cpu_map.values() if v >= 80) + sum(
        1 for v in disk_map.values() if v >= 90
    )

    pref = _data()[1]
    first_ts = min(int(r['ts']) for r in pref if r['mod'] == 'cpu_usage')
    first_vals = [float(r['value']) for r in pref if r['mod'] == 'cpu_usage' and int(r['ts']) == first_ts]
    prev_cpu = round(sum(first_vals) / len(first_vals), 2) if first_vals else avg_cpu

    return {
        'metrics': [
            {'key': 'hosts', 'label': '监控主机数', 'value': len(hosts), 'unit': '台', 'trend': 0, 'icon': 'hosts'},
            {'key': 'cpu', 'label': '平均CPU使用率', 'value': avg_cpu, 'unit': '%', 'trend': round(avg_cpu - prev_cpu, 1), 'icon': 'cpu'},
            {'key': 'disk', 'label': '平均磁盘利用率', 'value': avg_disk, 'unit': '%', 'trend': round(avg_disk - 50, 1), 'icon': 'disk'},
            {'key': 'alerts', 'label': '告警主机数', 'value': alert_count, 'unit': '台', 'trend': -alert_count if alert_count else 0, 'icon': 'health'},
        ],
        'updatedAt': _now_iso(),
    }


def build_trend() -> list[dict]:
    buckets: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    for row in _data()[1]:
        if row['mod'] not in ('cpu_usage', 'mem_used'):
            continue
        hour = datetime.fromtimestamp(int(row['ts']) / 1000, tz=TZ_CN).strftime('%m-%d %H:00')
        buckets[hour][row['mod']].append(float(row['value']))

    result = []
    for hour in sorted(buckets.keys())[:24]:
        b = buckets[hour]
        result.append({
            'time': hour,
            'cpuUsage': round(sum(b.get('cpu_usage', [0])) / max(len(b.get('cpu_usage', [1])), 1), 2),
            'memUsed': round(sum(b.get('mem_used', [0])) / max(len(b.get('mem_used', [1])), 1), 0),
        })
    return result


def build_categories() -> list[dict]:
    counts: dict[str, int] = defaultdict(int)
    for h in _data()[0]:
        counts[h['location1']] += 1
    return [{'name': k, 'value': v} for k, v in sorted(counts.items(), key=lambda x: -x[1])]


def build_ranking() -> list[dict]:
    cpu_map = _latest_pref('cpu_usage')
    hosts = _host_map()
    rows = []
    for hostid, val in cpu_map.items():
        hostname = hosts.get(hostid, {}).get('hostname', hostid)
        rows.append({'name': hostname, 'value': round(val, 2)})
    rows.sort(key=lambda x: -x['value'])
    return rows[:8]


def _avg_pref(mod: str) -> float:
    vals = [float(r['value']) for r in _data()[1] if r['mod'] == mod]
    return sum(vals) / len(vals) if vals else 0


def build_radar() -> dict:
    metrics = {
        'cpu_usage': _avg_pref('cpu_usage'),
        'mem_used': _avg_pref('mem_used'),
        'load1': _avg_pref('load1'),
        'net_in': _avg_pref('net_in'),
        'disk_util': sum(_latest_disk_util().values()) / max(len(_latest_disk_util()), 1),
        'proc_total': _avg_pref('proc_total'),
    }

    def norm(val, cap):
        return min(100, round(float(val) / cap * 100, 1))

    current = [
        norm(metrics['cpu_usage'], 100),
        norm(metrics['mem_used'], 150000),
        norm(metrics['load1'], 30),
        norm(metrics['net_in'], 1000),
        norm(metrics['disk_util'], 100),
        norm(metrics['proc_total'], 600),
    ]
    baseline = [max(0, v - 12) for v in current]
    return {
        'indicators': [
            {'name': 'CPU', 'max': 100}, {'name': '内存', 'max': 100}, {'name': '负载', 'max': 100},
            {'name': '网络', 'max': 100}, {'name': '磁盘', 'max': 100}, {'name': '进程', 'max': 100},
        ],
        'series': [{'name': '当前集群', 'value': current}, {'name': '基准线', 'value': baseline}],
    }


def build_activities() -> list[dict]:
    hosts = _host_map()
    activities = []

    cpu_rows = [r for r in _data()[1] if r['mod'] == 'cpu_usage' and float(r['value']) >= 75]
    cpu_rows.sort(key=lambda r: int(r['ts']), reverse=True)
    for r in cpu_rows[:4]:
        h = hosts.get(r['hostid'], {})
        val = round(float(r['value']), 2)
        ts = datetime.fromtimestamp(int(r['ts']) / 1000, tz=TZ_CN).strftime('%H:%M:%S')
        activities.append({
            'id': f"cpu-{r['hostid']}-{r['ts']}",
            'time': ts,
            'level': 'error' if val >= 90 else 'warning',
            'message': f"{h.get('hostname', r['hostid'])} CPU 使用率达 {val}%",
        })

    disk_rows = [r for r in _data()[2] if r['mod'].endswith('_util') and float(r['value']) >= 90]
    disk_rows.sort(key=lambda r: int(r['ts']), reverse=True)
    for r in disk_rows[:4]:
        h = hosts.get(r['hostid'], {})
        val = round(float(r['value']), 2)
        ts = datetime.fromtimestamp(int(r['ts']) / 1000, tz=TZ_CN).strftime('%H:%M:%S')
        activities.append({
            'id': f"disk-{r['hostid']}-{r['mod']}-{r['ts']}",
            'time': ts,
            'level': 'error',
            'message': f"{h.get('hostname', r['hostid'])} {r['mod']} 磁盘利用率 {val}%",
        })

    if not activities:
        activities.append({
            'id': 'ok-1', 'time': datetime.now(tz=TZ_CN).strftime('%H:%M:%S'),
            'level': 'success', 'message': '全部主机运行正常，无异常告警',
        })
    return activities[:8]


def build_map_nodes() -> list[dict]:
    room_coords = {'A机房': [1, 4], 'B机房': [2, 3], 'C机房': [3, 2], 'D机房': [4, 1], 'E机房': [2.5, 1.5]}
    cpu_map = _latest_pref('cpu_usage')
    room_cpu: dict[str, list[float]] = defaultdict(list)
    for h in _data()[0]:
        if h['hostid'] in cpu_map:
            room_cpu[h['location1']].append(cpu_map[h['hostid']])

    nodes = []
    for room, vals in room_cpu.items():
        coords = room_coords.get(room, [1, 1])
        nodes.append({'name': room, 'value': [coords[0], coords[1], round(sum(vals) / len(vals), 2)]})
    return nodes


def build_dashboard_data() -> dict:
    return {
        'summary': build_summary(),
        'trend': build_trend(),
        'categories': build_categories(),
        'ranking': build_ranking(),
        'radar': build_radar(),
        'activities': build_activities(),
        'mapNodes': build_map_nodes(),
    }
