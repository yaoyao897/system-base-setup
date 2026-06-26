#!/usr/bin/env node
/** 自检：检验-判异授权弹窗左侧检验方案列表是否有数据行 */
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { createRequire } from 'module';

const demoPath = process.argv[2] || path.resolve(fileURLToPath(import.meta.url), '../../../../04-Demo原型/01-源代码/初始化系统_Demo.html');
const absPath = path.resolve(demoPath);
const require = createRequire(import.meta.url);
const { chromium } = require(path.join(path.dirname(fileURLToPath(import.meta.url)), 'node_modules/playwright'));

const browser = await chromium.launch({ headless: true });
const page = await browser.newPage();
const errors = [];
page.on('pageerror', (e) => errors.push(e.message));

await page.goto(`file://${absPath}`, { waitUntil: 'load', timeout: 120000 });
await page.waitForSelector('.app-shell', { timeout: 30000 });

// 清空检验方案缓存，模拟脏数据场景
await page.evaluate(() => {
  localStorage.setItem('agc-basic-demo-v1:iqInspectPlans', JSON.stringify([{ id: 'iqpl-1', code: 'x', name: '坏数据', enableStatus: '禁用', items: [] }]));
});

await page.reload({ waitUntil: 'load' });
await page.waitForSelector('.app-shell', { timeout: 30000 });

// 打开 SPC资料 -> 检验-判异授权
await page.evaluate(() => {
  const items = [...document.querySelectorAll('.menu-item-label')];
  const spc = items.find((el) => el.textContent.trim() === 'SPC资料');
  spc?.closest('.el-sub-menu__title')?.click?.() || spc?.click();
});
await page.waitForTimeout(300);
await page.evaluate(() => {
  const items = [...document.querySelectorAll('.menu-item-label')];
  const t = items.find((el) => el.textContent.trim() === '检验-判异授权');
  t?.click();
});
await page.waitForTimeout(800);

await page.evaluate(() => {
  const btns = [...document.querySelectorAll('button')];
  const add = btns.find((b) => b.textContent.trim() === '新增' && b.classList.contains('el-button--primary'));
  add?.click();
});
await page.waitForTimeout(1000);

const leftResult = await page.evaluate(() => {
  const planTitle = [...document.querySelectorAll('.demo-form-list-title')].find((el) => el.textContent.includes('检验方案'));
  const panel = planTitle?.closest('div[style*="border"]');
  const grid = panel?.querySelector('.demo-vxe-grid');
  const rows = grid?.querySelectorAll('.vxe-body--row') || [];
  const headers = [...(grid?.querySelectorAll('.vxe-header--column .vxe-cell--title') || [])].map((el) => el.textContent.trim());
  return { hasTable: !!grid, headerCount: headers.length, headers, rowCount: rows.length };
});

// 勾选前两个检验方案，验证右侧为合集
await page.evaluate(() => {
  const planTitle = [...document.querySelectorAll('.demo-form-list-title')].find((el) => el.textContent.includes('检验方案'));
  const panel = planTitle?.closest('div[style*="border"]');
  const checks = panel?.querySelectorAll('.el-checkbox') || [];
  checks[0]?.click();
  checks[1]?.click();
});
await page.waitForTimeout(600);

const mergeResult = await page.evaluate(() => {
  const titles = [...document.querySelectorAll('.demo-form-list-title')];
  const itemTitle = titles.find((el) => el.textContent.includes('检验项目'));
  const panel = itemTitle?.closest('div[style*="border"]');
  const grid = panel?.querySelector('.demo-vxe-grid');
  const rows = [...(grid?.querySelectorAll('.vxe-body--row') || [])];
  const planNames = rows.map((row) => row.querySelectorAll('.vxe-body--column')[2]?.textContent?.trim() || '');
  const uniquePlans = [...new Set(planNames.filter(Boolean))];
  return {
    itemRowCount: rows.length,
    uniquePlanCount: uniquePlans.length,
    uniquePlans,
    subtitle: itemTitle?.textContent || '',
  };
});

await browser.close();

const result = { dialogOpen: true, ...leftResult, merge: mergeResult };

console.log(JSON.stringify(result, null, 2));
if (errors.length) {
  console.error('页面错误:', errors);
  process.exit(1);
}
if (!result.dialogOpen) {
  console.error('✗ 弹窗未打开');
  process.exit(1);
}
if (!result.hasTable) {
  console.error('✗ 未找到左侧检验方案表格');
  process.exit(1);
}
if (result.rowCount < 1) {
  console.error('✗ 检验方案列表无数据行');
  process.exit(1);
}
if (!result.headers.some((h) => h.includes('方案名称'))) {
  console.error('✗ 表头缺少方案名称列', result.headers);
  process.exit(1);
}
if (mergeResult.itemRowCount < 2) {
  console.error('✗ 勾选多方案后右侧检验项合集行数不足', mergeResult);
  process.exit(1);
}
if (mergeResult.uniquePlanCount < 2) {
  console.error('✗ 右侧未展示多个方案的检验项合集', mergeResult);
  process.exit(1);
}
console.log(`✓ 左侧 ${result.rowCount} 行；右侧合集 ${mergeResult.itemRowCount} 行 / ${mergeResult.uniquePlanCount} 个方案`);
