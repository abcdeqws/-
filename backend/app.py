#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数据中心运行监控大屏 - Flask API"""

import sys

from flask import Flask, jsonify
from flask_cors import CORS

from dashboard_queries import (
    build_activities,
    build_categories,
    build_dashboard_data,
    build_map_nodes,
    build_ranking,
    build_radar,
    build_summary,
    build_trend,
)
from db import ping

app = Flask(__name__)
CORS(app, resources={r'/api/*': {'origins': '*'}})


@app.get('/api/health')
def health():
    db_ok = ping()
    return jsonify({'status': 'ok' if db_ok else 'degraded', 'database': db_ok})


@app.get('/api/dashboard/summary')
def dashboard_summary():
    return jsonify(build_summary())


@app.get('/api/dashboard/trend')
def dashboard_trend():
    return jsonify(build_trend())


@app.get('/api/dashboard/categories')
def dashboard_categories():
    return jsonify(build_categories())


@app.get('/api/dashboard/ranking')
def dashboard_ranking():
    return jsonify(build_ranking())


@app.get('/api/dashboard/radar')
def dashboard_radar():
    return jsonify(build_radar())


@app.get('/api/dashboard/activities')
def dashboard_activities():
    return jsonify(build_activities())


@app.get('/api/dashboard/map')
def dashboard_map():
    return jsonify(build_map_nodes())


@app.get('/api/dashboard/all')
def dashboard_all():
    return jsonify(build_dashboard_data())


if __name__ == '__main__':
    if sys.platform == 'win32':
        sys.stdout.reconfigure(encoding='utf-8')

    if not ping():
        print('[WARN] MySQL 未连接，请先启动数据库并执行 python import_data.py')
    else:
        print('[OK] MySQL 连接正常')

    app.run(host='0.0.0.0', port=5000, debug=True)
