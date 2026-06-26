import { chromium } from 'playwright';
import { fileURLToPath } from 'url';
import path from 'path';
import http from 'http';
import fs from 'fs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DEMO_DIR = path.resolve(__dirname, '../01-源代码');
const DEMO_FILE = '初始化系统_Demo.html';
const OUT = path.resolve(
  __dirname,
  '../../03-项目PRD/10-基础数据/01-基础资料/01-物料列表/原型截图'
);

fs.mkdirSync(OUT, { recursive: true });

function startServer(root) {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const urlPath = decodeURIComponent((req.url || '/').split('?')[0]);
      const file = path.join(root, urlPath === '/' ? DEMO_FILE : urlPath.replace(/^\//, ''));
      if (!file.startsWith(root) || !fs.existsSync(file)) {
        res.writeHead(404);
        res.end('Not found');
        return;
      }
      const ext = path.extname(file);
      const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };
      res.writeHead(200, { 'Content-Type': types[ext] || 'application/octet-stream' });
      fs.createReadStream(file).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      resolve({ server, baseUrl: `http://127.0.0.1:${port}/${encodeURIComponent(DEMO_FILE)}` });
    });
  });
}

function matCard(page) {
  return page.locator('.list-card').filter({ has: page.locator('.sub-tab', { hasText: '物料列表' }) });
}

async function waitApp(page, url) {
  await page.goto(`${url}?menu=material`, { waitUntil: 'domcontentloaded', timeout: 120000 });
  await page.waitForFunction(() => {
    const app = document.querySelector('#app');
    const card = [...document.querySelectorAll('.list-card')].find((el) => el.textContent.includes('物料列表') && el.offsetParent !== null);
    return app && !app.hasAttribute('v-cloak') && card && card.querySelector('table tbody tr');
  }, { timeout: 90000 });
  await page.waitForTimeout(1200);
}

async function shot(page, name, opts = {}) {
  const file = path.join(OUT, name);
  if (opts.selector) {
    const el = page.locator(opts.selector).first();
    await el.waitFor({ state: 'visible', timeout: 15000 });
    await el.screenshot({ path: file });
  } else if (opts.fullPage) {
    await page.screenshot({ path: file, fullPage: true });
  } else {
    await page.screenshot({ path: file });
  }
  console.log('saved', name);
}

async function closeDialogs(page) {
  await page.keyboard.press('Escape');
  await page.locator('.el-overlay').waitFor({ state: 'hidden', timeout: 3000 }).catch(() => {});
  await page.waitForTimeout(300);
}

async function openDialog(page, mode, rowIndex = 0) {
  await closeDialogs(page);
  const card = matCard(page);
  if (mode === 'add') {
    await card.locator('.t-actions button:has-text("新增")').click();
  } else {
    const label = mode === 'copy' ? '复制' : '编辑';
    const btn = card.locator('.tbl-wrap tbody tr').nth(rowIndex).locator(`td.col-op button:has-text("${label}")`);
    await btn.scrollIntoViewIfNeeded();
    await btn.evaluate((el) => el.click());
  }
  await page.locator('.el-overlay .el-dialog').waitFor({ state: 'visible', timeout: 15000 });
  await page.waitForTimeout(600);
}

async function main() {
  const { server, baseUrl } = await startServer(DEMO_DIR);
  const launchOpts = { headless: true };
  try {
    launchOpts.channel = 'chrome';
    var browser = await chromium.launch(launchOpts);
  } catch {
    browser = await chromium.launch({ headless: true });
  }

  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    await waitApp(page, baseUrl);

    await shot(page, '01-列表页.png');

    await openDialog(page, 'add');
    await shot(page, '02-新增物料弹窗.png', { selector: '.el-overlay .el-dialog' });
    await closeDialogs(page);

    await openDialog(page, 'edit', 0);
    await shot(page, '03-编辑物料弹窗.png', { selector: '.el-overlay .el-dialog' });
    await closeDialogs(page);

    await openDialog(page, 'copy', 0);
    await shot(page, '04-复制物料弹窗.png', { selector: '.el-overlay .el-dialog' });
    await closeDialogs(page);

    const card = matCard(page);
    await card.locator('.tbl-wrap tbody tr').first().locator('input[type="checkbox"]').evaluate((el) => { el.checked = true; el.dispatchEvent(new Event('change', { bubbles: true })); });
    await card.locator('button:has-text("批量删除")').evaluate((el) => el.click());
    const msgBox = page.locator('.el-message-box');
    await msgBox.waitFor({ state: 'visible', timeout: 8000 });
    await shot(page, '05-批量删除确认.png', { selector: '.el-message-box' });
    await page.locator('.el-message-box .el-button:has-text("取消")').click();

    const notes = matCard(page).locator('.list-notes-panel');
    if (await notes.count()) {
      await notes.first().scrollIntoViewIfNeeded();
      await page.waitForTimeout(400);
      await shot(page, '06-开发备注面板.png', { selector: '.list-notes-panel' });
    }
  } finally {
    await browser.close();
    server.close();
  }
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
