# WMS PRD 批量生成说明

根据 [wms-modules.json](./wms-modules.json) 与 `05-项目资料/亚格盛_PC_二阶段_html/*.html` 批量生成/更新 WMS 模块 PRD。

## 用法

```bash
node 06-通用模板/PRD生成规范/scripts/generate-wms-prd.mjs
node 06-通用模板/PRD生成规范/scripts/generate-wms-prd.mjs --force
```

- 默认：仅覆盖含「待编写 / 占位 / 待补充」或内容过短的文档
- `--force`：强制覆盖已生成文档

## 产出结构（每叶子模块）

- `页面PRD.md` — 需求描述、数据流转、子文档索引
- `列表页.md` — 查询区、工具条、列表列、反馈文案
- `字段备注清单.md` — 主表字段口径
- 单据类另含 `新增编辑页.md`、`详情页.md`

## 维护

新增 WMS 模块时在 `wms-modules.json` 追加条目，必要时指定 `leafPath`、`extraColumns`、`docNoField`。
