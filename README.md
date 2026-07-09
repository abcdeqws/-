# 数据中心运行监控大屏

> 大数据专题作业2 — 基于 U20234250 四个 dat 文件，加工入库 MySQL 并实现 PC 端可视化大屏。

## 技术栈

**前端：** Vue 3 + Vite + TypeScript + ECharts + Pinia  
**后端：** Python Flask + PyMySQL  
**数据库：** MySQL 8.0（本地 3307 端口实例）

## 数据说明

| 文件 | 对应表 | 说明 |
|------|--------|------|
| `host_detail.dat` | HOST_DETAIL | 20 台主机资产信息 |
| `mod_detail.dat` | MOD_DETAIL | 53 个监控指标字典 |
| `pref_tsar.dat` | PREF_TSAR | 性能时序数据（1小时/次） |
| `disk_tsar.dat` | DISK_TSAR | 磁盘时序数据（5分钟/次） |

ER 关系：`hostid` 关联主机表，`mod` 关联指标表（1:N）。

## 快速开始

### 一键启动（推荐）

```powershell
# 首次运行：初始化 MySQL 3307 + 导入数据 + 启动前后端
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1

# 之后每次启动：
# 1. 确保 MySQL 3307 在运行（setup.ps1 会自动处理）
# 2. 后端
cd backend && python app.py
# 3. 前端（新终端）
npm run dev
```

浏览器打开 http://localhost:5173

### MySQL 说明

本项目使用独立 MySQL 实例（端口 **3307**，密码 **123**），不影响系统自带的 MySQL 3306。

数据目录：`C:\Users\86135\datacenter-mysql\data`

### 手动步骤

```bash
# 1. 启动 MySQL 3307（若未运行）
# 见 scripts/setup.ps1

# 2. 导入数据（首次）
cd backend
pip install -r requirements.txt
python import_data.py

# 3. 启动后端 API
python app.py

# 4. 启动前端
cd ..
npm install
npm run dev
```

### 使用真实 API

修改 `.env.development`：

```
VITE_DATA_SOURCE=api
VITE_API_BASE_URL=/api
```

默认 `mock` 模式无需 MySQL 即可预览大屏。

## 大屏功能

- **核心指标**：监控主机数、平均 CPU、平均磁盘利用率、告警主机数
- **CPU/内存趋势**：pref_tsar 按小时聚合
- **机房分布**：A/B/C/D/E 机房主机占比
- **CPU 排名**：各主机最新 CPU 使用率 Top 8
- **集群雷达**：CPU / 内存 / 负载 / 网络 / 磁盘 / 进程六维评估
- **机房态势**：各机房平均 CPU 散点图
- **告警列表**：CPU ≥ 75% 或磁盘利用率 ≥ 90% 自动告警

## 项目结构

```
├── data/                  # 四个原始 dat 文件
├── backend/
│   ├── schema.sql         # MySQL 建表脚本
│   ├── import_data.py     # 数据导入
│   ├── dashboard_queries.py
│   └── app.py             # Flask API
├── src/                   # Vue 前端
├── docker-compose.yml     # MySQL 容器
└── README.md
```

## API 接口

| 路径 | 说明 |
|------|------|
| `GET /api/dashboard/all` | 大屏全部数据 |
| `GET /api/dashboard/summary` | 核心指标 |
| `GET /api/dashboard/trend` | CPU/内存趋势 |
| `GET /api/dashboard/categories` | 机房分布 |
| `GET /api/dashboard/ranking` | CPU 排名 |
| `GET /api/dashboard/radar` | 雷达图 |
| `GET /api/dashboard/activities` | 告警列表 |
| `GET /api/dashboard/map` | 机房态势 |
| `GET /api/health` | 健康检查 |

## Git 仓库

https://github.com/abcdeqws/-.git

## License

MIT
