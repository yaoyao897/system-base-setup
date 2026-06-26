# 项目资料

存放客户侧原始资料与调研产出；**优先使用引用（符号链接）**，避免与源项目重复维护多份副本。

## 目录

| 路径 | 类型 | 说明 |
| --- | --- | --- |
| [客户资料](./客户资料/) | 目录 | 客户提供的文档、表格等待补充 |
| [亚格盛_PC_一阶段_html](./亚格盛_PC_一阶段_html/) | **引用** | Axure 导出的 PC 端一阶段 HTML 原型（约 138 页） |
| [亚格盛_PC_二阶段_html](./亚格盛_PC_二阶段_html/) | **引用** | Axure 导出的 PC 端二阶段 HTML 原型（约 121 页） |
| [亚格盛_APP_一阶段_html](./亚格盛_APP_一阶段_html/) | **引用** | Axure 导出的 APP 端一阶段 HTML 原型（约 110 页） |
| [亚格盛_APP_二阶段_html](./亚格盛_APP_二阶段_html/) | **引用** | Axure 导出的 APP 端二阶段 HTML 原型（约 177 页） |

## 亚格盛 MES HTML 原型（引用）

| 项 | 内容 |
| --- | --- |
| 源项目 | `20260226_亚格盛MES_项目调研` |
| 源根路径 | `/Users/yuanjie/PARA/01_Projects/20260226_亚格盛MES_项目调研` |
| 形式 | 符号链接；**非复制**，源目录更新后本路径自动同步 |
| 推荐入口 | 各包下 [start.html](./亚格盛_PC_二阶段_html/start.html) 或 [index.html](./亚格盛_PC_二阶段_html/index.html) |

### 分包索引

| 本仓库路径 | 源路径 | 端 | 阶段 | 入口 |
| --- | --- | --- | --- | --- |
| [亚格盛_PC_一阶段_html](./亚格盛_PC_一阶段_html/) | `…/亚格盛_PC_一阶段_html` | PC | 一阶段 | [start.html](./亚格盛_PC_一阶段_html/start.html) |
| [亚格盛_PC_二阶段_html](./亚格盛_PC_二阶段_html/) | `…/亚格盛_PC_二阶段_html` | PC | 二阶段 | [start.html](./亚格盛_PC_二阶段_html/start.html) |
| [亚格盛_APP_一阶段_html](./亚格盛_APP_一阶段_html/) | `…/亚格盛_APP_一阶段_html` | APP | 一阶段 | [start.html](./亚格盛_APP_一阶段_html/start.html) |
| [亚格盛_APP_二阶段_html](./亚格盛_APP_二阶段_html/) | `…/亚格盛_APP_二阶段_html` | APP | 二阶段 | [start.html](./亚格盛_APP_二阶段_html/start.html) |

> 在 Finder / 浏览器中打开上述入口即可浏览全站页面；单页 HTML 亦可在目录内按文件名检索（如 `物料列表.html`、`采购订单.html` 等）。

### 使用说明

- **完整版系统菜单以 PC 二阶段为准**（仓储/生产/钢瓶/能源等 MES 主链路）；一阶段为质量/SPC/实验室/仪器专项子集，见 [页面清单](../02-背景说明/03-页面清单与功能清单.md)。
- PRD / Demo 编写时，可对照原型中的布局、字段与交互口径；叶子页默认对齐 **PC 二阶段** HTML 文件名。
- 若源路径迁移，请在本目录重新执行 `ln -sfn <新源路径> <链接名>` 更新链接。
- 请勿将原型整包复制进本仓库，以免与调研项目版本分叉。

### 重建链接（源路径变更时）

```bash
SRC="/Users/yuanjie/PARA/01_Projects/20260226_亚格盛MES_项目调研"
DST="/Users/yuanjie/PARA/01_Projects/20260612_系统基础_方案搭建/05-项目资料"
for name in 亚格盛_PC_一阶段_html 亚格盛_PC_二阶段_html 亚格盛_APP_一阶段_html 亚格盛_APP_二阶段_html; do
  ln -sfn "$SRC/$name" "$DST/$name"
done
```
