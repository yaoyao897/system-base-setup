# Demo 技术规范

| 文件 | 说明 |
| --- | --- |
| [前端框架及UI规范.md](./前端框架及UI规范.md) | UI / 组件 / 弹窗 / 表格规范（权威文档） |
| **[Demo更新SOP.md](./Demo更新SOP.md)** | **每次改 Demo 后的强制自检流程** |
| [HTML-Demo任务清单.md](../../01-对话记录/HTML-Demo任务清单.md) | HTML Demo 批次进度（在 `01-对话记录/` 维护） |
| **[UI参考_Demo.html](./UI参考_Demo.html)** | **前端 UI 参考 Demo**（无业务逻辑，仅展示规范骨架） |
| [scripts/verify-demo.mjs](./scripts/verify-demo.mjs) | Demo 更新自检脚本（语法 + 生产 Vue 挂载） |

## 使用方式

1. **查阅规范**：改 UI 前先读 `前端框架及UI规范.md`。
2. **更新后自检**：改完任意 `*_Demo.html` 后按 [Demo更新SOP.md](./Demo更新SOP.md) 执行 `scripts/verify-demo.mjs`，**通过后再交付**。
3. **批次进度**：见 [01-对话记录/HTML-Demo任务清单.md](../../01-对话记录/HTML-Demo任务清单.md)。
4. **对照参考**：用 HTTP 服务打开 `UI参考_Demo.html`（勿用 `file://`）。
5. **新建项目 Demo**：复制 `UI参考_Demo.html` 到 `04-Demo原型/01-源代码/`，再按模块 PRD 替换：
   - 侧栏菜单与 `PAGE_REGISTRY`
   - 查询字段、`*_COLUMNS`、种子数据
   - 新增/编辑/选择器弹窗表单
   - 开发备注（§11）

## UI 参考 Demo 已包含

- §2 Token、§3 按钮/分页、§4 VXE 表格（斑马纹/勾选/固定列/自适应高度）与 `.tag` 标签
- §7 顶栏面包屑、Tab 角标、侧栏三级菜单（深蓝展开父级 + 圆角选中底）
- §8 扁平通栏 `page-panel` + 查询区 + 工具条（含新增）+ 分页
- §8.1 新增/编辑弹窗（960px、分区表单、参照选择框）+ 选择器弹窗（1000px）
- §9 `ui-ref-demo-v1:` 本地存储、`§10` AI 助理面板占位
- 规范全文自检见 `前端框架及UI规范.md` **§12**

## 与业务 Demo 的关系

| 类型 | 职责 |
| --- | --- |
| `UI参考_Demo.html` | 框架与视觉唯一模板；**不**承载业务数据 |
| `04-Demo原型/01-源代码/*_Demo.html` | 在参考骨架上接入 PRD 的业务模块 |

规范与参考 Demo 不一致时，**先改规范，再同步参考 Demo**。
