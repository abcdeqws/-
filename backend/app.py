#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数据中心运行监控大屏 - Flask API"""

import sys

from flask import Flask, jsonify
from flask_cors import CORS

import dat_provider
import dashboard_queries
from db import ping

app = Flask(__name__)
CORS(app, resources={r'/api/*': {'origins': '*'}})

USE_MYSQL = ping()
SOURCE = 'mysql' if USE_MYSQL else 'dat'


def _q(name):
    mysql_fn = getattr(dashboard_queries, name)
    dat_fn = getattr(dat_provider, name)
    return mysql_fn if USE_MYSQL else dat_fn


@app.get('/api/health')
def health():
    return jsonify({'status': 'ok', 'database': USE_MYSQL, 'source': SOURCE})


@app.get('/api/dashboard/summary')
def dashboard_summary():
    return jsonify(_q('build_summary')())


@app.get('/api/dashboard/trend')
def dashboard_trend():
    return jsonify(_q('build_trend')())


@app.get('/api/dashboard/categories')
def dashboard_categories():
    return jsonify(_q('build_categories')())


@app.get('/api/dashboard/ranking')
def dashboard_ranking():
    return jsonify(_q('build_ranking')())


@app.get('/api/dashboard/radar')
def dashboard_radar():
    return jsonify(_q('build_radar')())


@app.get('/api/dashboard/activities')
def dashboard_activities():
    return jsonify(_q('build_activities')())


@app.get('/api/dashboard/map')
def dashboard_map():
    return jsonify(_q('build_map_nodes')())


@app.get('/api/dashboard/all')
def dashboard_all():
    return jsonify(_q('build_dashboard_data')())


if __name__ == '__main__':
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    if USE_MYSQL:
        print('[OK] MySQL 连接正常，使用数据库数据源')
    else:
        print('[INFO] MySQL 未连接，使用 dat 文件数据源（真实监控数据）')
        print('[TIP]  修正 backend/.env 中 MYSQL_PASSWORD 后执行 python import_data.py')

    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
