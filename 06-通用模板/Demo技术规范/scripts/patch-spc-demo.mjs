#!/usr/bin/env node
/**
 * 向 初始化系统_Demo.html 注入 SPC资料 6 个子模块
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const demoPath = process.argv[2] || path.resolve(__dirname, '../../../04-Demo原型/01-源代码/初始化系统_Demo.html');

let html = fs.readFileSync(demoPath, 'utf8');
if (html.includes("currentMenu === 'spcrule'")) {
  console.log('SPC 模块已存在，跳过');
  process.exit(0);
}

// ── 1. 侧栏菜单 ──
const menuInsert = `          <el-sub-menu index="basic-spc-data">
            <template #title>
              <menu-icon name="clipboard"></menu-icon>
              <span class="menu-item-label">SPC资料</span>
            </template>
            <el-menu-item index="spc-rule-setting">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">规则设置</span>
            </el-menu-item>
            <el-menu-item index="spc-inspect-anomaly-auth">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">检验-判异授权</span>
            </el-menu-item>
            <el-menu-item index="spc-ctrl-anomaly-auth">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">中控-判异授权</span>
            </el-menu-item>
            <el-menu-item index="spc-inspect-query-scheme">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">检验-SPC查询方案</span>
            </el-menu-item>
            <el-menu-item index="spc-ctrl-query-scheme">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">中控-SPC查询方案</span>
            </el-menu-item>
            <el-menu-item index="spc-sigma-method">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">σ计算方法</span>
            </el-menu-item>
          </el-sub-menu>
`;
html = html.replace(
  `          </el-sub-menu>
          <el-sub-menu index="basic-lc">`,
  `          </el-sub-menu>
${menuInsert}          <el-sub-menu index="basic-lc">`
);

// ── 2. 页面面板（插入在数据字典之前）──
const pagesInsert = fs.readFileSync(path.join(__dirname, 'spc-demo-pages.html'), 'utf8');
html = html.replace('        <!-- 数据字典 -->', pagesInsert + '\n        <!-- 数据字典 -->');

// ── 3. 弹窗 ──
const dialogsInsert = fs.readFileSync(path.join(__dirname, 'spc-demo-dialogs.html'), 'utf8');
html = html.replace(
  '  <el-dialog v-model="dictTypeFormVisible"',
  dialogsInsert + '\n  <el-dialog v-model="dictTypeFormVisible"'
);

// ── 4. 种子数据与常量 ──
const seedInsert = fs.readFileSync(path.join(__dirname, 'spc-demo-seed.js'), 'utf8');
html = html.replace(
  'const SEED_IQAI_INSPECTS = buildSeedIqaiInspects();',
  seedInsert + '\nconst SEED_IQAI_INSPECTS = buildSeedIqaiInspects();'
);

// ── 5. setup 逻辑 ──
const setupInsert = fs.readFileSync(path.join(__dirname, 'spc-demo-setup.js'), 'utf8');
html = html.replace(
  '    const dictTypeKeyword = ref(\'\');',
  setupInsert + '\n    const dictTypeKeyword = ref(\'\');'
);

// ── 6. VALID_MENUS
html = html.replace(
  "'inspectautoinspect', 'inspectdoc'",
  "'inspectautoinspect', 'spcrule', 'spcinspectauth', 'spcctrlauth', 'spcinspectquery', 'spcctrlquery', 'spcsigma', 'inspectdoc'"
);

// ── 7. menuActive
const menuActiveBlock = `      inspectautoinspect: 'inspect-auto-inspect-list',
      spcrule: 'spc-rule-setting',
      spcinspectauth: 'spc-inspect-anomaly-auth',
      spcctrlauth: 'spc-ctrl-anomaly-auth',
      spcinspectquery: 'spc-inspect-query-scheme',
      spcctrlquery: 'spc-ctrl-query-scheme',
      spcsigma: 'spc-sigma-method',`;
html = html.replace(
  `      inspectautoinspect: 'inspect-auto-inspect-list',
      inspectdoc:`,
  menuActiveBlock + `
      inspectdoc:`
);

// ── 8. INSPECT_DATA_MENU_KEYS 后加 SPC_DATA_MENU_KEYS
html = html.replace(
  `const INSPECT_DATA_MENU_KEYS = ['inspectteam', 'inspectperson', 'inspectsamplepoint', 'inspectmethod', 'inspectitem', 'inspectplan', 'inspectsampleplan', 'inspectunitconv', 'inspectautoinspect'];`,
  `const INSPECT_DATA_MENU_KEYS = ['inspectteam', 'inspectperson', 'inspectsamplepoint', 'inspectmethod', 'inspectitem', 'inspectplan', 'inspectsampleplan', 'inspectunitconv', 'inspectautoinspect'];
const SPC_DATA_MENU_KEYS = ['spcrule', 'spcinspectauth', 'spcctrlauth', 'spcinspectquery', 'spcctrlquery', 'spcsigma'];`
);

// ── 9. menuOpeneds
html = html.replace(
  `if (INSPECT_DATA_MENU_KEYS.includes(currentMenu.value)) open.push('basic-insp-data');`,
  `if (INSPECT_DATA_MENU_KEYS.includes(currentMenu.value)) open.push('basic-insp-data');
      if (SPC_DATA_MENU_KEYS.includes(currentMenu.value)) open.push('basic-spc-data');`
);

// ── 10. breadcrumbMiddle
html = html.replace(
  `if (INSPECT_DATA_MENU_KEYS.includes(currentMenu.value)) return '检验资料';`,
  `if (SPC_DATA_MENU_KEYS.includes(currentMenu.value)) return 'SPC资料';
      if (INSPECT_DATA_MENU_KEYS.includes(currentMenu.value)) return '检验资料';`
);

// ── 11. breadcrumbTitle
const breadcrumbTitles = `      spcrule: '规则设置',
      spcinspectauth: '检验-判异授权',
      spcctrlauth: '中控-判异授权',
      spcinspectquery: '检验-SPC查询方案',
      spcctrlquery: '中控-SPC查询方案',
      spcsigma: 'σ计算方法',`;
html = html.replace(
  `      inspectautoinspect: '自动化报检',
      inspectdoc:`,
  `      inspectautoinspect: '自动化报检',
${breadcrumbTitles}
      inspectdoc:`
);

// ── 12. onMenuSelect
const onMenuSelectBlock = `      else if (index === 'spc-rule-setting') currentMenu.value = 'spcrule';
      else if (index === 'spc-inspect-anomaly-auth') currentMenu.value = 'spcinspectauth';
      else if (index === 'spc-ctrl-anomaly-auth') currentMenu.value = 'spcctrlauth';
      else if (index === 'spc-inspect-query-scheme') currentMenu.value = 'spcinspectquery';
      else if (index === 'spc-ctrl-query-scheme') currentMenu.value = 'spcctrlquery';
      else if (index === 'spc-sigma-method') currentMenu.value = 'spcsigma';`;
html = html.replace(
  `      else if (index === 'inspect-auto-inspect-list') currentMenu.value = 'inspectautoinspect';
      else if (index === 'inspect-doc-list')`,
  `      else if (index === 'inspect-auto-inspect-list') currentMenu.value = 'inspectautoinspect';
${onMenuSelectBlock}
      else if (index === 'inspect-doc-list')`
);

// ── 13. onMenuSelect reset state
const menuResetBlock = `      spcrFormVisible.value = false;
      spciaQueryExpanded.value = false;
      spciaSelectedIds.value = [];
      spciaFormVisible.value = false;
      spccaQueryExpanded.value = false;
      spccaSelectedIds.value = [];
      spccaFormVisible.value = false;
      spciqQueryExpanded.value = false;
      spciqSelectedIds.value = [];
      spciqFormVisible.value = false;
      spccqQueryExpanded.value = false;
      spccqSelectedIds.value = [];
      spccqFormVisible.value = false;`;
html = html.replace(
  `      iqaiFormVisible.value = false;
      iqaiMatPickerVisible.value = false;
      dictQueryExpanded.value = false;`,
  `      iqaiFormVisible.value = false;
      iqaiMatPickerVisible.value = false;
${menuResetBlock}
      dictQueryExpanded.value = false;`
);

// ── 14. return exports
const returnInsert = fs.readFileSync(path.join(__dirname, 'spc-demo-return.js'), 'utf8');
html = html.replace(
  '      onIqpstSample, onIqpstEndSample, onIqpstBatchEndSample, onIqpstSampleConfirm, onIqpstRefreshSampleNo, resetIqpstSample,',
  `      onIqpstSample, onIqpstEndSample, onIqpstBatchEndSample, onIqpstSampleConfirm, onIqpstRefreshSampleNo, resetIqpstSample,
${returnInsert}`
);

fs.writeFileSync(demoPath, html);
console.log('✓ SPC 模块已注入:', demoPath);
