---
name: publish-dev
description: Publish the dev-version demo by regenerating it from the full demo. Reads 02-背景说明/开发版本模块内容.md for module list, copies 初始化系统_Demo.html to 初始化系统_开发版本.html, replaces the PC sidebar menu with only the listed modules, adjusts JS constants, and commits the result. Use when the user asks to publish, update, or regenerate the dev version.
---

# Publish Dev Version Demo

Rebuild `04-Demo原型/01-源代码/初始化系统_开发版本.html` from the latest
`初始化系统_Demo.html` with a reduced menu.

## Workflow

### Step 1: Read the module list

Read `02-背景说明/开发版本模块内容.md`. It defines the modules that appear
in the dev version sidebar.

### Step 2: Copy the full demo

```bash
cp 04-Demo原型/01-源代码/初始化系统_Demo.html 04-Demo原型/01-源代码/初始化系统_开发版本.html
```

### Step 3: Update title and logo

Replace:
- `<title>` content → `亚格盛 开发版本 · 基础数据`
- `.app-aside__logo` text → `亚格盛 · 开发版本`

### Step 4: Replace the PC menu

Find the HTML block from `<el-menu v-if="demoUiMode === 'pc'"` up to
`<el-menu v-else` (exclusive), and replace with a menu that contains only
the modules from Step 1.

**Menu structure rules:**
- Top-level `<el-sub-menu index="basic">` with title `基础数据`
- Each group from the md file becomes a `<el-sub-menu>` under `basic`
- Items inside each group are `<el-menu-item>` entries
- Use standard `index` attributes matching the original demo's naming:

| Menu label | index |
|---|---|
| 物料列表 | `basic-material` |
| 物料单位换算 | `basic-mat-unit-conv` |
| 客户列表 | `basic-customer` |
| 供应商列表 | `basic-supplier` |
| 单位列表 | `basic-unit` |
| 数据字典 | `basic-dict` |
| 仓库列表 | `warehouse-list` |
| 库存预警 | `stock-warning-list` |
| 检查工序 | `inspect-process-list` |
| 检查工艺 | `inspect-craft-list` |
| 采购订单 | `purchase-order-list` |
| 销售订单 | `sales-order-list` |
| 桶装/袋桶档案 | `barrel-archive-list` |
| 槽车档案 | `tanker-archive-list` |
| 不锈钢瓶档案 | `ss-bottle-archive-list` |
| 气瓶档案 | `cylinder-archive-list` |
| 储罐档案 | `tank-archive-list` |
| 反应系统档案 | `reactor-system-archive-list` |
| APP 信息查看配置 | `app-info-config-list` |

**IMPORTANT:** Do NOT add `disabled` to any menu item. All listed modules
are active in the dev version.

Do NOT include menus that are not in the md file (e.g. 流水码档案, 包材工序,
包材工艺, 仓储管理, 质量管理, etc.) — those are full-demo-only.

### Step 5: Adjust JS constants

After replacing the menu, update these JS constants to match:

1. **`PACK_ARCHIVE_MENU_KEYS`** — set to the list of archive-type items
   present in the dev menu (barrelarchive, tankerarchive, tankarchive,
   ssbottlearchive, cylinderarchive).

2. **`PACK_OTHER_MENU_KEYS`** — set to `['appinfoconfig', 'reactorsystemarchive']`
   (non-archive items under 包材资料).

3. **`PACK_MENU_KEYS`** — spread of the above two. Update `CONTAINER_MENU_KEYS`
   to spread only `PACK_MENU_KEYS`.

4. Add any new menu keys to `VALID_MENUS`, `menuActive`, `onMenuSelect`,
   `breadcrumbTitle`, and `DEMO_STUB_MENU_KEYS`.

5. Fix `menuOpeneds` — since the dev menu has `basic-pack` directly under
   `basic` (not nested under `basic-container`), simplify the logic to:
   ```js
   if (PACK_MENU_KEYS.includes(currentMenu.value)) open.push('basic-pack');
   ```

6. Fix `breadcrumbMiddle` — change `CONTAINER_MENU_KEYS` reference to
   `PACK_MENU_KEYS`.

7. Fix `breadcrumbGroup` — return `''` (no nested grouping in dev menu).

### Step 6: Verify

Run this check:
```bash
python3 -c "
import re
with open('04-Demo原型/01-源代码/初始化系统_开发版本.html', 'r', encoding='utf-8') as f:
    c = f.read()
script = c[c.index('<script>'):c.rindex('</script>')]
b = 0
for ch in script:
    if ch == '{': b += 1
    elif ch == '}': b -= 1
print('Brace balance:', b)
"
```

Verify the brace balance is 0.

### Step 7: Commit

```bash
git add "04-Demo原型/01-源代码/初始化系统_开发版本.html"
git commit -m "feat: update dev version demo with latest module list"
```

## Menu-to-key mapping reference

When the md file lists a module name that differs from the HTML label,
use the PRD-standard name for the menu item text and map to the correct
`index` and JS key:

| md label | HTML label | index | JS key |
|---|---|---|---|
| 袋桶档案 | 桶装档案 | barrel-archive-list | barrelarchive |
| 仓库列表 | 仓库列表 | warehouse-list | warehouse |
| APP 信息查看配置 | APP 信息查看配置 | app-info-config-list | appinfoconfig |
