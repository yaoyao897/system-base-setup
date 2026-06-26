#!/usr/bin/env node
/**
 * 从 Axure 导出 HTML 中提取 Tab、弹窗、表头、备注表等结构化信息。
 * 用法：node extract-axure-html.mjs <path/to/页面.html>
 */
import fs from 'fs';

const htmlPath = process.argv[2];
if (!htmlPath) {
  console.error('用法: node extract-axure-html.mjs <html文件路径>');
  process.exit(1);
}

const html = fs.readFileSync(htmlPath, 'utf8');

function stripHtml(s) {
  return s
    .replace(/<[^>]+>/g, '')
    .replace(/&quot;/g, '"')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/\s+/g, ' ')
    .trim();
}

function extractTabs() {
  const tabs = [];
  for (const m of html.matchAll(
    /data-label="bnt-1"[^>]*selectiongroup="([^"]+)"[\s\S]*?<p><span>([^<]+)<\/span><\/p>/g
  )) {
    tabs.push({ group: m[1], name: m[2] });
  }
  return tabs;
}

function extractDialogs() {
  return [...new Set([...html.matchAll(/data-label="([^"]*弹窗[^"]*|详情窗)"/g)].map((m) => m[1]))];
}

function extractBoldHeaders(afterLabel) {
  const idx = html.indexOf(afterLabel);
  if (idx < 0) return [];
  const chunk = html.slice(idx, idx + 120000);
  const cols = [];
  for (const m of chunk.matchAll(/font-weight:700;">([^<]+)<\/span>/g)) {
    cols.push(m[1]);
    if (cols.length >= 30) break;
  }
  return cols;
}

function extractRemarkBlocks(label) {
  const blocks = [];
  let pos = 0;
  while (true) {
    const idx = html.indexOf(`<p><span>${label}</span></p>`, pos);
    if (idx < 0) break;
    const chunk = html.slice(idx, idx + 25000);
    const rows = [];
    const cells = [...chunk.matchAll(/<div id="[^"]*_text" class="text[^"]*">([\s\S]*?)<\/div>/g)];
    let row = [];
    for (const c of cells) {
      const t = stripHtml(c[1]);
      if (!t || t === label) continue;
      row.push(t);
      if (row.length === 3) {
        rows.push([...row]);
        row = [];
      }
    }
    if (rows.length) blocks.push(rows);
    pos = idx + 1;
  }
  return blocks;
}

const result = {
  file: htmlPath,
  tabs: extractTabs(),
  dialogs: extractDialogs(),
  listHeadersAfter单据状态: extractBoldHeaders('单据状态'),
  flowHeadersAfter流水状态: extractBoldHeaders('流水状态'),
  detailHeadersAfter出库仓库编码: extractBoldHeaders('出库仓库编码'),
  remark_功能备注: extractRemarkBlocks('功能备注'),
  remark_数据备注: extractRemarkBlocks('数据备注'),
};

console.log(JSON.stringify(result, null, 2));
