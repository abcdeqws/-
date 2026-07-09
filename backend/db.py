import os
from typing import Optional

import pymysql
from pymysql.cursors import DictCursor

from config import (
    MYSQL_CNF,
    MYSQL_DATABASE,
    MYSQL_HOST,
    MYSQL_PASSWORD,
    MYSQL_PORT,
    MYSQL_USER,
)


def get_connection(database: Optional[str] = MYSQL_DATABASE):
    common = {
        'user': MYSQL_USER,
        'password': MYSQL_PASSWORD,
        'charset': 'utf8mb4',
        'cursorclass': DictCursor,
        'autocommit': False,
    }
    if database:
        common['database'] = database

    if os.path.exists(MYSQL_CNF):
        return pymysql.connect(
            read_default_file=MYSQL_CNF,
            read_default_group='client',
            **common,
        )

    return pymysql.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        **common,
    )


def ping() -> bool:
    try:
        conn = get_connection()
        conn.ping(reconnect=True)
        conn.close()
        return True
    except Exception:
        return False
