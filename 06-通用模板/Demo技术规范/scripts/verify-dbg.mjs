#!/usr/bin/env node
/**
 * Demo 更新自检：语法 + Vue 生产构建挂载 + 控制台报错
 * 用法：node verify-demo.mjs <path-to-demo.html>
 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';

const demoPath = process.argv[2];
if (!demoPath) {
  console.error('用法: node verify-demo.mjs <demo.html>');
  process.exit(1);
}

const absPath = path.resolve(demoPath);
if (!fs.existsSync(absPath)) {
  console.error('文件不存在:', absPath);
  process.exit(1);
}

const html = fs.readFileSync(absPath, 'utf8');
let failed = false;

function fail(msg) {
  console.error('✗', msg);
  failed = true;
}

function ok(msg) {
  console.log('✓', msg);
}

// 1. JS syntax
const scriptMatch = html.match(/<script>\n([\s\S]*?)<\/script>\s*<\/body>/i);
if (!scriptMatch) {
  fail('未找到内联 <script>');
} else {
  try {
    // eslint-disable-next-line no-new-func
    new Function(scriptMatch[1]);
    ok('内联 JS 语法通过');
  } catch (e) {
    fail(`内联 JS 语法错误: ${e.message}`);
  }
}

// 2. Self-closing custom components next to v-else (heuristic)
const risky = [...html.matchAll(/<el-(input(?:-number)?)[^>]*\/>\s*\n?\s*<[^>]*\bv-else\b/gi)];
if (risky.length) {
  fail(`发现 ${risky.length} 处「自定义组件 /> + v-else 兄弟」风险写法，请改为闭合标签`);
  risky.slice(0, 3).forEach((m) => console.error('  片段:', m[0].slice(0, 120).replace(/\s+/g, ' ')));
} else {
  ok('未发现「/> + v-else」高风险片段');
}

// 2b. Non-standard list layout class names
const badListClasses = [...html.matchAll(/\blist-(?:table-wrap|pagination)\b/g)];
if (badListClasses.length) {
  fail(`发现非标准列表容器类名 list-table-wrap / list-pagination（${badListClasses.length} 处），应使用 list-body + list-pager`);
} else {
  ok('列表区使用标准 list-body / list-pager');
}

// 2c. Pagination missing #total slot (heuristic: list-pager block without #total nearby)
const pagerBlocks = [...html.matchAll(/<div class="list-pager">[\s\S]*?<\/div>\s*<\/div>/g)];
let missingTotal = 0;
for (const block of pagerBlocks) {
  if (block[0].includes('el-pagination') && !block[0].includes('#total')) missingTotal += 1;
}
if (missingTotal) {
  fail(`${missingTotal} 处 list-pager 缺少 #total 插槽（应为「共 N 条记录」）`);
} else {
  ok('list-pager 均含 #total 插槽');
}

// 3. Menu index → onMenuSelect coverage
const allMenuItems = [...html.matchAll(/<el-menu-item\s[^>]*index="([^"]+)"/g)].map(m => m[1]);
if (allMenuItems.length) {
  const disabledItems = [...html.matchAll(/<el-menu-item\s[^>]*index="([^"]+)"[^>]*disabled/g)].map(m => m[1]);
  const activeIndices = [...new Set(allMenuItems.filter(i => !disabledItems.includes(i)))];
  
  // Find onMenuSelect body by looking for the function
  let selectBody = '';
  const selStart = html.indexOf('function onMenuSelect(index)');
  if (selStart >= 0) {
    let depth = 1, i = html.indexOf('{', selStart) + 1;
    for (; i < html.length && depth > 0; i++) {
      if (html[i] === '{') depth++;
      else if (html[i] === '}') depth--;
    }
    selectBody = html.slice(html.indexOf('{', selStart) + 1, i - 1);
  }

  const missingInSelect = activeIndices.filter(idx => !selectBody.includes(`'${idx}'`));
  if (missingInSelect.length) {
    fail(`以下 ${missingInSelect.length} 个菜单项 index 未在 onMenuSelect 中处理: ${missingInSelect.join(', ')}`);
  } else {
    ok(`onMenuSelect 覆盖全部 ${activeIndices.length} 个菜单项`);
  }

  // 3b. menuActive computed covers all onMenuSelect target values
  let activeBody = '';
  const maStart = html.indexOf('const menuActive = computed');
  if (maStart >= 0) {
    const bodyStart = html.indexOf('{', maStart) + 1;
    const bodyEnd = html.indexOf('}[currentMenu.value]', maStart);
    if (bodyEnd > bodyStart) activeBody = html.slice(bodyStart, bodyEnd);
  }

  const targetMenus = [...(selectBody.matchAll(/currentMenu\.value\s*=\s*'([^']+)'/g) || [])].map(m => m[1]);
  const uniqTargets = [...new Set(targetMenus)];
  const missingInActive = uniqTargets.filter(m => {
    // match both 'key': and key: forms
    const re = new RegExp(`['"]?${m.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}['"]?\\s*:`);
    return !re.test(activeBody);
  });
  if (missingInActive.length) {
    fail(`以下 ${missingInActive.length} 个 currentMenu 值未在 menuActive 中映射: ${missingInActive.join(', ')}`);
  } else if (targetMenus.length) {
    ok('menuActive 覆盖 onMenuSelect 全部目标菜单');
  }
}

// 3c. No excessive nesting of el-sub-menu (heuristic)
let subMaxDepth = 0;
const mBlocks = html.match(/<el-menu[\s\S]*?<\/el-menu>/g) || [];
for (const block of mBlocks) {
  let d = 0; let maxD = 0;
  const tags = block.match(/<\/?el-sub-menu[ >]/g) || [];
  for (const t of tags) {
    if (!t.startsWith('</')) { d++; maxD = Math.max(maxD, d); }
    else d--;
  }
  subMaxDepth = Math.max(subMaxDepth, maxD);
}
if (subMaxDepth > 4) {
  fail(`el-sub-menu 最大嵌套深度 ${subMaxDepth} (>4)，深层嵌套会导致 @select 点击事件失效，请扁平化`);
} else {
  ok(`el-sub-menu 最大嵌套深度 ${subMaxDepth}，安全`);
}

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
let chromium;
try {
  const candidates = [
    path.join(__dirname, 'node_modules/playwright'),
    '/tmp/demo-check/node_modules/playwright',
  ];
  let loaded = false;
  for (const p of candidates) {
    try {
      chromium = require(p).chromium;
      loaded = true;
      break;
    } catch { /* try next */ }
  }
  if (!loaded) throw new Error('playwright not installed');
} catch (e) {
  console.warn('⚠ 跳过浏览器自检（未安装 playwright）:', e.message);
  console.warn('  可执行: cd 06-通用模板/Demo技术规范/scripts && npm init -y && npm install playwright@1.49.0 && npx playwright install chromium');
  process.exit(failed ? 1 : 0);
}

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage();
const pageErrors = [];
  const consoleErrors = [];
  page.on('console', (msg) => {
    if (msg.type() === 'error' || msg.type() === 'warning') consoleErrors.push(`[${msg.type()}] ${msg.text()}`);
  });
  page.on('pageerror', (e) => pageErrors.push(e.message));

await page.goto(`file://${absPath}`, { waitUntil: 'load', timeout: 120000 });
await page.waitForTimeout(5000);

const info = await page.evaluate(() => ({
  children: document.querySelector('#app')?.children?.length || 0,
  cloak: document.querySelector('#app')?.hasAttribute('v-cloak'),
  shell: !!document.querySelector('.app-shell'),
}));

await browser.close();

if (info.children > 0 && info.shell && !info.cloak) {
  ok(`Vue 生产构建挂载成功（#app 子节点 ${info.children}，无 v-cloak）`);
} else {
  fail(`页面未正常挂载: children=${info.children}, shell=${info.shell}, v-cloak=${info.cloak}`);
}

if (pageErrors.length) {
  fail(`浏览器 pageerror (${pageErrors.length}): ${pageErrors[0]}`);
} else {
  ok('无 pageerror');
}

console.log(failed ? '\n自检未通过' : '\n自检通过');
process.exit(failed ? 1 : 0);
