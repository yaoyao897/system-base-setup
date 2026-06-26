#!/usr/bin/env python3
"""Wrap empty-pack + production page-panels in demoUiMode conditional for APP/PC switching."""

FILE = "/Users/yuanjie/PARA/01_Projects/20260612_系统基础_方案搭建/04-Demo原型/01-源代码/初始化系统_Demo.html"

with open(FILE, "r", encoding="utf-8") as f:
    content = f.read()

# Find the closing </div> of a page-panel
def find_panel_close(body_start):
    rest = content[body_start:]
    next_panel_start = rest.find('<div class="page-panel" v-else-if="')
    if next_panel_start < 0:
        next_panel_start = rest.find('<div class="page-panel" v-if="')
    if next_panel_start < 0:
        return -1
    prefix = rest[:next_panel_start]
    close_at = prefix.rfind('</div>')
    if close_at >= 0:
        return body_start + close_at
    return -1

# Find body content start after opening tag
def find_body_start(panel_start):
    tag_end = content.find('>', panel_start)
    if tag_end < 0:
        return -1
    after = content[tag_end + 1:]
    i = 0
    while i < len(after) and after[i] in '\n ':
        i += 1
    return tag_end + 1 + i

module_names = [
    'emptypackout', 'emptyinbound', 'emptyreturn', 'emptyissue',
    'productioninbound', 'productionreturn', 'productionpick',
]

app_placeholders = {
    'emptypackout': '请通过侧栏\n空包材出厂 进入APP执行页',
    'emptyinbound': '空包材入厂 · APP版开发中',
    'emptyreturn': '空包材退回 · APP版开发中',
    'emptyissue': '空包材领用 · APP版开发中',
    'productioninbound': '生产入库 · APP版开发中',
    'productionreturn': '生产退料 · APP版开发中',
    'productionpick': '生产领料 · APP版开发中',
}

edits = []

for name in module_names:
    marker = f"currentMenu === '{name}'\""
    pos = content.find(marker)
    if pos < 0:
        print(f"  {name}: NOT FOUND")
        continue

    panel_start = content.rfind('<div class="page-panel"', 0, pos)
    if panel_start < 0:
        print(f"  {name}: no page-panel opening")
        continue

    body_start = find_body_start(panel_start)
    if body_start < 0:
        print(f"  {name}: no body start")
        continue

    panel_end = find_panel_close(body_start)
    if panel_end < 0:
        print(f"  {name}: no panel close")
        continue

    body = content[body_start:panel_end]
    label = app_placeholders[name]

    new_body = f'''<div v-if="demoUiMode === 'pc'">
{body}
        </div>
        <div v-if="demoUiMode === 'app'" style="display:flex;align-items:center;justify-content:center;min-height:60vh;color:#8c8c8c;font-size:14px">
          <el-empty description="{label}">
            <el-button size="small" @click="currentMenu = 'app-home'">返回首页</el-button>
          </el-empty>
        </div>
'''

    edits.append((body_start, panel_end, new_body))
    print(f"  {name}: wrapped")

# Apply in reverse
for start, end, new_body in reversed(edits):
    content = content[:start] + new_body + content[end:]

with open(FILE, "w", encoding="utf-8") as f:
    f.write(content)

print(f"\nWrapped {len(edits)} modules.")
