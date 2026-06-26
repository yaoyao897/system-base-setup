#!/usr/bin/env node
/**
 * 根据 wms-modules.json + 亚格盛 PC 二阶段 HTML 批量生成/更新 WMS 模块 PRD。
 * 用法：node generate-wms-prd.mjs [--force]
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '../../..');
const CONFIG = JSON.parse(fs.readFileSync(path.join(__dirname, '../wms-modules.json'), 'utf8'));
const FORCE = process.argv.includes('--force');

const NOISE = new Set([
  '首页', '查询', '重置', '更多↓↑', '更多', '设置', '保存', '取消', '确定', '删除', '备注', '序号', 'x',
  '数据列表', '刷新', '导出数据', '批量删除', '新增', '编辑', '详情', '导入数据', '打印标签', '列设置',
  '高度', '缓存', '列展示', '序号列', '勾选列', '确定导出数据', '取消全部', '选中全部', '恢复默认',
  '功能按钮', '文件命名', '公共条件：', '个人条件', '公共/个人条件', '跳至', '页', '关联查询',
  '固定在左侧', '固定在右侧', '拖拽移动', '点击后，冻结在左侧边栏', '重置', '名称',
]);

function rel(from, to) {
  return path.relative(from, to).split(path.sep).join('/');
}

function extractFields(html, pageName) {
  const spans = [...html.matchAll(/<p><span>([^<]+)<\/span><\/p>/g)]
    .map((m) => m[1].trim().replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&'));
  const business = spans.filter((t) => {
    if (t.length < 2 || t.length > 28) return false;
    if (NOISE.has(t)) return false;
    if (/^\d+$/.test(t)) return false;
    if (t.startsWith('数据字段') || t.startsWith('列') || t.startsWith('*')) return false;
    if (t.includes('数据源') || t.includes('表单') || t.includes('账号') || t.includes('静态json')) return false;
    if (t.includes('、') && t.length > 20) return false;
    if (/^[a-z]\./.test(t) || /^\d+[、．.]/.test(t)) return false;
    if (t.includes('默认为') || t.includes('数据列表')) return false;
    return /单|号|状态|日期|编码|名称|类型|仓库|物料|数量|部门|人员|客户|供应|批|库|包|瓶|条码|流水|冻结|报废|工序|工艺|等级|合格|备货|入厂|出厂|领用|退回|转移|转序|盘点|过期|库存|阀门|年检|外包|拆分|合并|拆组|解冻/.test(t);
  });
  const tabLabels = [...html.matchAll(/<p><span>([^<]{2,12})<\/span><\/p>/g)]
    .map((m) => m[1].trim())
    .filter((t) => t === pageName || t.includes(pageName.slice(0, 2)));
  return {
    fields: [...new Set(business)].slice(0, 20),
    tabs: [...new Set(tabLabels)].slice(0, 3),
  };
}

function htmlPath(name, custom) {
  if (custom === null) return null;
  const file = custom || `${name}.html`;
  return path.join(ROOT, CONFIG.htmlRoot, file);
}

function prdDir(mod) {
  if (mod.leafPath) {
    return path.join(ROOT, CONFIG.prdRoot, mod.leafPath);
  }
  const subBase = path.basename(mod.subGroup).replace(/^\d+-/, '');
  if (mod.name === subBase) {
    return path.join(ROOT, CONFIG.prdRoot, mod.group, mod.subGroup);
  }
  return path.join(ROOT, CONFIG.prdRoot, mod.group, mod.subGroup, mod.name);
}

function navBack(modDir) {
  const parts = modDir.replace(ROOT + path.sep, '').split(path.sep);
  const prdIdx = parts.indexOf('03-项目PRD');
  const depth = parts.length - prdIdx - 1;
  return '../'.repeat(depth) + '00-PRD导航.md';
}

function genPagePrd(mod, modDir, htmlRel, extracted) {
  const back = navBack(modDir);
  const proto = htmlRel
    ? `**原型参考**：[${mod.name}.html](${htmlRel})（亚格盛 PC 二阶段）`
    : '**原型参考**：PC 二阶段暂无独立页（见模块说明）';
  const also = mod.alsoIn ? `\n> **QMS 同源 PRD**：[\`${mod.alsoIn}\`](../${path.basename(mod.alsoIn)}/)（质量管理侧共用数据模型）` : '';
  const desc = describeModule(mod);
  const flow = dataFlow(mod);

  return `# ${mod.name} · 页面 PRD

> **所属菜单**：${mod.menu}
> ${proto}
> **文档关系**：本文件为模块级总览；页面交互细节见同目录子文档。${also}

---

## 需求描述

${desc}

---

## 数据流转

${flow}

---

## 子文档索引

| 文档 | 说明 |
| --- | --- |
| [列表页.md](./列表页.md) | 查询区、工具条、列表与分页 |
| [字段备注清单.md](./字段备注清单.md) | 字段口径（对齐原型 ${mod.name}） |
| [新增编辑页.md](./新增编辑页.md) | 新增/编辑/确认（单据类） |
| [详情页.md](./详情页.md) | 单据详情（只读） |

${extracted.fields.length ? `\n> **原型摘录字段**（自动提取，实现以配置为准）：${extracted.fields.join('、')}` : ''}

[← 返回 PRD 导航](${back})
`;
}

function describeModule(mod) {
  const m = {
    warehouse_doc: `${mod.name}为仓储业务**单据**，维护头信息 + 明细行（物料/包材、数量、仓库库位等），驱动库存账务与流水码状态回写。支持列表查询、新增/编辑、详情、确认/关闭；状态随下游执行回写。`,
    barcode_doc: `${mod.name}为**条码管理单据**，维护条码拆组/合并/报废/冻结等业务，关联流水码档案、固定包材档案与仓储出入库。`,
    master: `${mod.name}为 WMS **主数据配置**，供包材工艺路线、检查工序等引用；支持列表维护、启用禁用。`,
    master_serial: `${mod.name}管理**外包材流水条码**实例档案，规则对齐流水码档案，支持新增、打印与库存状态回写。`,
    config: `${mod.name}配置 APP 端扫码/信息查看的字段展示与权限，按包材类型区分模板。`,
    report: `${mod.name}为**查询/报表页**，只读展示库存、过期、待报废、冻结中等数据，支持导出。`,
    trace: mod.name === '固定包材流转履历'
      ? '固定包材流转履历按**固定包材档案**维度展示入厂、领用、回库、销售等生命周期事件，与仓储单据、条码管理联动。'
      : `${mod.name}支撑批次正向/反向追溯，汇聚生产、仓储、质量事件写入关系表或导图展示。`,
  };
  return m[mod.type] || m.warehouse_doc;
}

function dataFlow(mod) {
  if (mod.type === 'warehouse_doc') {
    return `\`\`\`text
订单/主数据（物料、仓库、包材）
      │
      ▼
${mod.name}单据
      │
      ├─▶ 库存账务 / 库位余额
      └─▶ 流水码档案状态回写
\`\`\`

| 方向 | 说明 |
| --- | --- |
| 写入 | 手工新增、选单带入、对接 |
| 读出 | 报表、追溯、下游选单 |
| 状态变更 | 待执行→执行中→已完成/已关闭 |`;
  }
  if (mod.type === 'barcode_doc') {
    return `\`\`\`text
流水码/外包材档案
      │
      ▼
${mod.name}
      │
      └─▶ 档案状态、绑定关系、库存位置
\`\`\``;
  }
  if (mod.type === 'trace') {
    return `\`\`\`text
仓储/生产/质量业务事件
      │
      ▼
${mod.name}
      │
      └─▶ 追溯查询 / 导图展示
\`\`\``;
  }
  return `\`\`\`text
主数据维护 → 业务单据引用
\`\`\``;
}

function genListPage(mod, extracted) {
  const tab = mod.tabLabel || mod.name;
  const isReport = mod.type === 'report' || mod.type === 'trace';
  const isMaster = mod.type === 'master' || mod.type === 'config' || mod.type === 'master_serial';
  const docNo = mod.docNoField || `${mod.name}单号`;
  const cols = buildColumns(mod, extracted, isReport, isMaster);

  const toolbar = isReport
    ? `| 导出 | 导出当前查询结果 |
| 设置 | 列/表格设置（齿轮图标） |`
    : `| 新增 | 打开 [新增编辑页.md](./新增编辑页.md) |
| 批量删除 | 仅 **待执行** 可删；二次确认 |
| 导出 | 勾选/查询结果导出 |
| 设置 | 列/表格设置（齿轮图标） |`;

  const rowOps = isReport
    ? `| — | 报表页无行内写操作 | — |`
    : `| 详情 | 每行 | [详情页.md](./详情页.md) |
| 编辑 | **待执行** | [新增编辑页.md](./新增编辑页.md) |`;

  return `# ${mod.name} · 列表页规范

## 1、页面概述

| 项目 | 内容 |
| --- | --- |
| 所属系统 | WMS（亚格盛） |
| 页面名称 | ${mod.name}列表页 |
| 页面路径 | 以实现为准 |
| 访问入口 | 侧边菜单：**${mod.menu.replace(/ → /g, ' → ')}** |
| 骨架结构 | Tab「${tab}」+ 查询区 + 工具条 + 数据列表 + 分页 |
| 关联文档 | [字段备注清单.md](./字段备注清单.md)、[新增编辑页.md](./新增编辑页.md)、[详情页.md](./详情页.md) |
| 原型来源 | [${mod.name}.html](../../../../${CONFIG.htmlRoot}/${mod.name}.html) |

---

## 2、页面布局

| 位置 | 内容 |
| --- | --- |
| 面包屑 | **首页 / ${mod.name}** |
| Tab | **${tab}**（单 Tab 高亮，与原型一致） |
| 主体 | 查询区 → 工具条 → 数据列表 → 分页 |

---

## 3、查询区

| 区域 | 说明 |
| --- | --- |
| 左侧（查询条件） | 由 **基线自定义配置** 维护；常见筛选项见 [字段备注清单.md](./字段备注清单.md)「可筛选=是」${extracted.fields.length ? `；原型可见：${extracted.fields.slice(0, 8).join('、')}` : ''} |
| 右侧（查询按钮） | **查询**（筛选并重置分页为第 1 页）、**重置**（清空条件）、**更多**（展开其余筛选项） |

---

## 4、工具条

| 按钮 | 说明 |
| --- | --- |
${toolbar}

---

## 5、列表区

### 5.1 列定义（与原型顺序一致）

| 列名 | 说明 | 固定 |
| --- | --- | --- |
${cols}

### 5.2 行操作

| 操作 | 条件 | 行为 |
| --- | --- | --- |
${rowOps}

### 5.3 其他

| 项 | 规格 |
| --- | --- |
| 排序 | 默认创建时间倒序（报表以实现为准） |
| 分页 | 默认 10 条/页；10/20/50/100 |

---

## 6、反馈文案

| 场景 | 文案 |
| --- | --- |
| 未勾选删除 | 请先勾选数据 |
| 非待执行不可删 | 仅待执行状态的单据可删除 |
| 导出成功 | 导出任务已创建，请稍后在下载中心查看 |
`;
}

function buildColumns(mod, extracted, isReport, isMaster) {
  const lines = [
    '| 勾选列 | 键 `id` | 左 |',
    '| 序号 | 行号 | - |',
  ];
  if (isMaster) {
    lines.push('| 编码 | 本表唯一 | 左 |');
    lines.push('| 名称 | 文本 | - |');
    lines.push('| 启用状态 | 启用/禁用；状态标签 | - |');
    lines.push('| 备注 | 省略；未填 `-` | - |');
    lines.push('| 行操作 | **编辑** | 右 |');
    return lines.join('\n');
  }
  if (isReport) {
    const extra = (mod.extraColumns || extracted.fields).slice(0, 6);
    extra.forEach((c) => lines.push(`| ${c} | 见字段备注 | - |`));
    if (!extra.length) {
      lines.push('| （业务列） | 见字段备注清单 | - |');
    }
    return lines.join('\n');
  }
  const docNo = mod.docNoField || `${mod.name}单号`;
  lines.push(`| 单据状态 | 待执行/执行中/已完成/已关闭；状态标签 | - |`);
  lines.push(`| ${docNo} | 本表唯一 | 左 |`);
  (mod.extraColumns || []).forEach((c) => lines.push(`| ${c} | 见字段备注 | - |`));
  lines.push('| 备注 | 省略；未填 `-` | - |');
  lines.push('| 行操作 | **详情**、**编辑** | 右 |');
  return lines.join('\n');
}

function genFieldRemarks(mod, extracted) {
  const rows = [];
  let i = 1;
  const add = (name, src, required = '否', list = '是', filter = '是') => {
    rows.push(`| ${i++} | 主表 | ${name} | ${src} | — | ${required} | ${list} | ${filter} | — |`);
  };
  if (mod.type === 'master' || mod.type === 'config') {
    add('编码', '手工录入', '是');
    add('名称', '手工录入', '是');
    add('启用状态', '下拉', '是');
    add('备注', '手工录入');
    add('创建人', '系统', '否', '是', '否');
    add('创建时间', '系统', '否', '是', '否');
  } else if (mod.type === 'report' || mod.type === 'trace') {
    (extracted.fields.length ? extracted.fields : ['业务字段1', '业务字段2']).forEach((f) => add(f, '系统回写/查询', '否', '是', '部分'));
  } else {
    add(mod.docNoField || `${mod.name}单号`, '系统编号', '是');
    add('单据状态', '系统', '是');
    add('单据日期', '日期', '是');
    (mod.extraColumns || []).forEach((c) => add(c, '主数据带出/手工', '部分'));
    extracted.fields.slice(0, 8).forEach((f) => {
      if (!rows.some((r) => r.includes(f))) add(f, '手工/带出');
    });
    add('备注', '手工录入');
    add('创建人', '系统', '否', '否', '是');
    add('创建时间', '系统', '否', '否', '是');
  }

  return `# ${mod.name} · 字段备注清单

> 所属页面：[列表页.md](./列表页.md)、[新增编辑页.md](./新增编辑页.md)、[详情页.md](./详情页.md)  
> 口径对齐原型 \`${mod.name}.html\`；列表列/筛选项以基线自定义配置为准。

## 字段来源术语

| 术语 | 说明 |
| --- | --- |
| 手工录入 | 用户输入 |
| 系统编号 | 规则生成，表内唯一 |
| 主数据带出 | 选物料/仓库/客户等后自动填充 |
| 系统 | 创建人、时间、状态回写 |

## 主表字段

| 序号 | 模块 | 字段名 | 来源 | 取值 | 必填 | 列表展示 | 可筛选 | 备注 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
${rows.join('\n')}

## 明细行（单据类）

| 字段 | 说明 |
| --- | --- |
| 物料/包材 | 选单或扫码带入 |
| 计划数量 | 正数 |
| 仓库/库位 | 主数据 |
| 批号 | 批次管理物料必填 |
`;
}

function genFormPage(mod, mode) {
  const title = mode === 'detail' ? '详情页' : '新增编辑页';
  return `# ${mod.name} · ${title}规范

## 1、页面概述

| 项目 | 内容 |
| --- | --- |
| 打开入口 | 列表 **${mode === 'detail' ? '详情' : '新增/编辑'}** |
| 原型 | [${mod.name}.html](../../../../${CONFIG.htmlRoot}/${mod.name}.html) |

---

## 2、表头信息区

| 字段 | 控件 | 规格 |
| --- | --- | --- |
| ${mod.docNoField || mod.name + '单号'} | 输入框 | 必填；系统编号；编辑只读 |
| 单据状态 | 只读 | 系统回写 |
| 单据日期 | 日期 | 必填 |
| 备注 | 输入框 | 选填 |

---

## 3、明细区

| 项 | 规格 |
| --- | --- |
| 工具条 | 选择物料/包材、批量删除明细行 |
| 列 | 物料编码～单位自动带出；计划数量必填 |
| 校验 | 至少 1 行明细；数量 > 0 |

---

## 4、底部操作

| 按钮 | 说明 |
| --- | --- |
| 取消 | 关闭弹窗 |
| 保存 | 校验表头；状态 **待完善**（若启用审批流） |
| 确认 | 全量校验后 **待执行** 并回写库存 |
`;
}

function writeIfNeeded(filePath, content, force) {
  if (!force && fs.existsSync(filePath)) {
    const old = fs.readFileSync(filePath, 'utf8');
    if (old.includes('待编写') || old.includes('占位') || old.includes('待补充') || old.length < 400) {
      fs.writeFileSync(filePath, content);
      return 'updated';
    }
    return 'skipped';
  }
  if (!fs.existsSync(filePath) || force) {
    fs.mkdirSync(path.dirname(filePath), { recursive: true });
    fs.writeFileSync(filePath, content);
    return fs.existsSync(filePath) ? 'written' : 'created';
  }
  return 'skipped';
}

// —— module group READMEs ——
const GROUP_READMES = {
  '21-条码管理': `# 条码管理 · 模块说明

> 对应系统菜单「条码管理」（WMS 拆包一级菜单）。包材/外包材条码全生命周期，与 \`10-基础数据/02-容器资料\`、\`20-仓储管理\` 联动。  
> 原 \`40-钢瓶管理/07～09\` 目录已迁移至本模块（钢瓶业务仍见 \`40-钢瓶管理\`）。

| 序号 | 子模块 | 功能点 | PRD |
| --- | --- | --- | --- |
| 01 | 固定包材流转履历 | 固定包材流转履历 | 🟡 |
| 02 | 流水码拆组 | 流水码拆分、流水码合并 | 🟡 |
| 03 | 外包材拆组 | 外包材拆组 | 🟡 |
| 04 | 报废处理 | 待报废清单、报废处理 | 🟡 |
| 05 | 异常冻结 | 冻结中清单、异常冻结、冻结解除 | 🟡 |

[← 返回 PRD 导航](../00-PRD导航.md)
`,
  '22-批次追溯': `# 批次追溯 · 模块说明

> 对应系统菜单「批次追溯」。WMS 拆包可与 QMS \`50-质量管理/06-批次追溯\` 共用数据模型。

| 序号 | 功能模块 | PRD | QMS 同源 |
| --- | --- | --- | --- |
| 01 | 批次关系事件表 | 🟡 | ✅ |
| 02 | 批次追溯导图 | 🟡 | ✅ |

[← 返回 PRD 导航](../00-PRD导航.md)
`,
};

let stats = { created: 0, updated: 0, skipped: 0 };

for (const [group, content] of Object.entries(GROUP_READMES)) {
  const p = path.join(ROOT, CONFIG.prdRoot, group, '00-模块说明.md');
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, content);
  stats.created++;
}

for (const mod of CONFIG.modules) {
  const dir = prdDir(mod);
  fs.mkdirSync(dir, { recursive: true });

  const listPath = path.join(dir, '列表页.md');
  if (CONFIG.skipIfHasListPage && mod.skipIfHasListPage !== false && fs.existsSync(listPath) && !FORCE) {
    const old = fs.readFileSync(listPath, 'utf8');
    if (old.length > 800 && !old.includes('待补充')) {
      stats.skipped++;
      continue;
    }
  }

  const hp = htmlPath(mod.name, mod.html);
  let extracted = { fields: [], tabs: [] };
  if (hp && fs.existsSync(hp)) {
    extracted = extractFields(fs.readFileSync(hp, 'utf8'), mod.name);
    if (mod.tabLabel && !extracted.tabs.includes(mod.tabLabel)) extracted.tabs.unshift(mod.tabLabel);
  }

  const htmlRel = hp ? rel(dir, hp) : null;
  const files = {
    '页面PRD.md': genPagePrd(mod, dir, htmlRel, extracted),
    '列表页.md': genListPage(mod, extracted),
    '字段备注清单.md': genFieldRemarks(mod, extracted),
  };
  if (mod.type === 'warehouse_doc' || mod.type === 'barcode_doc') {
    files['新增编辑页.md'] = genFormPage(mod, 'form');
    files['详情页.md'] = genFormPage(mod, 'detail');
  }

  for (const [name, content] of Object.entries(files)) {
    const fp = path.join(dir, name);
    const r = writeIfNeeded(fp, content, FORCE);
    if (r === 'skipped') stats.skipped++;
    else stats[r === 'updated' ? 'updated' : 'created']++;
  }
}

// 更新流水码档案原型链接
const snPagePrd = path.join(ROOT, CONFIG.prdRoot, '10-基础数据/02-容器资料/01-包材资料/01-流水码档案/页面PRD.md');
if (fs.existsSync(snPagePrd)) {
  let t = fs.readFileSync(snPagePrd, 'utf8');
  if (t.includes('待补充')) {
    t = t.replace(
      '> **原型参考**：待补充（对齐亚格盛 PC 二阶段 HTML）',
      '> **原型参考**：[流水码档案.html](../../../../../../05-项目资料/亚格盛_PC_二阶段_html/流水码档案.html)（亚格盛 PC 二阶段）',
    );
    fs.writeFileSync(snPagePrd, t);
    stats.updated++;
  }
}

console.log('WMS PRD 生成完成:', stats);
