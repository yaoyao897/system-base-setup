---
name: prd-to-demo
description: Convert PRD specifications into Demo HTML pages. Read PRD documents (页面PRD, 列表页, 新增编辑页, 详情页, 字段备注清单) under 03-项目PRD/ and build or modify the corresponding Demo HTML under 04-Demo原型/. Use when the user asks to build a Demo page from PRD, convert PRD to Demo, implement Demo from PRD specs, or update an existing Demo based on PRD changes.
---

# PRD → Demo 生成与更新

## 适用场景

- 从 `03-项目PRD/` 目录下的 PRD 文档生成或更新 `04-Demo原型/01-源代码/` 下的 Demo HTML
- Demo HTML 基于 **Vue 3 DOM 内模板**，无需构建工具
- 涉及的 PRD 文档：`页面PRD.md`、`列表页.md`、`新增编辑页.md`、`详情页.md`、`字段备注清单.md`

---

## 前置必读

开始任何 Demo 修改前，**必须先读**以下规范文件：

1. **[前端框架及UI规范.md](../../06-通用模板/Demo技术规范/前端框架及UI规范.md)** — 组件库、色板、列表骨架、弹窗标准、选择器等规范
2. **[UI参考_Demo.html](../../06-通用模板/Demo技术规范/UI参考_Demo.html)** — 无业务逻辑的规范骨架，新模块应从此复制标准结构

---

## 操作步骤

> **核心原则**：严格按 PRD 内容渲染，**不遗漏、不省略、不新增、不删除**。

### Step 1：搜集 PRD 输入（严格顺序，层层递进）

读取目标模块对应的 PRD 文档，按以下顺序依次阅读，不跳读：

| 顺序 | 文档 | 目的 |
| --- | --- | --- |
| 1 | `页面PRD.md` | 明确模块整体逻辑、数据走向、菜单路径、Tab 结构、弹窗一览 |
| 2 | `字段备注清单.md` | **明确所有字段**：12 列全量矩阵（模块、来源、控件、必填性、列表/详情展示……），做到不遗漏不省略 |
| 3 | `列表页.md` | 查询区、工具条、列定义、行操作、分页、弹窗 |
| 4 | `新增编辑页.md` | 表头字段、明细区（子 Tab、工具条、列定义）、校验规则、底部按钮 |
| 5 | `详情页.md` | 表头信息区（只读）、明细区、底部操作 |

```
03-项目PRD/PC/<目录>/<模块名>/
├── 页面PRD.md        → ① 先读：页面概述、Tab 结构、弹窗说明
├── 字段备注清单.md    → ② 再读：完整字段矩阵，不遗漏任何字段
├── 列表页.md          → ③ 查询区、工具条、列定义、行操作、分页
├── 新增编辑页.md      → ④ 表头字段、明细区、校验规则、底部按钮
└── 详情页.md          → ⑤ 表头信息区（只读）、明细区、底部操作
```

**必须完整阅读每份 PRD 文档**，不遗漏字段、弹窗、校验规则。

### Step 2：提取关键设计元素

从 PRD 中提取并汇总：

| 元素 | 来源 | 用途 |
|------|------|------|
| 菜单路径 / menu key | 页面PRD | 侧栏路由注册 |
| Tab 列表 | 页面PRD | 页面 Tab 结构 |
| 查询条件 | 列表页 | `list-toolbar` 查询区 |
| 工具条按钮 | 列表页 | 新增/批量删除/导出/设置等 |
| 列定义（列名、顺序、宽度、固定） | 列表页 §6.1 | `vxe-grid` columns |
| 行操作 | 列表页 | 列表最后一列操作区 |
| 弹窗类型与内容 | 页面PRD + 列表页 | 弹窗 component |
| 表单字段（名、控件、规格） | 新增编辑页 + 字段备注清单 | 新增/编辑弹窗表单 |
| 明细区（子 Tab、工具条、列定义） | 新增编辑页 | 单据明细编辑区 |
| 详情区（表头只读 + 明细） | 详情页 | 详情弹窗/页面 |
| 校验规则 | 新增编辑页 | 表单验证 |
| 状态流转 | 字段备注清单 | 状态标签/操作按钮显隐 |

### Step 3：构建 / 修改 Demo HTML

#### 3a. 新模块接入

1. 在 `04-Demo原型/01-源代码/初始化系统_Demo.html` 的侧栏 `sideNav` 数组中注册菜单项（`menuKey` + 路径）
2. 添加对应的 **Tab 组件**（`<template v-if="current === 'menuKey'">`）
3. 按照 UI 规范构建页面结构

#### 3b. 列表区标准骨架

**必须使用**以下标准结构（与 UI 规范 §8 一致）：

```html
<section class="list-area list-area--with-bottom">
  <div class="list-toolbar">
    <!-- 查询条件 + 工具条按钮 -->
  </div>
  <div class="list-body">
    <demo-vxe-grid … />
    <div class="list-pager">
      <el-pagination layout="prev, pager, next, sizes, jumper, ->, total" …>
        <template #total="{ total }">共 {{ total }} 条记录</template>
      </el-pagination>
    </div>
  </div>
</section>
```

**禁止**自造 `list-table-wrap`、`list-pagination` 等未在规范中定义的类名。

#### 3c. 弹窗标准骨架

业务弹窗默认居中、非全屏；常规表单约 `960px` / `max-width: 70vw`，选择器约 `1000px`。

#### 3d. DOM 内模板硬性规则

- **禁止**自闭合自定义组件 `/>`：`<el-input-number />` → `<el-input-number></el-input-number>`
- 尤其邻接 `v-if` / `v-else` 时：`/>` 会把后续兄弟节点解析成子节点，导致渲染断裂
- `el-input`、`el-input-number`、`el-select` 等 **一律使用闭合标签**

#### 3e. 选择器弹窗

选择器弹窗须包含 checkbox/radio 列、底栏「清除/确认」按钮（见 UI 规范 §8.1.3）。

#### 3f. 列配置规范

所有列常量以大写定义（如 `PR_COLUMNS`），再赋值给小写变量（如 `const prColumns = PR_COLUMNS`）供模板使用。**漏掉赋值是最常见的空白页原因之一。**

#### 3g. Mock 数据

至少生成 **5 条**逻辑完整、状态覆盖全面的种子数据：
- 覆盖各业务状态（如待执行/执行中/已完成/已关闭）
- 覆盖各字段取值类型（数字、文本、日期、枚举等）
- 数据之间互有差异，能真实反映列表渲染效果

---

### Step 4：自检（强制）

改完 Demo **必须**执行自检脚本，不得仅做语法检查就结束：

```bash
node 06-通用模板/Demo技术规范/scripts/verify-demo.mjs \
  "04-Demo原型/01-源代码/初始化系统_Demo.html"
```

脚本检查项：
1. 内联 `<script>` 语法是否可解析
2. `/>` + `v-else` 高风险片段
3. 非标准列表容器类名
4. `list-pager` 是否含 `#total` 插槽
5. **侧栏菜单项全覆盖**：每个 `el-menu-item` index 是否在 `onMenuSelect` 中有对应分支
6. **`menuActive` 映射完整**：`onMenuSelect` 中所有 `currentMenu` 目标值是否在 `menuActive` 查表中有映射
7. **侧栏子菜单最深嵌套**：`el-sub-menu` 嵌套层级 ≤ 4（超过会导致点击事件失效）
8. Vue 生产构建挂载（`#app` 有子节点、无 `v-cloak`）
9. 浏览器 `pageerror`

**任一项失败即视为未通过，必须修复后重新自检。**

#### 4a. 手动自检清单

脚本自检通过后，还需确认以下常见问题：

| 检查点 | 说明 |
| --- | --- |
| 页面空白 | `setup()` 是否所有 ref/computed 均正确赋值并 return |
| **侧栏点击无反应** | `onMenuSelect` 是否覆盖所有菜单项 index；`menuActive` 查表是否完整；`el-sub-menu` 嵌套是否 ≤ 4 层（超过会导致 Element Plus `@select` 事件丢失） |
| 列表表头堆叠 | `demo-vxe-grid` columns 是否正确传入、slot 名称是否匹配 |
| 列表贴边 | 表格 + 分页是否包在 `list-body` 内；`el-pagination` 勿设 `width:100%` |
| 分页栏异常 | 总条数是否为「共 N 条记录」；分页控件是否靠右 |
| 变量未赋值 | 大写常量是否已赋值给对应小写变量（最常见的空白页原因之一） |
| 未注册组件 | 是否引用了未导入的组件（如 Element Plus Icons 中的 `<Search />` 等） |

### Step 5：浏览器冒烟（建议）

```bash
cd 04-Demo原型/01-源代码
python3 -m http.server 8877
```

浏览器访问 `http://127.0.0.1:8877/初始化系统_Demo.html`（勿用 `file://`），确认：
- 侧栏与默认列表页正常显示
- 本次改动涉及的弹窗能打开、列表有表头
- 表格左缘与工具条对齐；分页右对齐且总条数为「共 N 条记录」
- F12 Console 无红色报错

### Step 6：同步副本

自检通过后同步 PRD 副本：

```bash
cp "04-Demo原型/01-源代码/初始化系统_Demo.html" \
  "03-项目PRD/PC/10-基础数据/初始化系统_Demo.html"
```

### Step 7：更新任务清单

更新 **[01-对话记录/HTML-Demo任务清单.md](../../01-对话记录/HTML-Demo任务清单.md)**：
- 修改对应模块的 Demo 状态（🔲 → ✅）
- 在 §六（变更记录）追加本次变更条目
- 若为新增模块，同步更新 §二/§三 进度

---

## 常见问题速查

| 现象 | 原因 | 处理 |
|------|------|------|
| 整页空白、`#app` 仍带 `v-cloak` | Vue 生产构建模板编译失败 | 看 Console；修复模板后重跑自检 |
| 整页空白 | `setup` 运行时抛错 | 修复脚本逻辑 |
| `file://` 打开异常 | CDN / 模块策略限制 | 必须用 HTTP 服务 |
| 弹窗内列表空白 | 弹窗内 `vxe-grid` 高度为 0 | 弹窗列表加 `fixed-height`（UI 规范 §8.1.3） |
| 表格左缘与工具条不对齐 | 未用标准 `list-body` | 表格 + 分页包在 `list-body` 内 |
| 分页整块偏左 | `el-pagination` 误设 `width:100%` | `list-pager` 用 `display:flex; justify-content:flex-end` |
| 总条数与翻页控件脱节 | 使用非标准容器 | 用 `list-pager` + `layout` 含 `->, total` |
| 总条数文案不符合规范 | 缺 `#total` 插槽 | `<template #total="{ total }">共 {{ total }} 条记录</template>` |
| `v-if` / `v-else` 断裂 | 自闭合 `/>` 吃掉兄弟节点 | 改用闭合标签 |
| 侧栏点击页面不切换 | `onMenuSelect` 漏覆盖菜单 index；`el-sub-menu` 嵌套 >4 层 | 补全 `onMenuSelect` 分支；扁平化子菜单结构；跑 `verify-demo.mjs` 自动检测 |

---

## 快速命令

```bash
# 自检
node 06-通用模板/Demo技术规范/scripts/verify-demo.mjs \
  "04-Demo原型/01-源代码/初始化系统_Demo.html"

# 同步 PRD 副本
cp "04-Demo原型/01-源代码/初始化系统_Demo.html" \
  "03-项目PRD/PC/10-基础数据/初始化系统_Demo.html"

# 本地预览
cd "04-Demo原型/01-源代码" && python3 -m http.server 8877
```
