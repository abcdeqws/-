from typing import Optional

import pymysql
from pymysql.cursors import DictCursor

from config import MYSQL_DATABASE, MYSQL_HOST, MYSQL_PASSWORD, MYSQL_PORT, MYSQL_USER


def get_connection(database: Optional[str] = MYSQL_DATABASE):
    return pymysql.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=database,
        charset='utf8mb4',
        cursorclass=DictCursor,
        autocommit=False,
    )


def ping() -> bool:
    try:
        conn = get_connection()
        conn.ping(reconnect=True)
        conn.close()
        return True
    except Exception:
        return False
