# Demo 更新 SOP

> 每次修改 `*_Demo.html`（含 `04-Demo原型/01-源代码/` 与 PRD 副本）后，**必须完成本节自检再交付**，避免打开页面空白。  
> 模块级待办与批次进度见 **[01-对话记录/HTML-Demo任务清单.md](../../01-对话记录/HTML-Demo任务清单.md)**；改完 Demo 后同步更新该文件。

---

## 1、更新前

| 步骤 | 说明 |
| --- | --- |
| 读规范 | 涉及 UI/弹窗/表格时先查 [前端框架及UI规范.md](./前端框架及UI规范.md) |
| 小步提交 | 单次改动聚焦一个模块或一类问题，便于定位 |

---

## 2、更新后必做自检（强制）

### 2.1 静态检查

```bash
# 在 Demo 所在目录执行；将路径换成实际文件
node 06-通用模板/Demo技术规范/scripts/verify-demo.mjs \
  "04-Demo原型/01-源代码/初始化系统_Demo.html"
```

脚本会检查：

1. 内联 `<script>` **语法**是否可解析
2. 使用 **vue.global.prod.js** 时页面能否挂载（`#app` 有子节点、无 `v-cloak`）
3. 控制台 **pageerror** 是否为 0

**任一项失败即视为未通过，禁止交付。**

### 2.2 浏览器冒烟（建议与脚本二选一或都做）

```bash
cd 04-Demo原型/01-源代码
python3 -m http.server 8877
```

浏览器访问 `http://127.0.0.1:8877/初始化系统_Demo.html`（**勿用 `file://`**），确认：

- 侧栏与默认列表页正常显示
- 本次改动涉及的弹窗能打开、列表有表头
- **列表页**：表格左缘与工具条对齐；分页右对齐且总条数为「共 N 条记录」
- F12 Console 无红色报错

### 2.3 同步副本

若项目约定存在 PRD 侧 Demo 副本（如 `03-项目PRD/PC/10-基础数据/初始化系统_Demo.html`），**源文件自检通过后**再 `cp` 同步。

---

## 3、常见「整页空白」原因

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 整页空白、`#app` 仍带 `v-cloak` | Vue **生产构建**模板编译失败（如 compiler-30） | 看 Console；修复模板后重跑自检 |
| 整页空白 | `setup` 运行时抛错（如 `reactive` 内 `ref` 误用 `.value`） | 修复脚本逻辑 |
| `file://` 打开异常 | CDN / 模块策略限制 | 必须用 HTTP 服务 |
| 弹窗内列表空白 | 弹窗内 `vxe-grid` 高度为 0 或未换组件 | 弹窗列表加 `fixed-height`，见 UI 规范 §8.1.3 |

### 3.1 模板硬性规则（DOM 内模板）

Vue **DOM 内模板**对自定义组件 **不支持** 自闭合 `/>`。下列写法会把后续兄弟节点解析成子节点，导致 `v-if` / `v-else` 断裂、生产环境编译失败：

```html
<!-- 错误：span 会被吃进 el-input-number -->
<el-input-number v-if="cond" v-model="row.qty" />
<span v-else>{{ row.qty }}</span>

<!-- 正确 -->
<el-input-number v-if="cond" v-model="row.qty"></el-input-number>
<span v-else>{{ row.qty }}</span>
```

`el-input`、`el-input-number`、`el-select` 等 **一律使用闭合标签**（与 UI 规范 §8.1.2 一致）。

**凡 `v-if` / `v-else` 与自定义组件相邻时，优先检查是否误用 `/>`。**

### 3.2 列表区贴边 / 分页错位

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 表格左缘与工具条「共 N 条」不对齐 | 未用标准 `list-body`（误用 `list-table-wrap` 等无样式容器） | 表格 + 分页包在 `list-body` 内（`padding: 0 20px 12px`，与 `list-toolbar` 一致） |
| 分页整块偏左、未靠右 | `el-pagination` 误设 `width:100%` 导致控件贴左 | `.list-pager` 用 `display:flex; justify-content:flex-end`；**勿**给 `el-pagination` 设满宽 |
| 总条数与翻页控件脱节 | 使用非标准 `list-pagination` 容器 | 使用 `list-pager` + `layout` 含 `->, total` |
| 总条数文案不符合规范 | 缺 `#total` 插槽 | `<template #total="{ total }">共 {{ total }} 条记录</template>` |

**列表区标准骨架**（与 UI 规范 §8 一致）：

```html
<section class="list-area list-area--with-bottom">
  <div class="list-toolbar">…</div>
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

**禁止** 自造 `list-table-wrap`、`list-pagination` 等未在规范中定义的列表容器类名。

---

## 4、Agent / 自动化改 Demo 时的要求

1. 改完 Demo **必须**执行 `scripts/verify-demo.mjs`，不得仅做语法检查就结束。
2. 若自检失败，**先修复再继续**其他任务。
3. 交付说明中注明：自检已通过 / 未通过原因。

---

## 5、HTML 文件读取 SOP（Axure → PRD / Demo）

> 适用：`05-项目资料/亚格盛_PC_二阶段_html/*.html` 等 Axure 导出页。  
> 目标：从 HTML **完整提取** Tab、字段、弹窗、备注，落盘 PRD 或改 Demo 时**不遗漏、不简化**。

### 5.1 读取前

| 步骤 | 说明 |
| --- | --- |
| 定位 HTML | 与 PRD 目录同名的 `.html`（如 `空包材出厂.html` ↔ `03-项目PRD/.../空包材出厂/`） |
| 勿整文件人工通读 | 单文件常 1MB+，应脚本 + 分段 `grep`/`read` |
| 对照 PRD 骨架 | 先列出应有子文档：页面 PRD、列表页、新增编辑、详情、字段备注清单 |

---

## 6、PRD → Demo 生成 SOP

> 适用：从 `03-项目PRD/` 的 PRD 文档生成或更新 `04-Demo原型/01-源代码/` 下的 Demo HTML。  
> 核心原则：**严格按 PRD 内容渲染，不遗漏、不省略、不新增、不删除**。

**原始 SOP 原文（五步口诀）：**

```
PRD生成demo的SOP如下：
1、提前读取DEMO的前端UI规范
2、严格按照PRD内容进行demo更新
  先读取页面PRD，明确模块整体逻辑和数据走向
  再读取字段备注清单，明确所有字段内容，做到不遗漏不省略
  再根据逐个页面内容进行demo内容排版的渲染，做到不遗漏不省略不新增不删除，
3、更新demo，自检demo逻辑完整性
4、至少生成5条逻辑完整，类型全面的mock数据
5、自检demo生成后可能产生的技术问题
  页面空白、列表表头堆叠问题、列表贴边问题、分页栏显示问题等
```

---

### 6.1 生成前：读规范

| 步骤 | 说明 |
| --- | --- |
| 读 UI 规范 | 先完整阅读 [前端框架及UI规范.md](./前端框架及UI规范.md)，掌握组件库、色板、列表骨架、弹窗标准、选择器规范 |
| 读 UI 参考 | 打开 [UI参考_Demo.html](./UI参考_Demo.html) 了解标准骨架结构，新模块须从此复制 |

### 6.2 读 PRD（严格顺序，层层递进）

| 顺序 | 文档 | 目的 |
| --- | --- | --- |
| 1 | `页面PRD.md` | 明确模块整体逻辑、数据走向、菜单路径、Tab 结构、弹窗一览 |
| 2 | `字段备注清单.md` | **明确所有字段**：12 列全量矩阵（模块、来源、控件、必填性、列表/详情展示……），做到不遗漏不省略 |
| 3 | `列表页.md` | 查询区、工具条、列定义、行操作、分页、弹窗 |
| 4 | `新增编辑页.md` | 表头字段、明细区（子 Tab、工具条、列定义）、校验规则、底部按钮 |
| 5 | `详情页.md` | 表头信息区（只读）、明细区、底部操作 |

### 6.3 生成 Demo

| 步骤 | 说明 |
| --- | --- |
| 侧栏注册 | 在 `sideNav` 中注册菜单项（`menuKey` + 层级路径） |
| Tab 模板 | 添加对应 `<page-panel v-if="currentMenu === 'menuKey'" />` 的页面面板 |
| 列表区 | 使用标准骨架：`list-area` → `list-toolbar` → `list-body` → `demo-vxe-grid` + `list-pager`（含 `#total` 插槽） |
| 弹窗 | 居中 `el-dialog`，非全屏（常规表单 `960px`，选择器 `1000px`）；`append-to-body` |
| 列配置 | 所有列常量以大写定义（`PR_COLUMNS`），再赋值给小写变量（`const prColumns = PR_COLUMNS`）供模板使用 |
| DOM 模板 | 禁止 `/>` 自闭合自定义组件；`el-input`/`el-select`/`el-input-number` 等一律使用闭合标签 |
| Mock 数据 | 至少生成 **5 条**逻辑完整、状态覆盖全面的种子数据（覆盖待执行/执行中/已完成/已关闭等各状态） |

### 6.4 自检（强制）

#### 6.4.1 脚本自检

```bash
node 06-通用模板/Demo技术规范/scripts/verify-demo.mjs \
  "04-Demo原型/01-源代码/初始化系统_Demo.html"
```

检查项：
1. 内联 `<script>` 语法可解析
2. `/>` + `v-else` 高风险片段
3. 非标准列表容器类名（`list-table-wrap` / `list-pagination`）
4. `list-pager` 含 `#total` 插槽
5. Vue 生产构建挂载（`#app` 有子节点、无 `v-cloak`）
6. 浏览器 `pageerror`

**任一项失败 → 修复后重跑，通过前禁止交付。**

#### 6.4.2 手动自检清单

| 检查点 | 说明 |
| --- | --- |
| 页面空白 | `setup()` 是否所有 ref/computed 均正确赋值并 return |
| 列表表头堆叠 | `demo-vxe-grid` columns 是否正确传入、slot 名称是否匹配 |
| 列表贴边 | 表格 + 分页是否包在 `list-body` 内；`el-pagination` 勿设 `width:100%` |
| 分页栏异常 | 总条数是否为「共 N 条记录」；分页控件是否靠右 |
| 变量未赋值 | 大写常量是否已赋值给对应小写变量（最常见的空白页原因之一） |
| 未注册组件 | 是否引用了未导入的组件（如 Element Plus Icons 中的 `<Search />` 等） |

### 6.5 同步副本与任务清单

```bash
# 自检通过后同步 PRD 副本
cp "04-Demo原型/01-源代码/初始化系统_Demo.html" \
  "03-项目PRD/PC/10-基础数据/初始化系统_Demo.html"
```

更新 **[01-对话记录/HTML-Demo任务清单.md](../../01-对话记录/HTML-Demo任务清单.md)**：修改 Demo 状态、追加 §六 变更记录。