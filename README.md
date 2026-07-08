# 如意数据大屏 RuyiBigScreen

> 公开开源的教学型数据可视化大屏项目，帮助初学者从 0 到 1 学习如何制作数据可视化大屏。

## 技术栈

- Vue 3 + Vite + TypeScript
- ECharts · Pinia · Axios
- MSW（Mock Service Worker）
- Vitest · Playwright
- ESLint · Prettier · Stylelint

## 功能特性

- 1920×1080 大屏布局，自适应浏览器窗口缩放
- 核心指标卡片、折线图、饼图、柱状图、雷达图、态势总览
- 实时动态 / 告警列表
- Mock 数据与真实 API 数据源可切换
- 模块化目录结构，含日志、测试与代码质量工具链

## 快速开始

```bash
# 安装依赖
npm install

# 启动开发服务（默认 http://localhost:5173）
npm run dev

# 生产构建
npm run build

# 预览构建产物
npm run preview
```

## 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `VITE_DATA_SOURCE` | 数据源模式：`mock` / `api` | `mock` |
| `VITE_API_BASE_URL` | API 基础路径 | `/api` |

## 常用命令

```bash
npm run lint        # ESLint + Stylelint
npm run format      # Prettier 格式化
npm run test        # Vitest 单元测试
npm run test:e2e    # Playwright E2E 测试
npm run verify      # lint + test + build + e2e
```

## 项目结构

```
src/
  app/           # 应用入口
  views/         # 页面视图
  layouts/       # 布局组件
  components/    # 通用组件
  charts/        # ECharts 图表
  services/      # 数据访问层
  mocks/         # MSW Mock 数据
  stores/        # Pinia 状态
  utils/         # 工具函数
  logs/          # 日志系统
  types/         # TypeScript 类型
  tests/         # 单元测试 & E2E
```

## 数据源切换

当前默认使用 MSW Mock 数据。切换至真实 API 时：

1. 设置 `VITE_DATA_SOURCE=api`
2. 配置 `VITE_API_BASE_URL` 指向后端地址
3. 确保后端实现 `/dashboard/*` 接口（参见 `src/mocks/handlers.ts`）

## License

MIT
