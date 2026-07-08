from datetime import datetime, timezone, timedelta

from db import get_connection

TZ_CN = timezone(timedelta(hours=8))


def _now_iso() -> str:
    return datetime.now(tz=TZ_CN).isoformat()


def _fetch_all(sql: str, params=None) -> list[dict]:
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params or ())
            return list(cur.fetchall())
    finally:
        conn.close()


def _fetch_one(sql: str, params=None):
    rows = _fetch_all(sql, params)
    return rows[0] if rows else None


def build_summary() -> dict:
    host_count = _fetch_one('SELECT COUNT(*) AS cnt FROM host_detail')['cnt']

    avg_cpu_row = _fetch_one(
        """
        SELECT ROUND(AVG(p.value), 2) AS avg_cpu
        FROM pref_tsar p
        INNER JOIN (
            SELECT hostid, MAX(ts) AS max_ts
            FROM pref_tsar
            WHERE mod = 'cpu_usage'
            GROUP BY hostid
        ) latest ON p.hostid = latest.hostid AND p.ts = latest.max_ts
        WHERE p.mod = 'cpu_usage'
        """
    )
    avg_cpu = float(avg_cpu_row['avg_cpu'] or 0)

    avg_disk_row = _fetch_one(
        """
        SELECT ROUND(AVG(d.value), 2) AS avg_disk
        FROM disk_tsar d
        INNER JOIN (
            SELECT hostid, MAX(ts) AS max_ts
            FROM disk_tsar
            WHERE mod LIKE '%_util'
            GROUP BY hostid
        ) latest ON d.hostid = latest.hostid AND d.ts = latest.max_ts
        WHERE d.mod LIKE '%_util'
        """
    )
    avg_disk = float(avg_disk_row['avg_disk'] or 0)

    alert_count = _fetch_one(
        """
        SELECT COUNT(*) AS cnt FROM (
            SELECT hostid, value
            FROM pref_tsar p
            INNER JOIN (
                SELECT hostid, MAX(ts) AS max_ts
                FROM pref_tsar WHERE mod = 'cpu_usage'
                GROUP BY hostid
            ) l ON p.hostid = l.hostid AND p.ts = l.max_ts
            WHERE p.mod = 'cpu_usage' AND p.value >= 80
            UNION ALL
            SELECT hostid, value
            FROM disk_tsar d
            INNER JOIN (
                SELECT hostid, MAX(ts) AS max_ts
                FROM disk_tsar WHERE mod LIKE '%_util'
                GROUP BY hostid
            ) l ON d.hostid = l.hostid AND d.ts = l.max_ts
            WHERE d.mod LIKE '%_util' AND d.value >= 90
        ) alerts
        """
    )['cnt']

    health = max(0, min(100, round(100 - avg_cpu * 0.35 - avg_disk * 0.25 - alert_count * 1.5, 1)))

    prev_cpu_row = _fetch_one(
        """
        SELECT ROUND(AVG(value), 2) AS avg_cpu
        FROM pref_tsar
        WHERE mod = 'cpu_usage'
          AND ts = (SELECT MIN(ts) FROM pref_tsar WHERE mod = 'cpu_usage')
        """
    )
    prev_cpu = float(prev_cpu_row['avg_cpu'] or avg_cpu)
    cpu_trend = round(avg_cpu - prev_cpu, 1)

    return {
        'metrics': [
            {
                'key': 'hosts',
                'label': '监控主机数',
                'value': host_count,
                'unit': '台',
                'trend': 0,
                'icon': 'hosts',
            },
            {
                'key': 'cpu',
                'label': '平均CPU使用率',
                'value': avg_cpu,
                'unit': '%',
                'trend': cpu_trend,
                'icon': 'cpu',
            },
            {
                'key': 'disk',
                'label': '平均磁盘利用率',
                'value': avg_disk,
                'unit': '%',
                'trend': round(avg_disk - 50, 1),
                'icon': 'disk',
            },
            {
                'key': 'alerts',
                'label': '告警主机数',
                'value': alert_count,
                'unit': '台',
                'trend': -alert_count if alert_count else 0,
                'icon': 'health',
            },
        ],
        'updatedAt': _now_iso(),
    }


def build_trend() -> list[dict]:
    rows = _fetch_all(
        """
        SELECT
            DATE_FORMAT(FROM_UNIXTIME(ts / 1000), '%m-%d %H:00') AS time_label,
            ROUND(AVG(CASE WHEN mod = 'cpu_usage' THEN value END), 2) AS cpu_usage,
            ROUND(AVG(CASE WHEN mod = 'mem_used' THEN value END), 0) AS mem_used
        FROM pref_tsar
        WHERE mod IN ('cpu_usage', 'mem_used')
        GROUP BY FROM_UNIXTIME(ts / 1000, '%Y-%m-%d %H:00')
        ORDER BY MIN(ts)
        LIMIT 24
        """
    )
    return [
        {
            'time': r['time_label'],
            'cpuUsage': float(r['cpu_usage'] or 0),
            'memUsed': float(r['mem_used'] or 0),
        }
        for r in rows
    ]


def build_categories() -> list[dict]:
    rows = _fetch_all(
        """
        SELECT location1 AS name, COUNT(*) AS value
        FROM host_detail
        GROUP BY location1
        ORDER BY value DESC
        """
    )
    return [{'name': r['name'], 'value': int(r['value'])} for r in rows]


def build_ranking() -> list[dict]:
    rows = _fetch_all(
        """
        SELECT h.hostname AS name, ROUND(p.value, 2) AS value
        FROM pref_tsar p
        INNER JOIN host_detail h ON p.hostid = h.hostid
        INNER JOIN (
            SELECT hostid, MAX(ts) AS max_ts
            FROM pref_tsar WHERE mod = 'cpu_usage'
            GROUP BY hostid
        ) latest ON p.hostid = latest.hostid AND p.ts = latest.max_ts
        WHERE p.mod = 'cpu_usage'
        ORDER BY p.value DESC
        LIMIT 8
        """
    )
    return [{'name': r['name'], 'value': float(r['value'])} for r in rows]


def build_radar() -> dict:
    metrics = {
        'cpu_usage': _fetch_one(
            "SELECT ROUND(AVG(value), 2) AS v FROM pref_tsar WHERE mod = 'cpu_usage'"
        )['v'],
        'mem_used': _fetch_one(
            "SELECT ROUND(AVG(value), 2) AS v FROM pref_tsar WHERE mod = 'mem_used'"
        )['v'],
        'load1': _fetch_one(
            "SELECT ROUND(AVG(value), 2) AS v FROM pref_tsar WHERE mod = 'load1'"
        )['v'],
        'net_in': _fetch_one(
            "SELECT ROUND(AVG(value), 2) AS v FROM pref_tsar WHERE mod = 'net_in'"
        )['v'],
        'disk_util': _fetch_one(
            "SELECT ROUND(AVG(value), 2) AS v FROM disk_tsar WHERE mod LIKE '%_util'"
        )['v'],
        'proc_total': _fetch_one(
            "SELECT ROUND(AVG(value), 2) AS v FROM pref_tsar WHERE mod = 'proc_total'"
        )['v'],
    }

    def norm(val, cap):
        return min(100, round(float(val or 0) / cap * 100, 1))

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
            {'name': 'CPU', 'max': 100},
            {'name': '内存', 'max': 100},
            {'name': '负载', 'max': 100},
            {'name': '网络', 'max': 100},
            {'name': '磁盘', 'max': 100},
            {'name': '进程', 'max': 100},
        ],
        'series': [
            {'name': '当前集群', 'value': current},
            {'name': '基准线', 'value': baseline},
        ],
    }


def build_activities() -> list[dict]:
    rows = _fetch_all(
        """
        SELECT
            CONCAT('cpu-', p.hostid) AS id,
            DATE_FORMAT(FROM_UNIXTIME(p.ts / 1000), '%H:%i:%s') AS time_label,
            h.hostname,
            ROUND(p.value, 2) AS metric_value
        FROM pref_tsar p
        INNER JOIN host_detail h ON p.hostid = h.hostid
        WHERE p.mod = 'cpu_usage' AND p.value >= 75
        ORDER BY p.ts DESC
        LIMIT 4
        """
    )

    disk_rows = _fetch_all(
        """
        SELECT
            CONCAT('disk-', d.hostid, '-', d.mod) AS id,
            DATE_FORMAT(FROM_UNIXTIME(d.ts / 1000), '%H:%i:%s') AS time_label,
            h.hostname,
            d.mod,
            ROUND(d.value, 2) AS metric_value
        FROM disk_tsar d
        INNER JOIN host_detail h ON d.hostid = h.hostid
        WHERE d.mod LIKE '%_util' AND d.value >= 90
        ORDER BY d.ts DESC
        LIMIT 4
        """
    )

    activities = []
    for r in rows:
        level = 'error' if r['metric_value'] >= 90 else 'warning'
        activities.append(
            {
                'id': r['id'],
                'time': r['time_label'],
                'level': level,
                'message': f"{r['hostname']} CPU 使用率达 {r['metric_value']}%",
            }
        )

    for r in disk_rows:
        activities.append(
            {
                'id': r['id'],
                'time': r['time_label'],
                'level': 'error',
                'message': f"{r['hostname']} {r['mod']} 磁盘利用率 {r['metric_value']}%",
            }
        )

    if not activities:
        activities.append(
            {
                'id': 'ok-1',
                'time': datetime.now(tz=TZ_CN).strftime('%H:%M:%S'),
                'level': 'success',
                'message': '全部主机运行正常，无异常告警',
            }
        )

    return activities[:8]


def build_map_nodes() -> list[dict]:
    room_coords = {
        'A机房': [1, 4],
        'B机房': [2, 3],
        'C机房': [3, 2],
        'D机房': [4, 1],
        'E机房': [2.5, 1.5],
    }

    rows = _fetch_all(
        """
        SELECT
            h.location1 AS room,
            COUNT(*) AS host_count,
            ROUND(AVG(p.value), 2) AS avg_cpu
        FROM host_detail h
        LEFT JOIN pref_tsar p ON h.hostid = p.hostid AND p.mod = 'cpu_usage'
        GROUP BY h.location1
        """
    )

    nodes = []
    for r in rows:
        coords = room_coords.get(r['room'], [1, 1])
        nodes.append(
            {
                'name': r['room'],
                'value': [coords[0], coords[1], float(r['avg_cpu'] or r['host_count'])],
            }
        )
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
