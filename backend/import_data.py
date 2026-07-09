#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""将四个 dat 文件导入 MySQL 数据库"""

import csv
import sys
from pathlib import Path

import pymysql

from config import DAT_FILES, MYSQL_DATABASE, PROJECT_DIR
from db import get_connection

BATCH_SIZE = 2000


def load_tsv(path: Path) -> list[dict]:
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def init_schema() -> None:
    schema_path = Path(__file__).resolve().parent / 'schema.sql'
    sql_text = schema_path.read_text(encoding='utf-8')

    statements = []
    current = []
    for line in sql_text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith('--'):
            continue
        current.append(line)
        if stripped.endswith(';'):
            statements.append('\n'.join(current))
            current = []

    conn = get_connection(database=None)
    try:
        with conn.cursor() as cur:
            for stmt in statements:
                cur.execute(stmt)
        conn.commit()
        print('[OK] 数据库结构初始化完成')
    finally:
        conn.close()


def batch_insert(cur, sql: str, rows: list[tuple]) -> None:
    for i in range(0, len(rows), BATCH_SIZE):
        cur.executemany(sql, rows[i : i + BATCH_SIZE])


def import_hosts(cur) -> None:
    rows = load_tsv(DAT_FILES['host'])
    data = [(r['hostid'], r['hostname'], r['owner'], r['model'], r['location1'], r['location2']) for r in rows]
    cur.execute('DELETE FROM host_detail')
    batch_insert(
        cur,
        'INSERT INTO host_detail (hostid, hostname, owner, model, location1, location2) VALUES (%s,%s,%s,%s,%s,%s)',
        data,
    )
    print(f'[OK] host_detail: {len(data)} 行')


def import_mods(cur) -> None:
    rows = load_tsv(DAT_FILES['mod'])
    data = [(r['mod'], r['type'], r['desc'], r['unit'], r['tag']) for r in rows]
    cur.execute('DELETE FROM mod_detail')
    batch_insert(
        cur,
        'INSERT INTO mod_detail (`mod`, `type`, `desc`, unit, tag) VALUES (%s,%s,%s,%s,%s)',
        data,
    )
    print(f'[OK] mod_detail: {len(data)} 行')


def import_tsar(cur, table: str, path: Path) -> None:
    rows = load_tsv(path)
    data = [(int(r['ts']), r['hostid'], r['type'], r['mod'], float(r['value']), r['tag']) for r in rows]
    cur.execute(f'DELETE FROM {table}')
    batch_insert(
        cur,
        f'INSERT INTO {table} (ts, hostid, `type`, `mod`, `value`, tag) VALUES (%s,%s,%s,%s,%s,%s)',
        data,
    )
    print(f'[OK] {table}: {len(data)} 行')


def main() -> None:
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    print('=' * 60)
    print('数据中心监控数据导入')
    print(f'数据目录: {PROJECT_DIR / "data"}')
    print(f'目标库: {MYSQL_DATABASE}')
    print('=' * 60)

    init_schema()

    conn = get_connection()
    try:
        with conn.cursor() as cur:
            import_mods(cur)
            import_hosts(cur)
            import_tsar(cur, 'pref_tsar', DAT_FILES['pref'])
            import_tsar(cur, 'disk_tsar', DAT_FILES['disk'])
        conn.commit()
        print('[DONE] 全部数据导入成功')
    except pymysql.MySQLError as exc:
        conn.rollback()
        print(f'[ERROR] 导入失败: {exc}')
        sys.exit(1)
    finally:
        conn.close()


if __name__ == '__main__':
    main()
