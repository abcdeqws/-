import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
DATA_DIR = PROJECT_DIR / 'data'

MYSQL_HOST = os.getenv('MYSQL_HOST', '127.0.0.1')
MYSQL_PORT = int(os.getenv('MYSQL_PORT', '3306'))
MYSQL_USER = os.getenv('MYSQL_USER', 'root')
MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', 'root123')
MYSQL_DATABASE = os.getenv('MYSQL_DATABASE', 'datacenter')

DAT_FILES = {
    'host': DATA_DIR / 'host_detail.dat',
    'mod': DATA_DIR / 'mod_detail.dat',
    'disk': DATA_DIR / 'disk_tsar.dat',
    'pref': DATA_DIR / 'pref_tsar.dat',
}
