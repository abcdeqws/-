import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
DATA_DIR = PROJECT_DIR / 'data'

_env_path = BASE_DIR / '.env'
if _env_path.exists():
    for line in _env_path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if line and not line.startswith('#') and '=' in line:
            key, value = line.split('=', 1)
            os.environ.setdefault(key.strip(), value.strip())

MYSQL_HOST = os.getenv('MYSQL_HOST', '127.0.0.1')
MYSQL_PORT = int(os.getenv('MYSQL_PORT', '3307'))
MYSQL_USER = os.getenv('MYSQL_USER', 'root')
MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '123')
MYSQL_DATABASE = os.getenv('MYSQL_DATABASE', 'datacenter')
MYSQL_CNF = os.getenv('MYSQL_CNF', r'C:\Users\86135\datacenter-mysql\my.cnf')

DAT_FILES = {
    'host': DATA_DIR / 'host_detail.dat',
    'mod': DATA_DIR / 'mod_detail.dat',
    'disk': DATA_DIR / 'disk_tsar.dat',
    'pref': DATA_DIR / 'pref_tsar.dat',
}
