# 前端框架及 UI 规范

> 可视化参考：**[UI参考_Demo.html](./UI参考_Demo.html)**（无业务，仅规范骨架）。新建项目 Demo 须复制该文件再接入 PRD。

**视觉要点**：左侧三级树形菜单 + **扁平内容区**（白底通栏、查询/列表区无独立卡片）；Tab → 查询 → 工具条 → 表格 → 分页纵向排列；表格细灰**行列线**、斑马纹、勾选深蓝、选中行浅米色；交互色统一深蓝 `#1A4099`；弹窗居中非全屏。

**文档约定**：规范条文与 **[UI参考_Demo.html](./UI参考_Demo.html)** 为双源对照；冲突时**先改本文档，再同步 Demo**（见 §12）。

---

## 1、框架建议


| 项目         | 规范                                                                           |
| ---------- | ---------------------------------------------------------------------------- |
| 前端框架       | Vue 3                                                                        |
| UI 组件库     | Element Plus + **VXE PC UI 4** / **VXE Table 4**（`vxe-grid` / `demo-vxe-grid`） |
| UI 参考 Demo | **[UI参考_Demo.html](./UI参考_Demo.html)** — 后续项目 Demo **须复制此骨架**再接入 PRD         |
| 样式方案       | CSS Variables + 设计 Token（颜色、边框、状态色统一管理）                                      |
| 弹窗形态       | 业务弹窗**默认居中、非全屏**；常规表单约 `960px` / `max-width: 70vw`，选择器约 `1000px`；详见 **§8.1** |
| 列表列宽       | 列宽以各模块《列表页.md》§6.1 为准；高密度展示；超出省略 + Tooltip；详见 **§4.1**                       |
| 信息密度       | 列表行高紧凑、表头 13px；一屏尽量多展示业务列；禁止过大留白（详见 **§4.2**）                                |


---

## 2、基础色板

> Demo 须在 `:root` 中声明下列 Token，禁止在业务样式中硬编码散落色值。


| 语义          | CSS 变量                       | 颜色值               | 用途                        |
| ----------- | ---------------------------- | ----------------- | ------------------------- |
| 交互主色        | `--color-primary`            | `#1A4099`         | **与按钮深蓝一致**；Tab、链接、文字钮、输入 focus、`--el-color-primary` |
| 交互主色悬停      | `--color-primary-hover`      | `#2B56B0`         | 可交互元素 hover                         |
| 交互主色按下      | `--color-primary-active`     | `#15357F`         | 可交互元素 active                        |
| 成功色         | `--color-success`            | `#52C41A`         | 成功态、已完成标签                 |
| 警告色         | `--color-warning`            | `#FA8C16`         | 执行中、异常提醒                  |
| 危险色         | `--color-danger`             | `#FF4D4F`         | 关闭、批量删除、不合格               |
| 文本主色        | `--color-text-main`          | `#262626`         | 标题、表头文字                   |
| 文本常规        | `--color-text-normal`        | `#595959`         | 正文、表格主体                   |
| 次级文本        | `--color-text-secondary`     | `#8C8C8C`         | 辅助说明、次要字段                 |
| 占位文本        | `--color-text-placeholder`   | `#BFBFBF`         | placeholder               |
| 页面背景        | `--color-bg-page`            | `#F0F2F5`         | 内容区外底色                    |
| 卡片背景        | `--color-bg-card`            | `#FFFFFF`         | 查询区、列表区、侧栏、弹窗             |
| 遮罩背景        | `--color-overlay`            | `rgba(0,0,0,.45)` | 弹窗遮罩层                     |
| 分割线/边框      | `--color-border`             | `#E8E8E8`         | 卡片、表格单元格                  |
| 输入框边框       | `--color-border-input`       | `#D9D9D9`         | 输入框、次要按钮边框                |
| 表格行 hover | `--color-row-hover` | `#EEF2F8` | 未选中行悬停 |
| 表格斑马纹   | `--color-row-stripe` | `#FAFAFA` | `stripe` 偶数行 |
| 表格勾选行   | `--color-row-selected` | `#FFF8E1` | 勾选后行底色 |
| 表头背景     | `--color-header-bg` | `#FAFAFA` | 表头单元格 |
| 角标/待办红      | `--color-badge`              | `#FF4D4F`         | 菜单 `(99+)`、**任务单据类** Tab 未完成数量角标 |
| 按钮禁用背景      | `--color-btn-disabled-bg`    | `#F5F5F5`         | 主/默认/危险按钮禁用底              |
| 按钮禁用文字      | `--color-btn-disabled-text`  | `#BFBFBF`         | 按钮禁用文字                    |
| 危险悬停        | `--color-danger-hover`       | `#FF7875`         | 危险标签、角标 hover（非按钮）        |
| 危险按下        | `--color-danger-active`      | `#CF1322`         | 危险标签按下态（非按钮）              |
| **按钮主色**    | `--color-btn-primary`        | `#1A4099`         | 主按钮、分页当前页                 |
| **按钮主色悬停**  | `--color-btn-primary-hover`  | `#2B56B0`         | 主按钮 hover                 |
| **按钮主色按下**  | `--color-btn-primary-active` | `#15357F`         | 主按钮 active                |
| **按钮危险色**   | `--color-btn-danger`         | `#CF1322`         | 关闭、批量删除                   |
| **按钮危险悬停**  | `--color-btn-danger-hover`   | `#D4383D`         | 危险按钮 hover                |
| **按钮危险按下**  | `--color-btn-danger-active`  | `#A8071A`         | 危险按钮 active               |
| **按钮文字链**   | `--color-btn-link`           | `#1A4099`         | 展开/收起、行内操作                |
| **按钮文字链悬停** | `--color-btn-link-hover`     | `#2B56B0`         | 文字按钮 hover                |
| **按钮文字链按下** | `--color-btn-link-active`    | `#15357F`         | 文字按钮 active               |
| **菜单默认文字**  | `--color-menu-text`          | `#262626`         | 侧栏未选中菜单项、图标               |
| **菜单展开父级**  | `--color-menu-parent-open`   | `#1A4099`         | 已展开的一级/二级 `sub-menu` 标题   |
| **菜单选中底**   | `--color-menu-active-bg`     | `#F0F4F8`         | 当前页叶子菜单项圆角底               |
| **菜单选中文字**  | `--color-menu-active-text`   | `#1A4099`         | 当前页叶子菜单项文字、图标             |


**:root 参考（Demo 直接引用 — 见 [UI参考_Demo.html](./UI参考_Demo.html)）**

```css
:root {
  --color-primary: #1A4099;
  --color-primary-hover: #2B56B0;
  --color-primary-active: #15357F;
  --color-success: #52C41A;
  --color-warning: #FA8C16;
  --color-danger: #FF4D4F;
  --color-danger-hover: #FF7875;
  --color-danger-active: #CF1322;
  --color-text-main: #262626;
  --color-text-normal: #595959;
  --color-text-secondary: #8C8C8C;
  --color-text-placeholder: #BFBFBF;
  --color-bg-page: #F0F2F5;
  --color-bg-card: #FFFFFF;
  --color-overlay: rgba(0, 0, 0, 0.45);
  --color-border: #E8E8E8;
  --color-border-input: #D9D9D9;
  --color-header-bg: #FAFAFA;
  --color-row-hover: #EEF2F8;
  --color-row-stripe: #FAFAFA;
  --color-row-selected: #FFF8E1;
  --color-badge: #FF4D4F;
  --color-btn-disabled-bg: #F5F5F5;
  --color-btn-disabled-text: #BFBFBF;
  /* 按钮暗色系（实心钮 / 文字钮 / 分页当前页） */
  --color-btn-primary: #1A4099;
  --color-btn-primary-hover: #2B56B0;
  --color-btn-primary-active: #15357F;
  --color-btn-danger: #CF1322;
  --color-btn-danger-hover: #D4383D;
  --color-btn-danger-active: #A8071A;
  --color-btn-link: #1A4099;
  --color-btn-link-hover: #2B56B0;
  --color-btn-link-active: #15357F;
  /* 侧栏菜单（§7.1） */
  --color-menu-text: #262626;
  --color-menu-parent-open: #1A4099;
  --color-menu-active-bg: #F0F4F8;
  --color-menu-active-text: #1A4099;
  /* Element Plus 全局主题（输入框、Checkbox 等）；按钮覆盖见 §3 */
  --el-color-primary: #1A4099;
  --el-color-primary-light-3: #2B56B0;
  --el-color-primary-light-5: #4A6BB8;
  --el-color-primary-light-7: #8BA3D4;
  --el-color-primary-light-8: #C5D4EB;
  --el-color-primary-light-9: #EEF2F8;
  --el-color-primary-dark-2: #15357F;
  --el-color-danger: #FF4D4F;
  --el-color-danger-light-3: #FF7875;
  --el-color-danger-light-5: #FFA39E;
  --el-color-danger-dark-2: #CF1322;
  --el-border-radius-base: 4px;
}
```

---

## 3、按钮颜色规范

> **色系原则**：**全站可交互元素**（实心主钮、文字链、Tab、表格链接、分页、输入 focus、圆形/顶栏图标钮 hover）统一**深蓝 `#1A4099`** 色系（`--color-btn-primary` / `--color-btn-link` / `--color-primary` 同值）；**危险操作**用深红；**侧栏菜单**展开父级与当前页文字同为深蓝、当前页浅灰蓝圆角底 `#F0F4F8`；**状态标签**按语义色（§5），非可点击控件。


| 按钮类型          | 默认                | Hover           | Active          | 文字色       | 场景                             |
| ------------- | ----------------- | --------------- | --------------- | --------- | ------------------------------ |
| 主按钮（Primary）  | `#1A4099`         | `#2B56B0`       | `#15357F`       | `#FFFFFF` | **查询**、**新增**、弹窗**保存/确定**      |
| 默认按钮（Default） | 白底 + 边框 `#D9D9D9` | 边框/文字 `#2B56B0` | 边框/文字 `#15357F` | `#595959` | 查询区**重置**、**导出**、弹窗**取消** |
| 危险按钮（Danger）  | `#CF1322`         | `#D4383D`       | `#A8071A`       | `#FFFFFF` | **关闭**、**批量删除**                |
| 分割主钮（Split）  | 同主按钮；右侧 `∨` 区竖线分隔 | 同主按钮 hover     | 同主按钮 active    | `#FFFFFF` | 查询区**查询**（左：执行查询；右：查询方案下拉，若提供） |
| 文字按钮（Link）    | 透明                | 文字 `#2B56B0`    | 文字 `#15357F`    | `#1A4099` | 查询区**更多/收起**、行内「详情/复制/编辑」  |
| 圆形图标钮         | 白底 + 边框 `#E8E8E8` | 边框/图标 `#1A4099` | —               | `#595959` | 列设置、刷新、全屏、自定义查询                |
| 顶栏图标钮         | 白底 + 边框 `#E8E8E8` | 边框/图标 `#1A4099` | —               | `#595959` | 恢复数据、备注、AI 开关；开启态浅底 `#F0F4F8` |


**禁用态（统一）**：背景 `#F5F5F5`、边框 `#D9D9D9`、文字 `#BFBFBF`；主色/危险按钮禁用时**不再**保留蓝/红底。

**分页按钮**：**非** `background` 模式；未选中页为文字/描边按钮；**当前页**实心方块背景 `#1A4099`、白字、圆角 `4px`；hover 未选中页文字 `#2B56B0`；`layout` 含 `prev, pager, next, sizes, jumper, ->, total`；总条数文案 **共 N 条记录**（`#total` 插槽）。

> 查询区（与基线一致）：**查询** 用 `el-dropdown` **分割主钮**（左键执行查询，右侧 `∨` 下拉查询方案，若 PRD 提供）；**重置** 用**默认描边钮**（白底灰边）；**更多/收起** 用**文字链**（深蓝无边框）。**禁止**将重置做成文字链。  
> 列表工具条顺序见 §8；危险操作用 `type="danger"`，**禁止**用默认按钮 + 红色文字代替实心危险钮。

**Demo · Element Plus 覆盖（复制到全局样式）**

```css
.el-button--primary {
  --el-button-bg-color: var(--color-btn-primary);
  --el-button-border-color: var(--color-btn-primary);
  --el-button-hover-bg-color: var(--color-btn-primary-hover);
  --el-button-hover-border-color: var(--color-btn-primary-hover);
  --el-button-active-bg-color: var(--color-btn-primary-active);
  --el-button-active-border-color: var(--color-btn-primary-active);
}
.el-button--default {
  --el-button-text-color: var(--color-text-normal);
  --el-button-border-color: var(--color-border-input);
  --el-button-hover-text-color: var(--color-btn-link-hover);
  --el-button-hover-border-color: var(--color-btn-link-hover);
  --el-button-active-text-color: var(--color-btn-link-active);
  --el-button-active-border-color: var(--color-btn-link-active);
}
.el-button--danger {
  --el-button-bg-color: var(--color-btn-danger);
  --el-button-border-color: var(--color-btn-danger);
  --el-button-hover-bg-color: var(--color-btn-danger-hover);
  --el-button-hover-border-color: var(--color-btn-danger-hover);
  --el-button-active-bg-color: var(--color-btn-danger-active);
  --el-button-active-border-color: var(--color-btn-danger-active);
}
.el-button.is-link {
  --el-button-text-color: var(--color-btn-link);
  --el-button-hover-link-text-color: var(--color-btn-link-hover);
  --el-button-active-color: var(--color-btn-link-active);
}
.el-button.is-disabled,
.el-button.is-disabled:hover {
  --el-button-disabled-bg-color: var(--color-btn-disabled-bg);
  --el-button-disabled-border-color: var(--color-border-input);
  --el-button-disabled-text-color: var(--color-btn-disabled-text);
}
.el-pagination .el-pager li.is-active {
  background-color: var(--color-btn-primary);
  color: #fff;
  border-radius: 4px;
}
.icon-btn:hover,
.app-header__icon:hover {
  border-color: var(--color-btn-link);
  color: var(--color-btn-link);
}
```

---

## 4、列表/表格颜色规范


| 项目      | 颜色        | 说明                               |
| ------- | --------- | -------------------------------- |
| 表头背景    | `#FAFAFA` | 与数据区区分；字重 500；字号 13px            |
| 表体背景    | `#FFFFFF` | 默认行底色；可选斑马纹偶数行 `#FAFAFA`（见 §4.2） |
| 行 hover | `#EEF2F8` | 鼠标悬停（深蓝浅 tint）                    |
| 选中行背景   | `#FFF8E1` | 勾选后浅米色高亮（与基线全选效果一致）         |
| 单元格分割线  | `#E8E8E8` | VXE `border` 默认                  |
| 表格主文字   | `#595959` | 行数据                              |
| 表格次文字   | `#8C8C8C` | 时间、辅助列                           |
| 可点击字段   | `#1A4099` | 物料编码、供应商编码等链接色（`--color-btn-link`） |


### 4.1 列表列宽与溢出（VXE）

> 目标：**首屏可读**、**长文本不撑破布局**、**悬停可看全**；与 PRD 列定义一致，Demo 禁止写死 `width: 100%` 或无上限撑满。

**定宽来源**


| 项目      | 规范                                                       |
| ------- | -------------------------------------------------------- |
| 权威口径    | 各模块《列表页.md》**§6.1 列定义**（列名、建议 `width`、是否固定）              |
| Demo 实现 | 模块内 `*_COLUMNS` / `MAT_COLUMNS` 等常量；与 PRD 数值不一致时以 PRD 为准 |
| 可拖拽     | `column-config: { resizable: true }`；用户调整后按基线是否记忆列宽      |


**宽度原则**


| 列类型           | 建议 `width` | 说明                       |
| ------------- | ---------- | ------------------------ |
| 勾选列           | `48`       | 左固定                      |
| 主键/编码         | `120～160`  | 如物料编码；纯文本无链接样式           |
| 名称/规格         | `140～180`  | 常见业务展示列                  |
| 状态/枚举（`.tag`） | `90～130`   | 插槽标签，按最长文案预留             |
| 日期时间          | `160～170`  | 格式 `YYYY-MM-DD HH:mm:ss` |
| 行操作           | `200～240`  | **`fixed: 'right'`（强制）**；列名「操作」；常见：检验详情 + 编辑 + **更多**下拉 |
| 备注/长描述        | `160～260`  | **必须**走溢出规则，不宜再加大        |


- 默认 `width` 按**典型种子数据 / 业务常见长度**估算，不要求放下极端超长单条。
- 若 PRD 未写 `width`，Demo 按上表类型取值，并在列定义 PRD 补录时双向同步。
- **禁止**为「展示全字段」把单列宽设为 `300px` 以上（备注等长文本列除外且仍须省略）。

**溢出与 Tooltip**


| 项目  | 规范                                                                   |
| --- | -------------------------------------------------------------------- |
| 表格级 | `vxe-grid` 设置 `show-overflow="tooltip"`（或 `showOverflow: 'tooltip'`） |
| 列级  | 长文本列（名称、规格、备注、说明等）保持默认溢出；PRD §6.2「长文本」列举的列**必须**启用                   |
| 展示  | 单元格单行省略号（`text-overflow: ellipsis`）；鼠标悬停显示完整内容                       |
| 禁止  | 单元格内换行撑高行高、无 Tooltip 截断、用 `el-tooltip` 包裹整表替代列溢出                     |


**固定列**

- 左固定：至少 **勾选列**；业务主键列（如物料编码）按 PRD §6.1「固定=左」追加；**UI 母版**为勾选 + 序号。
- **右固定（强制）**：**操作列 / 行操作列**必须 `fixed: 'right'`，横向滚动时始终贴右可见；**禁止**随中间列一起滚出视口。
- 实现：`vxe-grid` 开启 `scroll-x="max-content"`（或等价配置）；`DemoVxeGrid` 统一封装，业务列定义中操作列写 `fixed: 'right'`。
- 固定列仍遵守溢出规则，避免宽度过大挤压中间滚动区。

**Demo 列配置示例**

```javascript
// 与《物料列表/列表页.md》§6.1 对齐
const MAT_COLUMNS = [
  { type: 'checkbox', width: 48, fixed: 'left' },
  { field: 'code', title: '物料编码', width: 160, fixed: 'left' },
  { field: 'name', title: '物料名称', width: 180 },          // 长文本：依赖 show-overflow tooltip
  { field: 'remark', title: '备注', width: 160 },
  { field: 'enableStatus', title: '启用状态', width: 90, slots: { default: 'status_tag' } },
  { title: '操作', width: 220, fixed: 'right', slots: { default: 'row_actions' } }, // 必须右固定
];
```

```html
<vxe-grid
  border
  stripe
  show-overflow="tooltip"
  scroll-x="max-content"
  :height="gridHeight"
  :column-config="{ resizable: true }"
  :checkbox-config="{ highlight: true, reserve: true }"
  :columns="columns"
  :data="data"
/>
```

### 4.3 `DemoVxeGrid` 封装（UI 母版）

> 业务 Demo 复制 `UI参考_Demo.html` 内 `DemoVxeGrid` 组件，勿在各页重复写表格样式。

| 项目 | 规范 |
| --- | --- |
| 高度 | `ResizeObserver` 监听 `.demo-vxe-wrap`，动态设置 `vxe-grid` 的 `height`，占满 `.list-body` 扣除分页后的剩余高度 |
| 翻页/resize | `nextTick` 后调用 `gridRef.recalculate()`，避免固定列错位 |
| 勾选 | `checkbox-config: { highlight: true, reserve: true, checkRowKeys }`；跨页保留勾选 |
| 空数据 | `el-empty`「暂无数据」 |
| VXE 主题变量 | 在 `.demo-vxe-grid` 上覆盖 `--vxe-ui-font-primary-color`、`--vxe-ui-table-row-*` 等（见 Demo CSS） |

**表格边框实现要点**（勿随意删减）：

```css
/* 单元格行列线：box-shadow 画在底色之上，选中行也不断线 */
.demo-vxe-grid .vxe-header--column,
.demo-vxe-grid .vxe-body--column {
  border: none !important;
  box-shadow: inset -1px 0 0 var(--color-border), inset 0 -1px 0 var(--color-border);
}
/* 左/右固定列与滚动区分界 */
.demo-vxe-grid .vxe-table--fixed-left-wrapper {
  box-shadow: inset -1px 0 0 var(--color-border);
}
.demo-vxe-grid .vxe-table--fixed-right-wrapper {
  box-shadow: inset 1px 0 0 var(--color-border), -2px 0 6px rgba(0,0,0,.04);
}
/* 禁止对 fixed-wrapper 设 position:relative — 会导致固定列整块消失 */
/* 禁止对 .vxe-table--border-line 全局 display:none — 会破坏外框 */
```

**勾选框（VXE4）**：图标字体着色，非 Element Checkbox；选中/半选 `color: #1A4099`；同步 `--vxe-ui-font-primary-color`。

### 4.2 表格密度与交互（VXE）

> 对齐基线列表：**信息密度高**、细灰边框、行内可点字段为**深蓝**链接。


| 项目      | 规范                                                        |
| ------- | --------------------------------------------------------- |
| 外框      | 页面级**禁止**卡片式大外框；**表格区**保留 `#E8E8E8` 细线外框（左/右/底），工具条与表头之间**无顶线** |
| 字号      | 表头/表体 `13px`（`demo-vxe-grid` 统一）                          |
| 行高      | 紧凑；单元格上下留白小于表单区；目标约 `40～44px` 行高                          |
| 边框      | 表头浅底 `#FAFAFA`；行/列分隔 `#E8E8E8`；固定列分界用 `box-shadow`；**禁止**给 `.vxe-table--fixed-*-wrapper` 设 `position:relative`（会破坏固定列显示） |
| 斑马纹     | 默认开启 `stripe`；偶数行 `#FAFAFA`（`--color-row-stripe`）；hover / 选中优先覆盖           |
| 行 hover | `#EEF2F8`                                                 |
| 勾选高亮    | 单元格底 `#FFF8E1`；与斑马纹 / hover 并存时选中优先；**横线仍可见**（见「边框」行 `box-shadow` 方案） |
| 勾选框     | 选中/半选：**深蓝 `#1A4099`**（覆盖 `--vxe-ui-font-primary-color` + `.vxe-checkbox--icon { color }`）；VXE4 为填充图标字体，非 Element 复选框 |
| 空状态     | `el-empty` +「暂无数据」；加载 `v-loading`                         |
| 可点字段    | 物料编码、供应商编码等：**深蓝** `#1A4099` 文字链（`--color-btn-link`；若 PRD 规定纯文本则不加链接色） |
| 操作列固定   | 列名「操作」；`fixed: 'right'` + `scroll-x="max-content"`；横向滚动时始终贴右 |
| 行操作     | **检验详情** + **编辑** + **更多**（`el-dropdown`，文案带 `∨`）；下拉项示例：**修改数据**（`disabled` 灰字）、**变更记录**（可点深蓝）；文字链 `--color-btn-link` |


**禁止**：行内换行撑高、无 border 的「Excel 无边框」风格、列表区使用 `el-tag`。

---

## 5、状态标签（列表颜色）

> **实现口径**：`vxe-grid` / `demo-vxe-grid` **列插槽**（如 `status_tag`）+ **`.tag` 浅底圆角标签**；列表区**禁止** `el-tag`。


| 语义       | 文案示例   | 文字色       | 背景色       | 边框色       | CSS 类名（Demo） |
| -------- | ------ | --------- | --------- | --------- | ------------ |
| 待执行 / 信息 | 待执行    | `#1A4099` | `#EEF2F8` | `#C5D4EB` | `.tag-b`     |
| 检验中 / 进行中 | 检验中   | `#C41D7F` | `#FFF0F6` | `#FFADD2` | `.tag-p`     |
| 执行中 / 警告 | 执行中    | `#FA8C16` | `#FFF7E6` | `#FFD591` | `.tag-o`     |
| 成功       | 已完成、合格 | `#52C41A` | `#F6FFED` | `#B7EB8F` | `.tag-g`     |
| 危险       | 不合格    | `#FF4D4F` | `#FFF1F0` | `#FFA39E` | `.tag-r`     |
| 异常       | 异常     | `#FA541C` | `#FFF2E8` | `#FFBB96` | `.tag-w`     |
| 禁用 / 停用  | 禁用、停用  | `#8C8C8C` | `#FAFAFA` | `#D9D9D9` | `.tag-gr`    |


**标签样式**：`height: 22px`；`padding: 0 8px`；`font-size: 12px`；`border-radius: 4px`；`border: 1px solid`。

---

## 6、输入控件颜色


| 项目           | 颜色                                             | 说明                      |
| ------------ | ---------------------------------------------- | ----------------------- |
| 输入框默认边框      | `#D9D9D9`                                      | 常态                      |
| 输入框 hover 边框 | `#2B56B0`                                      | 可交互提示                   |
| 输入框 focus 边框 | `#1A4099`                                      | 当前激活                    |
| 输入框 focus 阴影 | `rgba(26, 64, 153, 0.2)`                       | 可访问性增强                  |
| 输入框禁用背景      | `#F5F5F5`                                      | 禁用态                     |
| 控件高度         | `32px`（Element Plus `default`）                 | 与同区域按钮高度一致；禁止混用 `small` |
| 必填标识         | 标签前 **红色 `*`**（`el-form` `required` 或 `rules`） | 与基线新增弹窗一致               |
| 只读/禁用        | 背景 `#F5F5F5`、文字 `#8C8C8C`                      | 系统带入、保存后不可改字段           |
| 占位符          | `#BFBFBF`；文案「请输入」「请选择」                         | 下拉右侧 chevron            |
| 圆角           | `4px`（`--el-border-radius-base`）               | 输入框、按钮统一                |


---

## 7、导航与 Tab

### 7.0 顶栏与面包屑

| 项目 | 规范 |
| --- | --- |
| 顶栏 | `.app-header` 高 `52px`；左面包屑、右全局图标（恢复数据、AI 等） |
| 侧栏 Logo | `.app-aside__logo` 展示系统/项目名（UI 母版为「前端 UI 参考 Demo」） |
| 面包屑 | `el-breadcrumb` 置于顶栏左侧；文案 `一级 / 二级 / 当前页` |
| 字号 | 13px；前段 `#8C8C8C`，当前项 `#262626` 字重 500 |
| Tab 关系 | 面包屑在 **Tab 之上**（顶栏内），不与 Tab 混排 |


### 7.1 侧边菜单栏

> 参考基线：白底三级树形菜单；**展开中的父级**标题与图标为深蓝；**当前页叶子项**为浅灰蓝圆角底块；待办数以红色括号紧跟文案。

| 项目 | 规范 |
| --- | --- |
| 宽度 | `240px`（可按模块略调，不建议窄于 `220px`） |
| 背景 | 白色 `#FFFFFF`；右侧分割线 `#E8E8E8` |
| 层级 | 支持 ≥3 级：`一级模块` → `二级分组` → `叶子页面`；子级逐级右缩进 |
| 默认展开 | Demo 进入时展开当前业务路径上的全部父级（`default-openeds`） |
| 行高 | 菜单项 / `sub-menu` 标题 `44px`；项间距 `2px`；左右内缩 `8px` |
| 默认文字/图标 | `#262626`（`--color-menu-text`）；**线性描边图标**，颜色随文字 |
| 展开父级 | 已展开 `sub-menu` 的标题与图标 `#1A4099`（`--color-menu-parent-open`）；**无**整块底色 |
| 当前页（叶子） | 文字/图标 `#1A4099`；背景 `#F0F4F8`（`--color-menu-active-bg`）；`border-radius: 8px` |
| Hover | 未选中项浅灰底 `rgba(0,0,0,.04)`；不改变字色 |
| 待办角标 | 文案后紧跟 `(99+)` / `(20)` 等；红色 `#FF4D4F`、12px；**不用**浮动 Badge 组件 |
| 展开箭头 | 位于行尾；收起 `∨`、展开 `∧`（Element Plus 默认箭头即可） |
| 实现 | `el-menu` + `el-sub-menu` + `el-menu-item`；样式类 `.app-aside`、`.menu-icon`、`.menu-badge` |

**Demo 结构示例**（仅展示层级与角标，业务项目替换为 PRD 菜单）：

```html
<el-menu default-active="qc-form" :default-openeds="['quality', 'qc-mgmt']">
  <el-menu-item index="home"><!-- menu-icon -->首页</el-menu-item>
  <el-sub-menu index="basic">
    <template #title><!-- icon -->基础数据<span class="menu-badge">(99+)</span></template>
  </el-sub-menu>
  <el-sub-menu index="quality">
    <template #title><!-- icon -->质量管理<span class="menu-badge">(99+)</span></template>
    <el-sub-menu index="qc-mgmt">
      <template #title><!-- icon -->检验管理<span class="menu-badge">(99+)</span></template>
      <el-menu-item index="qc-form"><!-- icon -->报检单<span class="menu-badge">(99+)</span></el-menu-item>
    </el-sub-menu>
  </el-sub-menu>
</el-menu>
```

### 7.2 顶栏 Tab


| 项目   | 规范                                     |
| ---- | -------------------------------------- |
| 背景   | 白底通栏；底部分割线 `#E8E8E8`；**无**外围卡片边框                     |
| 未选中  | 文字 `#595959`                           |
| 选中   | 文字 `#1A4099` + **底边 2px 实线** `#1A4099` |
| 数量角标 | **仅任务单据类** Tab 展示；统计**未完成单据**数量，文案后 `(N)` / `(88+)`，红色 `#FF4D4F`（`.tab-count--alert`）。**基础数据类** Tab **不展示**数量；未完成数为 0 时**不展示**角标 |


---

## 8、页面骨架（与列表 PRD 对齐）

> **排版原则（扁平）**：内容区采用**通栏白底** `.page-panel`，**禁止**给查询区、列表区套明显卡片（外边框 + `border-radius: 8px` + 阴影）。分区靠 **padding** 与表头浅底 `#FAFAFA` 区分，减少多余横线。

| 区域   | 说明                                       |
| ---- | ---------------------------------------- |
| 左侧   | 系统主菜单（§7.1）；宽 `240px` |
| 右侧外层 | `.app-body` 底 `#F0F2F5`；内层 **白底通栏** `.page-panel`（`flex:1` 纵向撑满视口） |
| 右侧内容 | Tab → 查询区 → 列表区（工具条 + 表格 + 分页）纵向排列 |

**列表区高度自适应**（UI 母版已实现）：

| 节点 | 样式要点 |
| --- | --- |
| `#app` / `.app-shell` | `height: 100vh` |
| `.app-main` / `.app-body` / `.page-panel` / `.list-area` / `.list-body` | `flex:1; min-height:0` 纵向传递 |
| `.demo-vxe-wrap` | `flex:1` + `ResizeObserver` → `vxe-grid` 动态 `height` |
| Tab / 查询 / 工具条 | `flex-shrink:0` |

**Tab 区**（`.page-tabs`）：白底通栏顶部；底部分割线 `#E8E8E8`；**无**外围卡片边框。基础数据类 Tab 仅文案；任务单据类 Tab 在存在未完成单据时展示红色数量角标（§7.2）。

**查询区**（`.query-area`）：紧贴 Tab 下方；`padding: 16px 20px`；**无外边框**；筛选项采用 **4 列栅格**平均分布。

**查询区布局**


| 区域  | 规范                                                   |
| --- | ---------------------------------------------------- |
| 左侧  | `.query-form` 使用 `display:grid; grid-template-columns:repeat(4,minmax(0,1fr))`；**每行 4 列等宽**；列间距 `16px`、行间距 `4px` |
| 标签  | 固定宽 `--query-label-width:118px`，**右对齐**、**单行不换行**（过长 `ellipsis`）；行高 `32px` 与控件对齐 |
| 控件  | 输入框 / 下拉 / 日期选择器 **`width:100%`** 撑满列内剩余宽度（**禁止**写死 `180px`） |
| 右侧  | **查询**（主钮或分割主钮）→ **重置**（默认描边钮）→ **更多/收起**（文字链）；`align-self:flex-start` 与首行筛选项顶对齐 |
| 更多  | 默认只展示**一行**（通常 3～4 个筛选项）；点击「更多」在后续行继续按 4 列栅格排列；文案收起时为「收起」 |

**查询区 CSS 参考**

```css
.query-area__fields { flex: 1; min-width: 0; }
.query-form {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  column-gap: 16px;
  row-gap: 4px;
  width: 100%;
  align-items: start;
}
.query-form.el-form--inline .el-form-item {
  display: flex;
  align-items: center;
  margin: 0;
  width: 100%;
  height: 32px;
}
.query-form .el-form-item__label {
  width: var(--query-label-width, 118px);
  justify-content: flex-end;
  height: 32px;
  line-height: 32px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.query-form .el-form-item__content { flex: 1; min-width: 0; }
.query-form .el-input,
.query-form .el-select,
.query-form .el-date-editor { width: 100% !important; }
```


**列表区**（`.list-area`）：与查询区同白底；工具条与表格之间**无**粗分割线，仅保留必要间距。

**列表工具条**：左侧 **页面标题** + **已选: N (当页已选: M)**（灰色辅助文案）；右侧按钮右对齐，顺序示例：**新增**（主色）→ 危险批量操作 → **导出**（默认）→ 图标钮组。**与表格之间无横线**，仅靠间距分隔；`.demo-vxe-grid` 去掉表格外框顶边（`.vxe-table--border-wrapper { border-top: none }`），**保留左右底外框**。

**表格（扁平）**：`vxe-grid` 开启 `border` + **`stripe`**；行列线统一用 **`box-shadow: inset -1px 0 0` + `inset 0 -1px 0 #E8E8E8`**（勿仅依赖 VXE `border-line`，固定列缝易断线；选中底色也不得糊线）；**禁止**对 `.vxe-table--border-line` 全局 `display:none`；操作列 `fixed: 'right'`。**高度自适应**：`.list-area` / `.list-body` 纵向 `flex:1`，`DemoVxeGrid` 用 `ResizeObserver` 计算 `height` 占满分页上方剩余视口。

**分页**：右下对齐；**非** `background` 模式；`layout="prev, pager, next, sizes, jumper, ->, total"`；`#total` 插槽文案 **共 N 条记录**；当前页深蓝方块 `#1A4099`（§3）。

---

### 8.1 业务弹窗与表单

> 参考基线「新增」「选择器」弹窗：**居中、遮罩、分区表单、底栏操作右对齐**。

#### 8.1.1 弹窗尺寸与结构


| 类型       | 宽度                             | 高度                         | 说明                       |
| -------- | ------------------------------ | -------------------------- | ------------------------ |
| 新增/编辑/复制 | `960px`（`max-width: 70vw`）     | `max-height: 80vh` body 滚动 | class：`demo-dialog--biz` |
| 选择器（物料等） | `1000px`（`max-width: 75vw`）    | `max-height: 80vh`         | 上：查询；中：表格；下：操作           |
| 二次确认     | `Element Plus` 默认 `MessageBox` | —                          | 标题 + 文案 + 取消/确认          |



| 结构块 | 规范                                                      |
| --- | ------------------------------------------------------- |
| 遮罩  | 半透明黑 `rgba(0,0,0,.45)`                                  |
| 标题栏 | 左标题（如「新增」）；右 **×** 关闭；**无**标题与内容区之间的横线分割              |
| 内容区 | `padding: 16px 20px`；超出 `overflow-y: auto`；区内仅用 §8.1.2 分区穿线标题 |
| 底栏  | 右对齐 **取消**（默认钮）+ **确定**（主色钮）；**无**底栏与内容区之间的横线分割；`padding: 8px 20px 12px` |
| 全屏  | **禁止**作为默认；仅 PRD **§呈现方式** 明确「全屏弹窗」时使用（如流水码档案）；其余一律居中弹窗 |

> **禁止**：弹窗标题栏 `border-bottom`、底栏 `border-top` 等多余整宽分割线；与表单业务分区标题（居中穿线）区分。


#### 8.1.2 表单分区与布局

多字段表单按业务拆区，与基线「基本信息 / 物料信息 / 抽样信息」一致：

```html
<section class="demo-form-section">
  <h4 class="demo-form-section__title"><span>基本信息</span></h4>
  <div class="demo-form-grid">…双列表单项…</div>
</section>
```


| 项目 | 规范 |
| --- | --- |
| 分区标题 | **居中穿线式分割**：左右各一条 `#E8E8E8` 横线，标题文字居中叠于线上；字号 14px、字重 600；颜色 `#1A4099`（`--color-btn-primary`，与确定钮同色） |
| 标题底衬 | 文字两侧 `padding: 0 16px`，背景 `#FFFFFF` 遮住分割线，形成「文字嵌在线中」效果 |
| 分区间距 | 标题区上下 `margin: 24px 0 16px`；首区标题 `margin-top: 0` |
| 表单列 | 默认 **双列** `grid-template-columns: repeat(2, minmax(280px, 1fr))`；列间距 `24px`；备注等长字段 `grid-column: 1 / -1` |
| 标签宽 | `label-width: 120～128px`；必填项红色 `*` 在标签前 |
| 复合控件 | 如有效期：数字输入 + 单位下拉横向拼接（`.demo-valid-period` flex 并排；**禁止** `append` 内嵌 `el-select`） |
| 参照选择 | 供应商/物料等：**只读输入框** + `placeholder`「请点击选择」；**整框可点**打开选择器弹窗；**禁止**在输入框右侧再挂「选择」按钮 |
| 只读展示 | 编辑态创建人/时间：纯文本 `#8C8C8C`，不用输入框 |


**Demo CSS 参考**

```css
.demo-form-section__title {
  display: flex; align-items: center;
  margin: 24px 0 16px; padding: 0;
  font-size: 14px; font-weight: 600; line-height: 1;
  color: var(--color-btn-primary);
}
.demo-form-section__title::before,
.demo-form-section__title::after {
  content: ""; flex: 1; height: 1px; background: var(--color-border);
}
.demo-form-section__title > span {
  padding: 0 16px; background: var(--color-bg-card); white-space: nowrap;
}
.demo-form-section__title:first-child { margin-top: 0; }
.demo-form-grid {
  display: grid; grid-template-columns: repeat(2, minmax(280px, 1fr));
  gap: 0 24px;
}
.demo-picker-input,
.demo-picker-input .el-input__wrapper { cursor: pointer; }
.demo-form-grid .el-form-item { min-width: 0; }
.demo-form-grid .el-form-item__content { min-width: 0; }
.demo-form-grid .span-2 { grid-column: 1 / -1; }
/* 时长/有效期：数值 + 单位下拉（flex 并排；禁止 append 内嵌 select） */
.demo-valid-period { display: flex; width: 100%; min-width: 0; align-items: stretch; gap: 0; overflow: visible; }
.demo-valid-period__value,
.demo-valid-period > .el-input,
.demo-valid-period > .el-input-number { flex: 1 1 0; min-width: 0; width: auto !important; }
.demo-valid-period__value .el-input__wrapper,
.demo-valid-period > .el-input .el-input__wrapper,
.demo-valid-period > .el-input-number .el-input__wrapper { border-top-right-radius: 0; border-bottom-right-radius: 0; }
.demo-valid-period__unit,
.demo-valid-period > .el-select { flex: 0 0 88px; width: 88px !important; min-width: 88px !important; max-width: 88px !important; }
.demo-valid-period__unit .el-select__wrapper,
.demo-valid-period > .el-select .el-select__wrapper { width: 100% !important; border-top-left-radius: 0; border-bottom-left-radius: 0; margin-left: -1px; }
.demo-valid-period__suffix { flex: 0 0 auto; display: flex; align-items: center; padding: 0 12px; background: #fafafa; border: 1px solid var(--color-border-input); border-left: none; border-radius: 0 4px 4px 0; font-size: 13px; color: var(--color-text-secondary); white-space: nowrap; }
.demo-valid-period-popper { z-index: 4000 !important; }
```

```html
<el-form-item label="有效期">
  <div class="demo-valid-period">
    <el-input-number
      v-model="form.validValue"
      class="demo-valid-period__value"
      :min="0"
      :max="9999"
      :precision="0"
      :controls="false"
      placeholder="选填，0～9999"
    ></el-input-number>
    <el-select v-model="form.validUnit" class="demo-valid-period__unit" teleported popper-class="demo-valid-period-popper">
      <el-option label="天" value="天" />
      <el-option label="月" value="月" />
      <el-option label="年" value="年" />
    </el-select>
  </div>
</el-form-item>
```

> **实现注意**：`el-input` / `el-input-number` 须写闭合标签 `></el-input-number>`，勿用自闭合 `/>`，否则后续 `el-select` 会被解析为 input 子节点导致单位下拉不显示。

#### 8.1.3 选择器弹窗

用于从主数据列表回写父表单/子表（物料、检验参数、检验项等）；**禁止**在行内再放「选择」链接按钮。

| 项目 | 规范 |
| --- | --- |
| 查询区 | 顶部精简筛选 + **查询** / **重置**（复杂场景可「更多」展开）；列表仅展示可选主数据 |
| 表格 | `vxe-grid`（`demo-vxe-grid`）；弹窗内列表建议 `fixed-height` 约 400px |
| 选择列 | 首列左固定 48px；**多选** `type: 'checkbox'`；**单选** `type: 'radio'`（按 PRD） |
| 底栏 | **取消**（关闭弹窗）+ **清除**（`link` 主色，清空勾选）+ **确定**（主色，回写父表单） |
| 过滤 | 仅启用、仅条码管理等以 PRD 为准；已选入子表的行可过滤隐藏 |
| 去重 | 确定时跳过已存在行；全部重复时 `ElMessage.warning` 提示 |

**多选弹窗**（如采购订单选物料、检验方法添加参数、检验方案添加检验项、抽样方案添加物料）：

| 元素 | 说明 |
| --- | --- |
| 勾选列 | `{ type: 'checkbox', width: 48, fixed: 'left' }` |
| 确定 | 按勾选 `id` 批量追加；至少勾选一条，否则提示 |
| 双击行 | 可选：等效勾选该行并立即确定（单条快捷） |
| 打开弹窗 | 清空 `selectedIds`；`destroy-on-close` 时随弹窗销毁 |

**单选弹窗**（如流水码选物料、检验项单位换算选检验项、自动化报检行选物料）：

| 元素 | 说明 |
| --- | --- |
| 选择列 | `{ type: 'radio', width: 48, fixed: 'left' }`（Demo 亦可用 checkbox + 仅保留最后一项模拟单选） |
| 确定 | 须选中一条后回写；未选提示 |
| 双击行 | 可选：等效选中并立即确定 |

参考实现：`初始化系统_Demo.html` 中 `PO_MAT_PICK_COLUMNS`（多选）、`IQMD_PARAM_PICK_COLUMNS`（多选）、`SN_MAT_PICK_COLUMNS`（单选）。

---

## 9、数据保存形式（Demo · localStorage）

> UI 母版与业务 Demo 均通过 `localStorage` 演示持久化；**生产环境改由接口落库**，上线时移除或关闭 Demo 存储逻辑。

### 9.1 机制说明

| 项目 | 说明 |
| --- | --- |
| 内存 | Vue `ref` / `reactive` 为运行态唯一数据源 |
| 种子数据 | HTML 内 `SEED_*` 常量；**无缓存时**用于首次 `load` |
| 本地缓存 | 列表增删改后**自动** `JSON.stringify` 写入 `localStorage` |
| 刷新页面 | 优先读缓存；解析失败或键不存在则用种子数据 |
| 清「网站数据」 | 缓存清空，下次打开回到种子数据 |
| 打开方式 | 在 `Demo技术规范/` 目录执行 `python3 -m http.server 8877`，访问 `http://127.0.0.1:8877/UI参考_Demo.html`；**勿**用 `file://` |

### 9.2 键名与持久化范围

统一前缀 **`ui-ref-demo-v1:`**（业务 Demo 复制后改为 `项目缩写-demo-v1:`，避免多项目互相覆盖）：

| 存储键 | 数据（UI 母版） |
| --- | --- |
| `ui-ref-demo-v1:sampleRows` | 列表种子行（采购来料检示例） |
| `ui-ref-demo-v1:ui:ai-mode` | AI 面板开关 |

业务 Demo 按模块增加子键（如 `materialRows`、`dictItems` 等）；只读主数据可仍用种子、不写缓存。

### 9.3 实现约定（`demoStorage`）

Demo 内集中封装，禁止在各页面散落 `localStorage` 调用：

| 项目 | 规范 |
| --- | --- |
| `load(key, seed)` | `getItem` → `JSON.parse`；异常或空值返回 `seed` 深拷贝 |
| `save(key, data)` | `setItem`；`QuotaExceededError` 时 `ElMessage.warning` 并跳过 |
| `clearAll()` | 删除前缀下全部子键，用于「恢复初始数据」 |
| `usePersistedRef(key, seed)` | 返回 `ref(load(...))` + `watch` 深监听，**防抖 400ms** 后 `save` |
| 初始化时机 | 定义 `ref` 时即 `load`，不等到 `onMounted` 二次赋值 |

参考实现（与 [UI参考_Demo.html](./UI参考_Demo.html) 对齐）：

```javascript
const DEMO_PREFIX = "ui-ref-demo-v1:";
const debounce = (fn, ms) => { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; };

function loadDemo(key, seed) {
  try {
    const raw = localStorage.getItem(DEMO_PREFIX + key);
    return raw ? JSON.parse(raw) : JSON.parse(JSON.stringify(seed));
  } catch {
    return JSON.parse(JSON.stringify(seed));
  }
}

function saveDemo(key, data) {
  try {
    localStorage.setItem(DEMO_PREFIX + key, JSON.stringify(data));
  } catch (e) {
    if (e?.name === "QuotaExceededError") ElMessage.warning("本地存储已满，请先恢复初始数据");
  }
}

function clearAllDemo() {
  Object.keys(localStorage).filter((k) => k.startsWith(DEMO_PREFIX)).forEach((k) => localStorage.removeItem(k));
}

function usePersistedRef(key, seed) {
  const state = ref(loadDemo(key, seed));
  watch(state, debounce((v) => saveDemo(key, v), 400), { deep: true });
  return state;
}
```

### 9.4 重置与限制

| 项目 | 规范 |
| --- | --- |
| 恢复初始数据 | 顶栏 `↺` 图标；`clearAllDemo()` 后 `location.reload()` |
| AI 助理 | 顶栏 `✨` 开关；偏好写入 `ui-ref-demo-v1:ui:ai-mode` |
| 单域容量 | 约 5MB；超限时提示先「恢复初始数据」 |
| 导出 | 列表「导出」为业务占位，**不**承担持久化 |


---

## 10、AI 助理（全局组件）


| 项目     | 规范                                        |
| ------ | ----------------------------------------- |
| 入口     | 顶栏全局开关（emoji `✨`），开启后展示面板；关闭后隐藏           |
| 面板     | 右下角固定，宽约 `400px`，高约 `480px`（`max-height: calc(100vh - 100px)`） |
| 层级     | 面板 `z-index` 2550～2600，不遮挡主按钮             |
| 消息     | 用户气泡：深蓝 `#1A4099` 底 + 白字；助理：浅灰底 `#F5F5F5` |
| 写操作    | 须展示「确认执行 / 取消」卡片（生产环境）；Demo 可按 PRD 自动执行   |
| 说明     | 详见各项目 PRD；UI 母版仅展示气泡样式占位 |
| 收起（可选） | 悬浮钮可贴右侧边缘半隐藏；面板右上角提供关闭，关闭后仅保留入口钮          |


---

## 11、Demo 逻辑备注规范（业务 Demo）

> **UI 母版**（`UI参考_Demo.html`）**不含** §11 备注卡，仅保留框架与交互占位。  
> **业务 Demo** 复制母版后，须按本节补充 `PAGE_*_REMARKS` 等，开发实现前以 Demo 为**第一查阅入口**；PRD 仍保留权威全文，改需求时 **Demo 备注 ↔ PRD 双向同步**。

### 11.1 须覆盖的四类备注


| 类型           | 写什么                                                                      |
| ------------ | ------------------------------------------------------------------------ |
| **① 列表数据源**  | 数据从哪来；列表行/业务主键或联合唯一键；与上下游关系（**来源模块**、**会影响哪些模块**）                        |
| **② 按钮功能交互** | 各工具条/行操作按钮的可改字段、主键/联合键约束、保存副作用（写哪张表、推哪条状态）                               |
| **③ 字段取值规格** | 数据类型；数据来源（枚举：XXXX/主数据（具体哪个列表）/计算（计算公式是什么）/手工）；是否必填；格式与长度；唯一/联合唯一；只读与联动条件 |
| **④ 单据流转图**  | **系统单据流程图**：本系统状态、允许操作与流转条件；**业务流程图**：跨角色/跨系统协作（可选，不全塞进 Demo）            |


### 11.2 备注内容边界（勿写 Demo 实现）

Demo 备注面向**生产开发**，只写**系统业务与操作逻辑**；Demo 自身的技术实现写在本文档 §9～§10 及代码中，**不要**出现在页面备注里。


| 应写                    | 勿写（示例）                                      |
| --------------------- | ------------------------------------------- |
| 数据来源模块、表/单据、状态流转      | `localStorage`、`coa-demo-v1:`、种子数据、持久化键名    |
| 保存写哪张业务表、推哪条单据状态      | `mappingList`、`usePersistedRef`、变量名、接口 mock |
| 校验规则、引用不可删、联合唯一       | 「演示占位」「Demo 模拟」「id=101001 不可删」              |
| 与 PRD / 字段备注清单一致的业务口径 | DeepSeek 代理、8787 端口、`file://` 打开方式          |
| 流程说明中的业务步骤与 Mermaid   | 「恢复初始数据」、AI 开关、备注开关等 Demo 控件说明              |


维护时：先改 PRD / 字段备注清单 → 再改 Demo 内 `PAGE_*_REMARKS` / `PAGE_FLOW_GUIDES`；备注文案通读一遍，剔除 Demo 实现用语。

### 11.3 备注描述格式

备注正文须 **分层级、分点、标序号**，避免长段落或用分号堆砌。


| 层级      | 写法                     | 示例                            |
| ------- | ---------------------- | ----------------------------- |
| **第一层** | 四类备注序号 ①②③④ + 模块小标题    | `① 列表数据源 · 报告字段映射表`           |
| **第二层** | 场景或按钮名（加粗）             | **新增**、**批量删除**；字段③可省略（紧贴表单项） |
| **第三层** | 有序列表 `1. 2. 3.`，一点一条规则 | 每点一句，句号结尾                     |



| 位置       | 结构                                                                                                  |
| -------- | --------------------------------------------------------------------------------------------------- |
| 列表页右侧备注卡 | **上半**：① 数据源；**下半**：② 按钮功能交互（新增/删除/导出等各按钮说明），中间分隔线                                                  |
| 弹窗内列表区   | 列表卡片**左侧**、备注卡**右侧**（`.dialog-list-row`）；上：② 交互摘要，下：各按钮分点说明                                         |
| 模板识别校正   | 右侧三卡纵向：**上** ② 按钮说明 → **中** ③ 字段规格（独立滚动）→ **下** AI 校正助手（占满剩余高度，布局不受备注挤压）                            |
| 字段 ③     | 备注块**首行展示字段名称**（与表单项 label 一致），其下有序列表：`1.` 类型 → `2.` 来源 → …（`PAGE_FORM_FIELD_LABELS` + `fieldSpec`） |
| 纯表单弹窗 ②  | 仍放弹窗顶 `demo-dev-dialog-remark`（无内嵌列表时）                                                              |
| 流程 ④     | 步骤表 + Mermaid（步骤表本身带序号）                                                                             |


配置约定：`PAGE_ACTION_REMARKS` 用 `points: string[]`；`PAGE_FORM_FIELD_LABELS` 维护字段中文名；`fieldSpec()` 返回 `string[]`；字段备注用 `fieldRemarkProps(formKey, fieldKey)` 传入 `label` + `points`。

**过长滚动**：备注块超出可视高度时显示垂直滚动条（列表/工具条约 `26vh`、弹窗摘要约 `22vh`、字段备注约 `15vh`）；标题 `sticky` 固定，滚动条样式与流程图区一致。

---

## 12、文档与 Demo 对齐自检

> 维护规范或 `UI参考_Demo.html` 后，按本表核对。最近一次自检：**2026-06-22**。

| 章节 | 自检项 | UI 母版状态 |
| --- | --- | --- |
| §2 | Token 与 `:root` 一致 | ✅ 已对齐 |
| §3 | 按钮/分页非 `background`、当前页深蓝方块 | ✅ 已对齐 |
| §4 | `stripe`、斑马纹、选中米色、勾选深蓝、行列 `box-shadow` | ✅ 已对齐 |
| §4.3 | `DemoVxeGrid` + `ResizeObserver` + `recalculate` | ✅ 已对齐 |
| §4 | 左固定勾选+序号、右固定操作列；**禁止** fixed-wrapper `position:relative` | ✅ 已对齐 |
| §5 | 列表 `.tag` 插槽，禁止 `el-tag` | ✅ 已对齐 |
| §7 | 顶栏面包屑 + 侧栏三级菜单；任务单据 Tab 仅未完成数角标 | ✅ 已对齐 |
| §8 | 扁平 `page-panel`、列表自适应高度、工具条含「新增」 | ✅ 已对齐 |
| §8.1 | 弹窗无标题/底栏横线；参照选择无「选择」按钮；有效期 flex 复合控件；**默认居中非全屏** | ✅ 已对齐 |
| §9 | 前缀 `ui-ref-demo-v1:`、`sampleRows` / `ui:ai-mode` | ✅ 已对齐 |
| §10 | AI 面板 400×480、顶栏开关 | ✅ 已对齐 |
| §11 | 母版无备注卡（业务 Demo 另加） | ✅ 已说明 |

**已知差异（按 PRD 可变，非缺陷）**：

| 项目 | 母版示例 | 业务 Demo |
| --- | --- | --- |
| 左固定列 | 勾选 + 序号 | 可按 PRD 增加物料编码等 |
| 工具条危险钮 | 「批量结束」 | 按 PRD 改为批量删除等 |
| 列表种子 | 采购来料检 35 条 | 各模块 `SEED_*` |
| `DEMO_PREFIX` | `ui-ref-demo-v1:` | 业务 Demo 改项目前缀（物料：`agc-basic-demo-v1:`） |
| 业务 Demo 路径 | — | `04-Demo原型/01-源代码/初始化系统_Demo.html`（物料列表已按 PRD 落地，2026-06-18） |
| 分页 layout | `prev, pager, next, sizes, jumper, ->, total` | 物料 PRD：`total, sizes, prev, pager, next, jumper` |

**维护流程**：改视觉/交互 → 更新本文档对应节 → 同步 `UI参考_Demo.html` CSS/组件 → 跑 §12 表复核 → 业务 Demo 择机跟进。