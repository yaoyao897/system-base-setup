#!/usr/bin/env python3
"""Insert 采购入库 and 采购退料 modules into 初始化系统_Demo.html"""

import re

DEMO_PATH = '04-Demo原型/01-源代码/初始化系统_Demo.html'

with open(DEMO_PATH, 'r', encoding='utf-8') as f:
    content = f.read()

# ==================== 1. PC Sidebar: insert wms-purchase inside wms-mgmt ====================
# Find the PC sidebar wms-mgmt closing block (line ~822-823)
pc_marker = '          </el-sub-menu>\n        </el-sub-menu>\n      </el-menu>\n      <el-menu v-else'
# Insert the wms-purchase submenu before the closing of wms-mgmt
pc_old = '            </el-menu-item>\n          </el-sub-menu>\n        </el-sub-menu>\n      </el-menu>\n      <el-menu v-else :key="\'app-\' + menuActive"'
pc_new = '''            </el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="wms-purchase">
            <template #title>
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">采购</span>
            </template>
            <el-menu-item index="purchase-receipt-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">采购入库</span>
            </el-menu-item>
            <el-menu-item index="purchase-return-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">采购退料</span>
            </el-menu-item>
          </el-sub-menu>
        </el-sub-menu>
      </el-menu>
      <el-menu v-else :key="'app-' + menuActive"'''

if pc_old in content:
    content = content.replace(pc_old, pc_new, 1)
    print('✓ PC sidebar: inserted wms-purchase')
else:
    print('✗ PC sidebar: marker not found')

# ==================== 2. APP Sidebar: insert wms-purchase inside wms-mgmt ====================
# The APP sidebar has its own wms-mgmt block
app_old = '            </el-menu-item>\n          </el-sub-menu>\n        </el-sub-menu>\n      </el-menu>\n      </div>'
app_new = '''            </el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="wms-purchase">
            <template #title>
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">采购</span>
            </template>
            <el-menu-item index="purchase-receipt-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">采购入库</span>
            </el-menu-item>
            <el-menu-item index="purchase-return-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">采购退料</span>
            </el-menu-item>
          </el-sub-menu>
        </el-sub-menu>
      </el-menu>
      </div>'''

# After PC insertion, the APP sidebar is now the only occurrence of this pattern
app_idx = content.find(app_old)
if app_idx != -1:
    content = content[:app_idx] + app_new + content[app_idx + len(app_old):]
    print('✓ APP sidebar: inserted wms-purchase')
else:
    print('✗ APP sidebar: marker not found')

# Fix APP sidebar default-openeds to include wms-purchase
app_default_open_old = ":default-openeds=\"['wms-mgmt', 'wms-empty-pack']\" background-color=\"#FFFFFF\" text-color=\"#262626\" active-text-color=\"#1A4099\" @select=\"onMenuSelect\">"
app_default_open_new = ":default-openeds=\"['wms-mgmt', 'wms-empty-pack', 'wms-purchase']\" background-color=\"#FFFFFF\" text-color=\"#262626\" active-text-color=\"#1A4099\" @select=\"onMenuSelect\">"
content = content.replace(app_default_open_old, app_default_open_new, 1)
print('✓ APP sidebar: updated default-openeds')

# ==================== 3. Add WMS_PURCHASE_MENU_KEYS constant (after WMS_EMPTY_PACK_MENU_KEYS) ====================
js_marker = "const WMS_EMPTY_PACK_MENU_KEYS = ['emptypackout'];\n"
js_insert = "const WMS_PURCHASE_MENU_KEYS = ['purchasereceipt', 'purchasereturn'];\n"
content = content.replace(js_marker, js_marker + js_insert, 1)
print('✓ JS: added WMS_PURCHASE_MENU_KEYS')

# ==================== 4. Add to VALID_MENUS ====================
valid_old = "'dataentrybysample'];"
valid_new = "'dataentrybysample', 'purchasereceipt', 'purchasereturn'];"
content = content.replace(valid_old, valid_new, 1)
print('✓ JS: added to VALID_MENUS')

# ==================== 5. Add to menuActive computed ====================
ma_old = "      emptypackout: 'empty-pack-out-list',\n"
ma_new = "      emptypackout: 'empty-pack-out-list',\n      purchasereceipt: 'purchase-receipt-list',\n      purchasereturn: 'purchase-return-list',\n"
content = content.replace(ma_old, ma_new, 1)
print('✓ JS: added to menuActive')

# ==================== 6. Add to menuOpeneds computed ====================
mo_old = "if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-empty-pack');"
mo_new = "if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-empty-pack');\n      if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-purchase');"
content = content.replace(mo_old, mo_new, 1)
print('✓ JS: added to menuOpeneds')

# ==================== 7. Add to breadcrumbRoot ====================
br_old = "if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';"
br_new = "if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';\n      if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';"
content = content.replace(br_old, br_new, 1)
print('✓ JS: added to breadcrumbRoot')

# ==================== 8. Add to breadcrumbMiddle ====================
bm_old = "if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '空包材';"
bm_new = "if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '空包材';\n      if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) return '采购';"
content = content.replace(bm_old, bm_new, 1)
print('✓ JS: added to breadcrumbMiddle')

# ==================== 9. Add to breadcrumbTitle ====================
bt_old = "      emptypackout: '空包材出厂',\n"
bt_new = "      emptypackout: '空包材出厂',\n      purchasereceipt: '采购入库',\n      purchasereturn: '采购退料',\n"
content = content.replace(bt_old, bt_new, 1)
print('✓ JS: added to breadcrumbTitle')

# ==================== 10. Add to onMenuSelect ====================
oms_old = "      else if (index === 'empty-pack-out-list') {"
oms_new = """      else if (index === 'purchase-receipt-list') currentMenu.value = 'purchasereceipt';
      else if (index === 'purchase-return-list') currentMenu.value = 'purchasereturn';
      else if (index === 'empty-pack-out-list') {"""
content = content.replace(oms_old, oms_new, 1)
print('✓ JS: added to onMenuSelect')

# ==================== 11. Insert page-panel templates (after emptypackout, before 质量管理) ====================
panel_marker = '        </div>\n\n        <!-- 质量管理 · 报检单 -->'
panel_insert = '''        </div>

        <!-- 仓储管理 · 采购入库 -->
        <div class="page-panel" v-else-if="currentMenu === 'purchasereceipt'">
          <div class="page-tabs">
            <el-tabs v-model="prActiveTab">
              <el-tab-pane name="list" label="采购收料通知单" />
            </el-tabs>
          </div>
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onPrQuery">
                  <el-form-item label="单号"><el-input v-model="prQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="单据状态">
                    <el-select v-model="prQuery.docStatus" clearable placeholder="全部" style="width:180px">
                      <el-option label="全部" value="" />
                      <el-option v-for="s in PR_ORDER_STATUSES" :key="s" :label="s" :value="s" />
                    </el-select>
                  </el-form-item>
                  <el-form-item label="单据类型">
                    <el-select v-model="prQuery.docType" clearable placeholder="全部" style="width:180px">
                      <el-option label="全部" value="" />
                      <el-option v-for="t in PR_DOC_TYPES" :key="t" :label="t" :value="t" />
                    </el-select>
                  </el-form-item>
                  <template v-if="prQueryExpanded">
                    <el-form-item label="计划执行日期"><el-date-picker v-model="prQuery.planExecDate" type="date" value-format="YYYY-MM-DD" clearable placeholder="选择日期" /></el-form-item>
                    <el-form-item label="物料信息"><el-input v-model="prQuery.materialInfo" clearable placeholder="请输入" /></el-form-item>
                  </template>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onPrQuery">查询</el-button>
                <el-button @click="onPrResetQuery">重置</el-button>
                <el-button link type="primary" @click="prQueryExpanded = !prQueryExpanded">{{ prQueryExpanded ? '收起' : '更多' }}</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info">
                <span class="list-toolbar__title">采购收料通知单</span>
              </div>
              <div class="list-toolbar__actions">
                <el-button type="primary" @click="onPrAdd">新增</el-button>
                <el-button type="danger" @click="onPrBatchDelete">批量删除</el-button>
                <el-button @click="onPrExport">导出数据</el-button>
                <div class="list-toolbar__icons">
                  <el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onPrQuery">⟳</button></el-tooltip>
                  <el-tooltip content="列设置"><button type="button" class="icon-btn" @click="ElMessage.info('列设置（基线能力）')">☰</button></el-tooltip>
                  <el-tooltip content="表格设置"><button type="button" class="icon-btn" @click="ElMessage.info('表格设置（基线能力）')">⚙</button></el-tooltip>
                </div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="prPagedData" :columns="prColumns" :selected-ids="prSelectedIds" @update:selected-ids="prSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #pr_doc_status="{ row }"><span class="tag" :class="prDocStatusTag(row.docStatus)">{{ row.docStatus }}</span></template>
                <template #pr_actions="{ row }">
                  <div class="row-op">
                    <el-button link type="primary" @click="onPrDetail(row)">详情</el-button>
                    <el-button v-if="prCanEdit(row)" link type="primary" @click="onPrEdit(row)">编辑</el-button>
                  </div>
                </template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="prPage" v-model:page-size="prPageSize" :total="prFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="onPrPageSizeChange">
                  <template #total="{ total }">共 {{ total }} 条记录</template>
                </el-pagination>
              </div>
            </div>
            <div class="demo-bottom-notes">
              <h4>状态说明</h4>
              <table class="demo-remarks-table demo-remarks-table--data">
                <thead><tr><th style="width:56px">序号</th><th style="width:120px">名称</th><th>需求描述</th></tr></thead>
                <tbody><tr v-for="r in PR_STATUS_REMARKS" :key="r.no"><td>{{ r.no }}</td><td>{{ r.name }}</td><td>{{ r.desc }}</td></tr></tbody>
              </table>
              <h4>业务规则</h4>
              <table class="demo-remarks-table demo-remarks-table--func">
                <thead><tr><th style="width:56px">序号</th><th style="width:120px">名称</th><th>需求描述</th></tr></thead>
                <tbody><tr v-for="r in PR_FUNC_REMARKS" :key="r.no"><td>{{ r.no }}</td><td>{{ r.name }}</td><td>{{ r.desc }}</td></tr></tbody>
              </table>
            </div>
          </section>
        </div>

        <!-- 采购入库 · 新增/编辑弹窗 -->
        <el-dialog v-model="prFormVisible" class="demo-dialog--biz demo-dialog--po-detail" :title="prFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1280px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetPrForm">
          <el-form ref="prFormRef" :model="prForm" :rules="prFormRules" label-width="120px">
            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="单号"><span>{{ prForm.orderNo || '自动生成' }}</span></el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="单据类型" prop="docType">
                  <el-select v-model="prForm.docType" placeholder="请选择" style="width:100%">
                    <el-option v-for="t in PR_DOC_TYPES" :key="t" :label="t" :value="t" />
                  </el-select>
                </el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="计划执行日期"><el-date-picker v-model="prForm.planExecDate" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" style="width:100%" /></el-form-item>
              </el-col>
            </el-row>
            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="关联采购订单" prop="purchaseOrderNo">
                  <el-input v-model="prForm.purchaseOrderNo" placeholder="点击选择采购订单" readonly @click="prPoPickVisible = true"><template #suffix><el-icon><Search /></el-icon></template></el-input>
                </el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="供应商名称"><el-input v-model="prForm.supplierName" disabled placeholder="自动带入" /></el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="备注"><el-input v-model="prForm.remark" placeholder="请输入" /></el-form-item>
              </el-col>
            </el-row>
          </el-form>
          <div class="page-tabs" style="margin-top: 12px;">
            <el-tabs v-model="prFormTab">
              <el-tab-pane name="detail" label="物料明细" />
            </el-tabs>
          </div>
          <div class="list-toolbar" style="border-top: none; padding-top: 0;">
            <div class="list-toolbar__actions">
              <el-button type="primary" @click="onPrAddLine">添加物料</el-button>
              <el-button type="danger" @click="onPrBatchDeleteLines">批量删除</el-button>
            </div>
          </div>
          <div class="list-body" style="padding: 0 0 8px;">
            <demo-vxe-grid :data="prForm.detailLines" :columns="prLineColumns" :selected-ids="prLineSelectedIds" @update:selected-ids="prLineSelectedIds = $event" max-height="360px">
              <template #pr_ma_cell="{ row, column }">
                <span v-if="row.readonly">{{ row[column.field] || '—' }}</span>
                <el-input v-else v-model="row[column.field]" placeholder="请选择" readonly @click="prMatPickerLineIdx = prForm.detailLines.indexOf(row); prMatPickVisible = true" />
              </template>
              <template #pr_line_plan_qty="{ row }">
                <el-input-number v-if="!row.readonly" v-model="row.planQty" :min="0" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number>
                <span v-else>{{ row.planQty || '—' }}</span>
              </template>
              <template #pr_line_plan_pieces="{ row }">
                <el-input-number v-if="!row.readonly" v-model="row.planPieces" :min="0" :step="1" size="small" controls-position="right" style="width:100%"></el-input-number>
                <span v-else>{{ row.planPieces || '—' }}</span>
              </template>
              <template #pr_line_batch="{ row }">
                <el-input v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.batchNo" size="small" placeholder="请输入批号" />
                <span v-else>{{ row.batchNo || (row.manageMethod === '计数' ? '（无需填写）' : '—') }}</span>
              </template>
              <template #pr_line_prod_date="{ row }">
                <el-date-picker v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.prodDate" type="date" value-format="YYYY-MM-DD" size="small" style="width:100%" />
                <span v-else>{{ row.prodDate || (row.manageMethod === '计数' ? '（无需填写）' : '—') }}</span>
              </template>
              <template #pr_line_validity="{ row }">
                <el-select v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.validity" size="small" clearable placeholder="选择有效期" style="width:100%">
                  <el-option v-for="o in PR_VALIDITY_OPTIONS" :key="o" :label="o" :value="o" />
                </el-select>
                <span v-else>{{ row.validity || (row.manageMethod === '计数' ? '（无需填写）' : '—') }}</span>
              </template>
              <template #pr_line_mfr="{ row }">
                <el-select v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.manufacturer" size="small" clearable placeholder="选择生产厂家" style="width:100%">
                  <el-option v-for="o in PR_MFR_OPTIONS" :key="o" :label="o" :value="o" />
                </el-select>
                <span v-else>{{ row.manufacturer || (row.manageMethod === '计数' ? '（无需填写）' : '—') }}</span>
              </template>
              <template #pr_line_remark="{ row }">
                <el-input v-if="!row.readonly" v-model="row.remark" size="small" placeholder="请输入" />
                <span v-else>{{ row.remark || '—' }}</span>
              </template>
            </demo-vxe-grid>
          </div>
          <template #footer>
            <el-button @click="prFormVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrFormSave">确认</el-button>
          </template>
        </el-dialog>

        <!-- 采购入库 · 详情弹窗 -->
        <el-dialog v-model="prDetailVisible" class="demo-dialog--biz demo-dialog--po-detail" title="详情" width="min(96vw,1200px)" top="4vh" align-center destroy-on-close append-to-body @closed="prDetailRow = null">
          <template v-if="prDetailRow">
            <el-descriptions :column="3" border>
              <el-descriptions-item label="单号">{{ prDetailRow.orderNo }}</el-descriptions-item>
              <el-descriptions-item label="单据状态"><span class="tag" :class="prDocStatusTag(prDetailRow.docStatus)">{{ prDetailRow.docStatus }}</span></el-descriptions-item>
              <el-descriptions-item label="单据类型">{{ prDetailRow.docType }}</el-descriptions-item>
              <el-descriptions-item label="计划执行日期">{{ prDetailRow.planExecDate || '—' }}</el-descriptions-item>
              <el-descriptions-item label="关联采购订单">{{ prDetailRow.purchaseOrderNo || '—' }}</el-descriptions-item>
              <el-descriptions-item label="供应商名称">{{ prDetailRow.supplierName || '—' }}</el-descriptions-item>
              <el-descriptions-item label="备注" :span="3">{{ prDetailRow.remark || '—' }}</el-descriptions-item>
            </el-descriptions>
            <div class="list-body" style="padding: 0; margin-top: 16px;">
              <demo-vxe-grid :data="prDetailRow.detailLines || []" :columns="prDetailLineColumns" max-height="360px" />
            </div>
          </template>
          <template #footer><el-button @click="prDetailVisible = false">关闭</el-button></template>
        </el-dialog>

        <!-- 采购入库 · 采购订单选择器 -->
        <el-dialog v-model="prPoPickVisible" class="demo-dialog--biz" title="选择采购订单" width="1000px" top="8vh" align-center destroy-on-close append-to-body>
          <div class="list-body" style="padding: 0;">
            <demo-vxe-grid :data="prPoPickRows" :columns="PR_PO_PICK_COLUMNS" height="360px" highlight-current-row @current-change="prPoPickSelected = $event">
              <template #po_status_tag="{ row }"><span class="tag" :class="poStatusTagClass(row.docStatus)">{{ row.docStatus }}</span></template>
            </demo-vxe-grid>
          </div>
          <template #footer>
            <el-button @click="prPoPickVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrPoPickConfirm">确认选择</el-button>
          </template>
        </el-dialog>

        <!-- 采购入库 · 添加物料选择器 -->
        <el-dialog v-model="prMatPickVisible" class="demo-dialog--biz" title="选择物料" width="1000px" top="8vh" align-center destroy-on-close append-to-body>
          <div class="list-body" style="padding: 0;">
            <demo-vxe-grid :data="prMatPickRows" :columns="PR_MAT_PICK_COLUMNS" height="360px" :selected-ids="prMatPickSelectedIds" @update:selected-ids="prMatPickSelectedIds = $event" />
          </div>
          <template #footer>
            <el-button @click="prMatPickVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrMatPickConfirm">确认选择</el-button>
          </template>
        </el-dialog>

        <!-- 仓储管理 · 采购退料 -->
        <div class="page-panel" v-else-if="currentMenu === 'purchasereturn'">
          <div class="page-tabs">
            <el-tabs v-model="prtActiveTab">
              <el-tab-pane name="list" label="采购退料通知单" />
            </el-tabs>
          </div>
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onPrtQuery">
                  <el-form-item label="单号"><el-input v-model="prtQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="单据状态">
                    <el-select v-model="prtQuery.docStatus" clearable placeholder="全部" style="width:180px">
                      <el-option label="全部" value="" />
                      <el-option v-for="s in PRT_ORDER_STATUSES" :key="s" :label="s" :value="s" />
                    </el-select>
                  </el-form-item>
                  <el-form-item label="单据类型">
                    <el-select v-model="prtQuery.docType" clearable placeholder="全部" style="width:180px">
                      <el-option label="全部" value="" />
                      <el-option v-for="t in PRT_DOC_TYPES" :key="t" :label="t" :value="t" />
                    </el-select>
                  </el-form-item>
                  <template v-if="prtQueryExpanded">
                    <el-form-item label="计划执行日期"><el-date-picker v-model="prtQuery.planExecDate" type="date" value-format="YYYY-MM-DD" clearable placeholder="选择日期" /></el-form-item>
                    <el-form-item label="ERP单据号"><el-input v-model="prtQuery.erpDocNo" clearable placeholder="请输入" /></el-form-item>
                  </template>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onPrtQuery">查询</el-button>
                <el-button @click="onPrtResetQuery">重置</el-button>
                <el-button link type="primary" @click="prtQueryExpanded = !prtQueryExpanded">{{ prtQueryExpanded ? '收起' : '更多' }}</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info">
                <span class="list-toolbar__title">采购退料通知单</span>
              </div>
              <div class="list-toolbar__actions">
                <el-button type="primary" @click="onPrtAdd">新增</el-button>
                <el-button type="danger" @click="onPrtBatchDelete">批量删除</el-button>
                <el-button @click="onPrtExport">导出数据</el-button>
                <div class="list-toolbar__icons">
                  <el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onPrtQuery">⟳</button></el-tooltip>
                  <el-tooltip content="列设置"><button type="button" class="icon-btn" @click="ElMessage.info('列设置（基线能力）')">☰</button></el-tooltip>
                  <el-tooltip content="表格设置"><button type="button" class="icon-btn" @click="ElMessage.info('表格设置（基线能力）')">⚙</button></el-tooltip>
                </div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="prtPagedData" :columns="prtColumns" :selected-ids="prtSelectedIds" @update:selected-ids="prtSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #prt_doc_status="{ row }"><span class="tag" :class="prtDocStatusTag(row.docStatus)">{{ row.docStatus }}</span></template>
                <template #prt_actions="{ row }">
                  <div class="row-op">
                    <el-button link type="primary" @click="onPrtDetail(row)">详情</el-button>
                    <el-button v-if="prtCanEdit(row)" link type="primary" @click="onPrtEdit(row)">编辑</el-button>
                  </div>
                </template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="prtPage" v-model:page-size="prtPageSize" :total="prtFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="onPrtPageSizeChange">
                  <template #total="{ total }">共 {{ total }} 条记录</template>
                </el-pagination>
              </div>
            </div>
            <div class="demo-bottom-notes">
              <h4>状态说明</h4>
              <table class="demo-remarks-table demo-remarks-table--data">
                <thead><tr><th style="width:56px">序号</th><th style="width:120px">名称</th><th>需求描述</th></tr></thead>
                <tbody><tr v-for="r in PRT_STATUS_REMARKS" :key="r.no"><td>{{ r.no }}</td><td>{{ r.name }}</td><td>{{ r.desc }}</td></tr></tbody>
              </table>
              <h4>业务规则</h4>
              <table class="demo-remarks-table demo-remarks-table--func">
                <thead><tr><th style="width:56px">序号</th><th style="width:120px">名称</th><th>需求描述</th></tr></thead>
                <tbody><tr v-for="r in PRT_FUNC_REMARKS" :key="r.no"><td>{{ r.no }}</td><td>{{ r.name }}</td><td>{{ r.desc }}</td></tr></tbody>
              </table>
            </div>
          </section>
        </div>

        <!-- 采购退料 · 新增/编辑弹窗 -->
        <el-dialog v-model="prtFormVisible" class="demo-dialog--biz demo-dialog--po-detail" :title="prtFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1280px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetPrtForm">
          <el-form ref="prtFormRef" :model="prtForm" :rules="prtFormRules" label-width="120px">
            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="单号"><span>{{ prtForm.orderNo || '自动生成' }}</span></el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="单据类型" prop="docType">
                  <el-select v-model="prtForm.docType" placeholder="请选择" style="width:100%">
                    <el-option v-for="t in PRT_DOC_TYPES" :key="t" :label="t" :value="t" />
                  </el-select>
                </el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="计划执行日期"><el-date-picker v-model="prtForm.planExecDate" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" style="width:100%" /></el-form-item>
              </el-col>
            </el-row>
            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="备注"><el-input v-model="prtForm.remark" placeholder="请输入" /></el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="ERP单据号"><el-input v-model="prtForm.erpDocNo" placeholder="对接ERP后反写" /></el-form-item>
              </el-col>
              <el-col :span="8">
                <el-form-item label="关联采购订单" prop="purchaseOrderNo">
                  <el-input v-model="prtForm.purchaseOrderNo" placeholder="点击选择采购订单" readonly @click="prtPoPickVisible = true"><template #suffix><el-icon><Search /></el-icon></template></el-input>
                </el-form-item>
              </el-col>
            </el-row>
            <el-row :gutter="20">
              <el-col :span="8">
                <el-form-item label="供应商名称" prop="supplierName">
                  <el-input v-model="prtForm.supplierName" placeholder="点击选择供应商" readonly @click="prtSupplierPickVisible = true"><template #suffix><el-icon><Search /></el-icon></template></el-input>
                </el-form-item>
              </el-col>
            </el-row>
          </el-form>
          <div class="page-tabs" style="margin-top: 12px;">
            <el-tabs v-model="prtFormTab">
              <el-tab-pane name="detail" label="物料明细" />
            </el-tabs>
          </div>
          <div class="list-toolbar" style="border-top: none; padding-top: 0;">
            <div class="list-toolbar__actions">
              <el-button type="primary" @click="onPrtAddLine">添加物料</el-button>
              <el-button type="danger" @click="onPrtBatchDeleteLines">批量删除</el-button>
            </div>
          </div>
          <div class="list-body" style="padding: 0 0 8px;">
            <demo-vxe-grid :data="prtForm.detailLines" :columns="prtLineColumns" :selected-ids="prtLineSelectedIds" @update:selected-ids="prtLineSelectedIds = $event" max-height="360px">
              <template #prt_ma_cell="{ row, column }">
                <span v-if="row.readonly">{{ row[column.field] || '—' }}</span>
                <el-input v-else v-model="row[column.field]" placeholder="请选择" readonly @click="prtMatPickerLineIdx = prtForm.detailLines.indexOf(row); prtMatPickVisible = true" />
              </template>
              <template #prt_line_plan_qty="{ row }">
                <el-input-number v-if="!row.readonly" v-model="row.planQty" :min="0" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number>
                <span v-else>{{ row.planQty || '—' }}</span>
              </template>
              <template #prt_line_plan_pieces="{ row }">
                <el-input-number v-if="!row.readonly" v-model="row.planPieces" :min="0" :step="1" size="small" controls-position="right" style="width:100%"></el-input-number>
                <span v-else>{{ row.planPieces || '—' }}</span>
              </template>
              <template #prt_line_remark="{ row }">
                <el-input v-if="!row.readonly" v-model="row.remark" size="small" placeholder="请输入" />
                <span v-else>{{ row.remark || '—' }}</span>
              </template>
            </demo-vxe-grid>
          </div>
          <template #footer>
            <el-button @click="prtFormVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrtFormSave">确认</el-button>
          </template>
        </el-dialog>

        <!-- 采购退料 · 详情弹窗 -->
        <el-dialog v-model="prtDetailVisible" class="demo-dialog--biz demo-dialog--po-detail" title="详情" width="min(96vw,1200px)" top="4vh" align-center destroy-on-close append-to-body @closed="prtDetailRow = null">
          <template v-if="prtDetailRow">
            <el-descriptions :column="3" border>
              <el-descriptions-item label="单号">{{ prtDetailRow.orderNo }}</el-descriptions-item>
              <el-descriptions-item label="单据状态"><span class="tag" :class="prtDocStatusTag(prtDetailRow.docStatus)">{{ prtDetailRow.docStatus }}</span></el-descriptions-item>
              <el-descriptions-item label="单据类型">{{ prtDetailRow.docType }}</el-descriptions-item>
              <el-descriptions-item label="计划执行日期">{{ prtDetailRow.planExecDate || '—' }}</el-descriptions-item>
              <el-descriptions-item label="备注">{{ prtDetailRow.remark || '—' }}</el-descriptions-item>
              <el-descriptions-item label="ERP单据号">{{ prtDetailRow.erpDocNo || '—' }}</el-descriptions-item>
              <el-descriptions-item label="关联采购订单">{{ prtDetailRow.purchaseOrderNo || '—' }}</el-descriptions-item>
              <el-descriptions-item label="供应商名称">{{ prtDetailRow.supplierName || '—' }}</el-descriptions-item>
              <el-descriptions-item label="备注" :span="3">{{ prtDetailRow.remark || '—' }}</el-descriptions-item>
            </el-descriptions>
            <div class="list-body" style="padding: 0; margin-top: 16px;">
              <demo-vxe-grid :data="prtDetailRow.detailLines || []" :columns="prtDetailLineColumns" max-height="360px" />
            </div>
          </template>
          <template #footer><el-button @click="prtDetailVisible = false">关闭</el-button></template>
        </el-dialog>

        <!-- 采购退料 · 采购订单选择器 -->
        <el-dialog v-model="prtPoPickVisible" class="demo-dialog--biz" title="选择采购订单" width="1000px" top="8vh" align-center destroy-on-close append-to-body>
          <div class="list-body" style="padding: 0;">
            <demo-vxe-grid :data="prtPoPickRows" :columns="PRT_PO_PICK_COLUMNS" height="360px" highlight-current-row @current-change="prtPoPickSelected = $event">
              <template #prt_po_status_tag="{ row }"><span class="tag" :class="poStatusTagClass(row.docStatus)">{{ row.docStatus }}</span></template>
            </demo-vxe-grid>
          </div>
          <template #footer>
            <el-button @click="prtPoPickVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrtPoPickConfirm">确认选择</el-button>
          </template>
        </el-dialog>

        <!-- 采购退料 · 添加物料选择器 -->
        <el-dialog v-model="prtMatPickVisible" class="demo-dialog--biz" title="选择物料" width="1000px" top="8vh" align-center destroy-on-close append-to-body>
          <div class="list-body" style="padding: 0;">
            <demo-vxe-grid :data="prtMatPickRows" :columns="PRT_MAT_PICK_COLUMNS" height="360px" :selected-ids="prtMatPickSelectedIds" @update:selected-ids="prtMatPickSelectedIds = $event" />
          </div>
          <template #footer>
            <el-button @click="prtMatPickVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrtMatPickConfirm">确认选择</el-button>
          </template>
        </el-dialog>

        <!-- 采购退料 · 供应商选择器 -->
        <el-dialog v-model="prtSupplierPickVisible" class="demo-dialog--biz" title="选择供应商" width="600px" top="8vh" align-center destroy-on-close append-to-body>
          <div class="list-body" style="padding: 0;">
            <demo-vxe-grid :data="prtSupplierPickRows" :columns="PRT_SUPPLIER_PICK_COLUMNS" height="360px" highlight-current-row @current-change="prtSupplierPickSelected = $event" />
          </div>
          <template #footer>
            <el-button @click="prtSupplierPickVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrtSupplierPickConfirm">确认选择</el-button>
          </template>
        </el-dialog>

        <!-- 质量管理 · 报检单 -->'''

content = content.replace(panel_marker, panel_insert, 1)
print('✓ Template: inserted page panels')

# ==================== 12. Insert JS constants/data/methods ====================
# Insert before the epo JS block (line ~20061)
js_insert_marker = "    const epoOrderTableData = usePersistedRef"
js_code_block = '''    // ========== 采购入库 (purchasereceipt) ==========
    const PR_ORDER_STATUSES = ['待执行', '执行中', '已完成', '已关闭'];
    const PR_DOC_TYPES = ['采购入库通知', '销售出库通知', '生产领料申请', '销售退货通知', '调拨申请'];
    const PR_VALIDITY_OPTIONS = ['6个月', '12个月', '18个月', '24个月', '36个月'];
    const PR_MFR_OPTIONS = ['深圳华强电子有限公司', '广州联合包装材料', '上海精密机械制造', '东莞恒达物料供应'];
    const PR_MANAGE_METHODS = ['条码', '计数'];
    const PR_STATUS_REMARKS = [
      { no: 1, name: '待执行', desc: '单据新增成功的初始化状态；行物料的初始状态' },
      { no: 2, name: '执行中', desc: '扫码成功添加后 / 返回（默认保存）后' },
      { no: 3, name: '已完成', desc: '业务单据提交后 / 已完成数量 ≥ 计划数量' },
      { no: 4, name: '已关闭', desc: 'PC 端点击关闭后，执行中的所有流水/出入库单更改为已关闭' },
    ];
    const PR_FUNC_REMARKS = [
      { no: 1, name: '报检单', desc: '单据新增成功后自动生成采购收料报检单（若物料管理方式为条码且抽样方案不为免检）' },
      { no: 2, name: '推送ERP', desc: '入库单据新增、通知单单据关闭均需推送' },
      { no: 3, name: '选择采购订单', desc: '选择采购订单后自动带入所有行物料，可修改' },
    ];
    const PR_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 50, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'pr_doc_status' } },
      { field: 'orderNo', title: '单号', width: 180 },
      { field: 'docType', title: '单据类型', width: 140 },
      { field: 'planExecDate', title: '计划执行日期', width: 130, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 220 },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'dash' } },
      { field: 'actions', title: '操作', width: 140, fixed: 'right', slots: { default: 'pr_actions' } },
    ];
    const PR_LINE_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 50 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 200, slots: { default: 'pr_ma_cell' } },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
      { field: 'planPieces', title: '计划件数', width: 110, slots: { default: 'pr_line_plan_pieces' } },
      { field: 'planQty', title: '计划数量', width: 110, slots: { default: 'pr_line_plan_qty' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'pr_line_remark' } },
      { field: 'batchNo', title: '批号', width: 140, slots: { default: 'pr_line_batch' } },
      { field: 'prodDate', title: '生产日期', width: 130, slots: { default: 'pr_line_prod_date' } },
      { field: 'validity', title: '有效期', width: 100, slots: { default: 'pr_line_validity' } },
      { field: 'manufacturer', title: '生产厂家', width: 160, slots: { default: 'pr_line_mfr' } },
    ];
    const PR_DETAIL_LINE_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
      { field: 'planPieces', title: '计划件数', width: 100 },
      { field: 'planQty', title: '计划数量', width: 100 },
      { field: 'remark', title: '备注', width: 160 },
    ];
    const PR_PO_PICK_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'orderNo', title: '订单号', width: 180 },
      { field: 'docStatus', title: '状态', width: 100, slots: { default: 'po_status_tag' } },
      { field: 'supplierName', title: '供应商', width: 200 },
      { field: 'planExecDate', title: '计划执行日期', width: 130 },
    ];
    const PR_MAT_PICK_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 50 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 220 },
      { field: 'unit', title: '库存单位', width: 120 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
    ];

    function buildPrEmptyDetailLine(seed) {
      return {
        id: `prl-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        materialInfo: seed.materialInfo || '',
        unit: seed.unit || 'kg',
        manageMethod: seed.manageMethod || '条码',
        planPieces: seed.planPieces || null,
        planQty: seed.planQty || 0,
        remark: seed.remark || '',
        batchNo: '',
        prodDate: new Date().toISOString().slice(0, 10),
        validity: '',
        manufacturer: '',
        readonly: false,
      };
    }

    const SEED_PR_ORDERS = [
      {
        id: 'pr-001',
        orderNo: 'RKTZ20240105001',
        docStatus: '已完成',
        docType: '采购入库通知',
        planExecDate: '2024-01-10',
        purchaseOrderNo: 'PO20240105001',
        supplierName: '深圳华强电子有限公司',
        materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料',
        remark: '首批到货通知',
        createdAt: '2024-01-05 10:00:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料', unit: 'kg', manageMethod: '条码', planPieces: 10, planQty: 500, remark: '首批到货通知' }),
          buildPrEmptyDetailLine({ materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', unit: '卷', manageMethod: '计数', planPieces: null, planQty: 200, remark: '' }),
        ],
      },
      {
        id: 'pr-002',
        orderNo: 'CKTZ20240106002',
        docStatus: '执行中',
        docType: '采购入库通知',
        planExecDate: '2024-01-12',
        purchaseOrderNo: 'PO20240106002',
        supplierName: '广州联合包装材料',
        materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料',
        remark: '紧急领料',
        createdAt: '2024-01-06 14:30:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', unit: '卷', manageMethod: '计数', planPieces: null, planQty: 300, remark: '紧急领料' }),
        ],
      },
      {
        id: 'pr-003',
        orderNo: 'LYTZ20240107003',
        docStatus: '待执行',
        docType: '生产领料申请',
        planExecDate: '2024-01-15',
        purchaseOrderNo: 'PO20240107003',
        supplierName: '上海精密机械制造',
        materialInfo: 'MAT-003/润滑油/工业级/耗材',
        remark: '',
        createdAt: '2024-01-07 09:00:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-003/润滑油/工业级/耗材', unit: 'L', manageMethod: '条码', planPieces: 5, planQty: 100, remark: '' }),
          buildPrEmptyDetailLine({ materialInfo: 'MAT-004/酒精/99.5%/化学品', unit: 'L', manageMethod: '条码', planPieces: 3, planQty: 50, remark: '' }),
        ],
      },
    ];

    const prTableData = usePersistedRef('purchaseReceiptOrders', SEED_PR_ORDERS);
    const prActiveTab = ref('list');
    const prDetailVisible = ref(false);
    const prDetailRow = ref(null);
    const prQueryExpanded = ref(false);
    const prQuery = reactive({ orderNo: '', docStatus: '', docType: '', planExecDate: '', materialInfo: '' });
    const prSelectedIds = ref([]);
    const prPage = ref(1);
    const prPageSize = ref(10);

    const prFiltered = computed(() => prTableData.value.filter((r) => {
      if (prQuery.orderNo && !(r.orderNo || '').includes(prQuery.orderNo.trim())) return false;
      if (prQuery.docStatus && r.docStatus !== prQuery.docStatus) return false;
      if (prQuery.docType && r.docType !== prQuery.docType) return false;
      if (prQuery.planExecDate && r.planExecDate !== prQuery.planExecDate) return false;
      if (prQuery.materialInfo && !(r.materialInfo || '').includes(prQuery.materialInfo.trim())) return false;
      return true;
    }).sort((a, b) => (b.createdAt || '').localeCompare(a.createdAt || '')));
    const prPagedData = computed(() => {
      const start = (prPage.value - 1) * prPageSize.value;
      return prFiltered.value.slice(start, start + prPageSize.value);
    });
    watch(() => prFiltered.value.length, () => {
      const max = Math.max(1, Math.ceil(prFiltered.value.length / prPageSize.value) || 1);
      if (prPage.value > max) prPage.value = max;
    });

    function prDocStatusTag(s) {
      if (s === '待执行') return 'tag-gr';
      if (s === '执行中') return 'tag-b';
      if (s === '已完成') return 'tag-g';
      if (s === '已关闭') return 'tag-w';
      return 'tag-gr';
    }
    function prCanEdit(row) { return row && row.docStatus === '待执行'; }

    function onPrQuery() { prPage.value = 1; }
    function onPrPageSizeChange() { prPage.value = 1; }
    function onPrResetQuery() {
      Object.assign(prQuery, { orderNo: '', docStatus: '', docType: '', planExecDate: '', materialInfo: '' });
      prQueryExpanded.value = false;
      prPage.value = 1;
      prSelectedIds.value = [];
    }
    function onPrExport() {
      const rows = prSelectedIds.value.length
        ? prFiltered.value.filter((r) => prSelectedIds.value.includes(r.id))
        : prFiltered.value;
      if (!rows.length) { ElMessage.warning('无数据可导出'); return; }
      ElMessage.success('导出任务已创建，请稍后在下载中心查看');
    }
    function onPrBatchDelete() {
      if (!prSelectedIds.value.length) { ElMessage.warning('请先勾选数据'); return; }
      const invalid = prFiltered.value.filter((r) => prSelectedIds.value.includes(r.id) && r.docStatus !== '待执行');
      if (invalid.length) { ElMessage.warning('仅待执行状态的单据可删除'); return; }
      ElMessageBox.confirm('确认是否删除', '提示', { confirmButtonText: '删除', cancelButtonText: '取消', type: 'warning' }).then(() => {
        prTableData.value = prTableData.value.filter((r) => !prSelectedIds.value.includes(r.id));
        prSelectedIds.value = [];
        ElMessage.success('删除成功');
      }).catch(() => {});
    }
    function onPrDetail(row) { prDetailRow.value = JSON.parse(JSON.stringify(row)); prDetailVisible.value = true; }

    // -- 新增/编辑 --
    const prFormMode = ref('add');
    const prFormVisible = ref(false);
    const prFormRef = ref(null);
    const prForm = reactive({ id: '', orderNo: '', docType: '采购入库通知', planExecDate: '', purchaseOrderNo: '', supplierName: '', remark: '', detailLines: [] });
    const prFormTab = ref('detail');
    const prFormRules = { docType: [{ required: true, message: '请选择单据类型', trigger: 'change' }], purchaseOrderNo: [{ required: true, message: '请选择关联采购订单', trigger: 'change' }] };
    const prLineSelectedIds = ref([]);

    const prPoPickVisible = ref(false);
    const prPoPickSelected = ref(null);
    const prPoPickRows = computed(() => (poFiltered && poFiltered.value ? poFiltered.value.filter((r) => r.docStatus === '待执行' || r.docStatus === '执行中') : []));
    function onPrPoPickConfirm() {
      if (!prPoPickSelected.value) { ElMessage.warning('请选择一条采购订单'); return; }
      const po = prPoPickSelected.value;
      prForm.purchaseOrderNo = po.orderNo || '';
      prForm.supplierName = po.supplierName || '';
      if (po.detailLines && po.detailLines.length) {
        prForm.detailLines = po.detailLines.map((l) => buildPrEmptyDetailLine({
          materialInfo: l.materialInfo || l.materialCode || '',
          unit: l.unit || 'kg',
          manageMethod: l.manageMethod || '条码',
          planPieces: l.planPieces || l.planQty || null,
          planQty: l.planQty || 0,
          remark: l.remark || '',
        }));
      }
      prPoPickVisible.value = false;
    }

    const prMatPickVisible = ref(false);
    const prMatPickerLineIdx = ref(-1);
    const prMatPickSelectedIds = ref([]);
    const prMatPickRows = computed(() => {
      if (!prForm.purchaseOrderNo) return [];
      return SEED_PR_ORDERS.find((o) => o.purchaseOrderNo === prForm.purchaseOrderNo) ? SEED_PR_ORDERS.filter((o) => o.purchaseOrderNo === prForm.purchaseOrderNo).flatMap((o) => (o.detailLines || []).map((l) => ({
        id: l.id || `ml-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        materialInfo: l.materialInfo,
        unit: l.unit,
        manageMethod: l.manageMethod,
      }))) : [];
    });
    function onPrMatPickConfirm() {
      const selected = prMatPickRows.value.filter((r) => prMatPickSelectedIds.value.includes(r.id));
      selected.forEach((s) => {
        prForm.detailLines.push(buildPrEmptyDetailLine({
          materialInfo: s.materialInfo,
          unit: s.unit,
          manageMethod: s.manageMethod,
        }));
      });
      prMatPickVisible.value = false;
      prMatPickSelectedIds.value = [];
    }

    function onPrAddLine() {
      prForm.detailLines.push(buildPrEmptyDetailLine({}));
    }
    function onPrBatchDeleteLines() {
      if (!prLineSelectedIds.value.length) { ElMessage.warning('请先勾选明细行'); return; }
      ElMessageBox.confirm('确认是否删除', '提示', { confirmButtonText: '删除', cancelButtonText: '取消', type: 'warning' }).then(() => {
        prForm.detailLines = prForm.detailLines.filter((l) => !prLineSelectedIds.value.includes(l.id));
        prLineSelectedIds.value = [];
      }).catch(() => {});
    }

    function onPrAdd() {
      prFormMode.value = 'add';
      Object.assign(prForm, { id: '', orderNo: '', docType: '采购入库通知', planExecDate: '', purchaseOrderNo: '', supplierName: '', remark: '', detailLines: [] });
      prFormVisible.value = true;
    }
    function onPrEdit(row) {
      prFormMode.value = 'edit';
      const src = JSON.parse(JSON.stringify(row));
      Object.assign(prForm, { id: src.id, orderNo: src.orderNo, docType: src.docType, planExecDate: src.planExecDate || '', purchaseOrderNo: src.purchaseOrderNo || '', supplierName: src.supplierName || '', remark: src.remark || '', detailLines: (src.detailLines || []).map((l) => ({ ...l, readonly: false })) });
      prFormVisible.value = true;
    }
    function onPrFormSave() {
      prFormRef.value && prFormRef.value.validate((valid) => {
        if (!valid) return;
        if (!prForm.detailLines.length) { ElMessage.warning('请至少添加一行物料明细'); return; }
        if (prForm.detailLines.some((l) => !l.planQty || l.planQty <= 0)) { ElMessage.warning('明细行计划数量必须大于 0'); return; }
        const payload = { ...prForm };
        payload.orderNo = payload.orderNo || `RKTZ${new Date().toISOString().slice(0, 10).replace(/-/g, '')}${String(Math.floor(Math.random() * 900) + 100)}`;
        if (prFormMode.value === 'add') {
          payload.id = `pr-${Date.now()}`;
          payload.docStatus = '待执行';
          payload.materialInfo = payload.detailLines.length ? payload.detailLines[0].materialInfo : '';
          payload.createdAt = new Date().toISOString().slice(0, 19).replace('T', ' ');
          prTableData.value.unshift(payload);
        } else {
          const idx = prTableData.value.findIndex((o) => o.id === prForm.id);
          if (idx >= 0) {
            payload.docStatus = prTableData.value[idx].docStatus;
            payload.createdAt = prTableData.value[idx].createdAt;
            payload.materialInfo = payload.detailLines.length ? payload.detailLines[0].materialInfo : (prTableData.value[idx].materialInfo || '');
            prTableData.value[idx] = payload;
          }
        }
        prFormVisible.value = false;
        resetPrForm();
        ElMessage.success('保存成功');
      });
    }
    function resetPrForm() {
      Object.assign(prForm, { id: '', orderNo: '', docType: '采购入库通知', planExecDate: '', purchaseOrderNo: '', supplierName: '', remark: '', detailLines: [] });
      prLineSelectedIds.value = [];
      prFormRef.value && prFormRef.value.resetFields();
    }

    function poStatusTagClass(s) {
      if (s === '待执行') return 'tag-gr';
      if (s === '执行中') return 'tag-b';
      if (s === '已完成') return 'tag-g';
      return 'tag-w';
    }

    // ========== 采购退料 (purchasereturn) ==========
    const PRT_ORDER_STATUSES = ['待执行', '执行中', '已完成', '已关闭'];
    const PRT_DOC_TYPES = ['采购入库通知', '销售出库通知', '生产领料申请', '销售退货通知', '调拨申请'];
    const PRT_STATUS_REMARKS = [
      { no: 1, name: '待执行', desc: '单据新增成功的初始化状态；待完善单据编辑成功后变更为待执行' },
      { no: 2, name: '执行中', desc: '行物料内存在[执行中]的状态' },
      { no: 3, name: '已完成', desc: '所有行物料状态全部为[已完成/已关闭]' },
      { no: 4, name: '已关闭', desc: '点击[关闭]按钮后，所有执行中的流水/出入库单更改为已关闭' },
    ];
    const PRT_FUNC_REMARKS = [
      { no: 1, name: 'ERP单据号', desc: '根据该字段对接ERP单据，作为唯一对应值，对接ERP后反写' },
      { no: 2, name: '推送ERP', desc: '单据提交后推送ERP' },
      { no: 3, name: '供应商名称', desc: '若采购订单有值，则从采购订单自动带入，不可修改' },
    ];
    const PRT_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 50, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'prt_doc_status' } },
      { field: 'orderNo', title: '单号', width: 180 },
      { field: 'docType', title: '单据类型', width: 140 },
      { field: 'planExecDate', title: '计划执行日期', width: 130, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 220 },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'dash' } },
      { field: 'actions', title: '操作', width: 140, fixed: 'right', slots: { default: 'prt_actions' } },
    ];
    const PRT_LINE_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 50 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 200, slots: { default: 'prt_ma_cell' } },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
      { field: 'planPieces', title: '计划件数', width: 110, slots: { default: 'prt_line_plan_pieces' } },
      { field: 'planQty', title: '计划数量', width: 110, slots: { default: 'prt_line_plan_qty' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'prt_line_remark' } },
    ];
    const PRT_DETAIL_LINE_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
      { field: 'planPieces', title: '计划件数', width: 100 },
      { field: 'planQty', title: '计划数量', width: 100 },
      { field: 'remark', title: '备注', width: 160 },
    ];
    const PRT_PO_PICK_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'orderNo', title: '订单号', width: 180 },
      { field: 'docStatus', title: '状态', width: 100, slots: { default: 'prt_po_status_tag' } },
      { field: 'supplierName', title: '供应商', width: 200 },
      { field: 'planExecDate', title: '计划执行日期', width: 130 },
    ];
    const PRT_MAT_PICK_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 50 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 220 },
      { field: 'unit', title: '库存单位', width: 120 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
    ];
    const PRT_SUPPLIER_PICK_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'name', title: '供应商名称', width: 200 },
    ];
    const PRT_SUPPLIERS = [
      { id: 's-001', name: '深圳华强电子有限公司' },
      { id: 's-002', name: '广州联合包装材料' },
      { id: 's-003', name: '上海精密机械制造' },
      { id: 's-004', name: '东莞恒达物料供应' },
    ];

    function buildPrtEmptyDetailLine(seed) {
      return {
        id: `prtl-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        materialInfo: seed.materialInfo || '',
        unit: seed.unit || 'kg',
        manageMethod: seed.manageMethod || '条码',
        planPieces: seed.planPieces || null,
        planQty: seed.planQty || 0,
        remark: seed.remark || '',
        readonly: false,
      };
    }

    const SEED_PRT_ORDERS = [
      {
        id: 'prt-001',
        orderNo: 'RKTZ20240105001',
        docStatus: '已完成',
        docType: '采购入库通知',
        planExecDate: '2024-01-10',
        erpDocNo: 'ERP20240105001',
        purchaseOrderNo: 'PO20240105001',
        supplierName: '深圳华强电子有限公司',
        materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料',
        remark: '首批到货通知',
        createdAt: '2024-01-05 10:00:00',
        detailLines: [
          buildPrtEmptyDetailLine({ materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料', unit: 'kg', manageMethod: '条码', planPieces: 10, planQty: 500, remark: '首批到货通知' }),
        ],
      },
      {
        id: 'prt-002',
        orderNo: 'CKTZ20240106002',
        docStatus: '执行中',
        docType: '采购入库通知',
        planExecDate: '2024-01-12',
        erpDocNo: '',
        purchaseOrderNo: 'PO20240106002',
        supplierName: '广州联合包装材料',
        materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料',
        remark: '客户退回',
        createdAt: '2024-01-06 14:30:00',
        detailLines: [
          buildPrtEmptyDetailLine({ materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', unit: '卷', manageMethod: '计数', planPieces: null, planQty: 300, remark: '客户退回' }),
        ],
      },
      {
        id: 'prt-003',
        orderNo: 'LYTZ20240107003',
        docStatus: '待执行',
        docType: '生产领料申请',
        planExecDate: '2024-01-15',
        erpDocNo: 'ERP20240107003',
        purchaseOrderNo: 'PO20240107003',
        supplierName: '东莞恒达物料供应',
        materialInfo: 'MAT-003/润滑油/工业级/耗材',
        remark: '',
        createdAt: '2024-01-07 09:00:00',
        detailLines: [
          buildPrtEmptyDetailLine({ materialInfo: 'MAT-003/润滑油/工业级/耗材', unit: 'L', manageMethod: '条码', planPieces: 5, planQty: 100, remark: '' }),
          buildPrtEmptyDetailLine({ materialInfo: 'MAT-005/氮气/99.99%/气体', unit: 'm³', manageMethod: '条码', planPieces: 2, planQty: 200, remark: '' }),
        ],
      },
    ];

    const prtTableData = usePersistedRef('purchaseReturnOrders', SEED_PRT_ORDERS);
    const prtActiveTab = ref('list');
    const prtFormVisible = ref(false);
    const prtDetailVisible = ref(false);
    const prtDetailRow = ref(null);
    const prtQueryExpanded = ref(false);
    const prtQuery = reactive({ orderNo: '', docStatus: '', docType: '', planExecDate: '', erpDocNo: '' });
    const prtSelectedIds = ref([]);
    const prtPage = ref(1);
    const prtPageSize = ref(10);

    const prtFiltered = computed(() => prtTableData.value.filter((r) => {
      if (prtQuery.orderNo && !(r.orderNo || '').includes(prtQuery.orderNo.trim())) return false;
      if (prtQuery.docStatus && r.docStatus !== prtQuery.docStatus) return false;
      if (prtQuery.docType && r.docType !== prtQuery.docType) return false;
      if (prtQuery.planExecDate && r.planExecDate !== prtQuery.planExecDate) return false;
      if (prtQuery.erpDocNo && !(r.erpDocNo || '').includes(prtQuery.erpDocNo.trim())) return false;
      return true;
    }).sort((a, b) => (b.createdAt || '').localeCompare(a.createdAt || '')));
    const prtPagedData = computed(() => {
      const start = (prtPage.value - 1) * prtPageSize.value;
      return prtFiltered.value.slice(start, start + prtPageSize.value);
    });
    watch(() => prtFiltered.value.length, () => {
      const max = Math.max(1, Math.ceil(prtFiltered.value.length / prtPageSize.value) || 1);
      if (prtPage.value > max) prtPage.value = max;
    });

    function prtDocStatusTag(s) {
      if (s === '待执行') return 'tag-gr';
      if (s === '执行中') return 'tag-b';
      if (s === '已完成') return 'tag-g';
      if (s === '已关闭') return 'tag-w';
      return 'tag-gr';
    }
    function prtCanEdit(row) { return row && row.docStatus === '待执行'; }

    function onPrtQuery() { prtPage.value = 1; }
    function onPrtPageSizeChange() { prtPage.value = 1; }
    function onPrtResetQuery() {
      Object.assign(prtQuery, { orderNo: '', docStatus: '', docType: '', planExecDate: '', erpDocNo: '' });
      prtQueryExpanded.value = false;
      prtPage.value = 1;
      prtSelectedIds.value = [];
    }
    function onPrtExport() {
      const rows = prtSelectedIds.value.length
        ? prtFiltered.value.filter((r) => prtSelectedIds.value.includes(r.id))
        : prtFiltered.value;
      if (!rows.length) { ElMessage.warning('无数据可导出'); return; }
      ElMessage.success('导出任务已创建，请稍后在下载中心查看');
    }
    function onPrtBatchDelete() {
      if (!prtSelectedIds.value.length) { ElMessage.warning('请先勾选数据'); return; }
      const invalid = prtFiltered.value.filter((r) => prtSelectedIds.value.includes(r.id) && r.docStatus !== '待执行');
      if (invalid.length) { ElMessage.warning('仅待执行状态的单据可删除'); return; }
      ElMessageBox.confirm('确认是否删除', '提示', { confirmButtonText: '删除', cancelButtonText: '取消', type: 'warning' }).then(() => {
        prtTableData.value = prtTableData.value.filter((r) => !prtSelectedIds.value.includes(r.id));
        prtSelectedIds.value = [];
        ElMessage.success('删除成功');
      }).catch(() => {});
    }
    function onPrtDetail(row) { prtDetailRow.value = JSON.parse(JSON.stringify(row)); prtDetailVisible.value = true; }

    // -- 新增/编辑 --
    const prtFormMode = ref('add');
    const prtFormRef = ref(null);
    const prtForm = reactive({ id: '', orderNo: '', docType: '采购退料通知单', planExecDate: '', remark: '', erpDocNo: '', purchaseOrderNo: '', supplierName: '', detailLines: [] });
    const prtFormTab = ref('detail');
    const prtFormRules = { docType: [{ required: true, message: '请选择单据类型', trigger: 'change' }], purchaseOrderNo: [{ required: true, message: '请选择关联采购订单', trigger: 'change' }], supplierName: [{ required: true, message: '请选择供应商名称', trigger: 'change' }] };
    const prtLineSelectedIds = ref([]);

    const prtPoPickVisible = ref(false);
    const prtPoPickSelected = ref(null);
    const prtPoPickRows = computed(() => (poFiltered && poFiltered.value ? poFiltered.value.filter((r) => r.docStatus === '待执行' || r.docStatus === '执行中' || r.docStatus === '已完成') : []));
    function onPrtPoPickConfirm() {
      if (!prtPoPickSelected.value) { ElMessage.warning('请选择一条采购订单'); return; }
      const po = prtPoPickSelected.value;
      prtForm.purchaseOrderNo = po.orderNo || '';
      if (po.supplierName) prtForm.supplierName = po.supplierName;
      if (po.detailLines && po.detailLines.length) {
        const seen = new Set();
        prtForm.detailLines = [];
        po.detailLines.forEach((l) => {
          const mi = l.materialInfo || l.materialCode || '';
          if (mi && !seen.has(mi)) {
            seen.add(mi);
            prtForm.detailLines.push(buildPrtEmptyDetailLine({
              materialInfo: mi,
              unit: l.unit || 'kg',
              manageMethod: l.manageMethod || '条码',
              planPieces: l.planPieces || l.planQty || null,
              planQty: l.planQty || 0,
              remark: l.remark || '',
            }));
          }
        });
      }
      prtPoPickVisible.value = false;
    }

    const prtMatPickVisible = ref(false);
    const prtMatPickerLineIdx = ref(-1);
    const prtMatPickSelectedIds = ref([]);
    const prtMatPickRows = computed(() => {
      if (!prtForm.purchaseOrderNo) return [];
      const existingInfos = new Set(prtForm.detailLines.map((l) => l.materialInfo));
      return SEED_PRT_ORDERS.find((o) => o.purchaseOrderNo === prtForm.purchaseOrderNo) ? SEED_PRT_ORDERS.filter((o) => o.purchaseOrderNo === prtForm.purchaseOrderNo).flatMap((o) => (o.detailLines || []).filter((l) => !existingInfos.has(l.materialInfo)).map((l) => ({
        id: l.id || `ml-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        materialInfo: l.materialInfo,
        unit: l.unit,
        manageMethod: l.manageMethod,
      }))) : [];
    });
    function onPrtMatPickConfirm() {
      const selected = prtMatPickRows.value.filter((r) => prtMatPickSelectedIds.value.includes(r.id));
      selected.forEach((s) => {
        prtForm.detailLines.push(buildPrtEmptyDetailLine({
          materialInfo: s.materialInfo,
          unit: s.unit,
          manageMethod: s.manageMethod,
        }));
      });
      prtMatPickVisible.value = false;
      prtMatPickSelectedIds.value = [];
    }

    const prtSupplierPickVisible = ref(false);
    const prtSupplierPickSelected = ref(null);
    const prtSupplierPickRows = PRT_SUPPLIERS;
    function onPrtSupplierPickConfirm() {
      if (!prtSupplierPickSelected.value) { ElMessage.warning('请选择一条供应商'); return; }
      prtForm.supplierName = prtSupplierPickSelected.value.name;
      prtSupplierPickVisible.value = false;
    }

    function onPrtAddLine() {
      prtForm.detailLines.push(buildPrtEmptyDetailLine({}));
    }
    function onPrtBatchDeleteLines() {
      if (!prtLineSelectedIds.value.length) { ElMessage.warning('请先勾选明细行'); return; }
      ElMessageBox.confirm('确认是否删除', '提示', { confirmButtonText: '删除', cancelButtonText: '取消', type: 'warning' }).then(() => {
        prtForm.detailLines = prtForm.detailLines.filter((l) => !prtLineSelectedIds.value.includes(l.id));
        prtLineSelectedIds.value = [];
      }).catch(() => {});
    }

    function onPrtAdd() {
      prtFormMode.value = 'add';
      Object.assign(prtForm, { id: '', orderNo: '', docType: '采购退料通知单', planExecDate: '', remark: '', erpDocNo: '', purchaseOrderNo: '', supplierName: '', detailLines: [] });
      prtFormVisible.value = true;
    }
    function onPrtEdit(row) {
      prtFormMode.value = 'edit';
      const src = JSON.parse(JSON.stringify(row));
      Object.assign(prtForm, { id: src.id, orderNo: src.orderNo, docType: src.docType, planExecDate: src.planExecDate || '', remark: src.remark || '', erpDocNo: src.erpDocNo || '', purchaseOrderNo: src.purchaseOrderNo || '', supplierName: src.supplierName || '', detailLines: (src.detailLines || []).map((l) => ({ ...l, readonly: false })) });
      prtFormVisible.value = true;
    }
    function onPrtFormSave() {
      prtFormRef.value && prtFormRef.value.validate((valid) => {
        if (!valid) return;
        if (!prtForm.detailLines.length) { ElMessage.warning('请至少添加一行物料明细'); return; }
        if (prtForm.detailLines.some((l) => !l.planQty || l.planQty <= 0)) { ElMessage.warning('明细行计划数量必须大于 0'); return; }
        const payload = { ...prtForm };
        payload.orderNo = payload.orderNo || `RKTZ${new Date().toISOString().slice(0, 10).replace(/-/g, '')}${String(Math.floor(Math.random() * 900) + 100)}`;
        if (prtFormMode.value === 'add') {
          payload.id = `prt-${Date.now()}`;
          payload.docStatus = '待执行';
          payload.materialInfo = payload.detailLines.length ? payload.detailLines[0].materialInfo : '';
          payload.createdAt = new Date().toISOString().slice(0, 19).replace('T', ' ');
          prtTableData.value.unshift(payload);
        } else {
          const idx = prtTableData.value.findIndex((o) => o.id === prtForm.id);
          if (idx >= 0) {
            payload.docStatus = prtTableData.value[idx].docStatus;
            payload.createdAt = prtTableData.value[idx].createdAt;
            payload.materialInfo = payload.detailLines.length ? payload.detailLines[0].materialInfo : (prtTableData.value[idx].materialInfo || '');
            prtTableData.value[idx] = payload;
          }
        }
        prtFormVisible.value = false;
        resetPrtForm();
        ElMessage.success('保存成功');
      });
    }
    function resetPrtForm() {
      Object.assign(prtForm, { id: '', orderNo: '', docType: '采购退料通知单', planExecDate: '', remark: '', erpDocNo: '', purchaseOrderNo: '', supplierName: '', detailLines: [] });
      prtLineSelectedIds.value = [];
      prtFormRef.value && prtFormRef.value.resetFields();
    }

'''
content = content.replace(js_insert_marker, js_code_block + '\n' + js_insert_marker, 1)
print('✓ JS: inserted module data and methods')

# ==================== 13. Add to return statement ====================
# Insert exports before the epo exports
return_marker = "      EPO_ORDER_STATUSES, EPO_DOC_TYPES, EPO_PARTNER_TYPES, EPO_FLOW_STATUSES,"
return_insert = """      PR_ORDER_STATUSES, PR_DOC_TYPES, PR_STATUS_REMARKS, PR_FUNC_REMARKS,
      prActiveTab, prFormVisible, prDetailVisible, prDetailRow,
      prColumns, prLineColumns, prDetailLineColumns, PR_PO_PICK_COLUMNS, PR_MAT_PICK_COLUMNS,
      prQueryExpanded, prQuery, prSelectedIds, prPage, prPageSize, prFiltered, prPagedData,
      prFormMode, prFormRef, prForm, prFormRules, prFormTab, prLineSelectedIds,
      prPoPickVisible, prPoPickRows, prPoPickSelected, prMatPickVisible, prMatPickRows, prMatPickSelectedIds,
      prDocStatusTag, prCanEdit, poStatusTagClass,
      onPrQuery, onPrPageSizeChange, onPrResetQuery, onPrExport, onPrBatchDelete, onPrDetail,
      onPrAdd, onPrEdit, onPrFormSave, resetPrForm,
      onPrPoPickConfirm, onPrMatPickConfirm, onPrAddLine, onPrBatchDeleteLines,
      PRT_ORDER_STATUSES, PRT_DOC_TYPES, PRT_STATUS_REMARKS, PRT_FUNC_REMARKS,
      prtActiveTab, prtFormVisible, prtDetailVisible, prtDetailRow,
      prtColumns, prtLineColumns, prtDetailLineColumns, PRT_PO_PICK_COLUMNS, PRT_MAT_PICK_COLUMNS, PRT_SUPPLIER_PICK_COLUMNS,
      prtQueryExpanded, prtQuery, prtSelectedIds, prtPage, prtPageSize, prtFiltered, prtPagedData,
      prtFormMode, prtFormRef, prtForm, prtFormRules, prtFormTab, prtLineSelectedIds,
      prtPoPickVisible, prtPoPickRows, prtPoPickSelected, prtMatPickVisible, prtMatPickRows, prtMatPickSelectedIds,
      prtSupplierPickVisible, prtSupplierPickSelected, prtSupplierPickRows,
      prtDocStatusTag, prtCanEdit,
      onPrtQuery, onPrtPageSizeChange, onPrtResetQuery, onPrtExport, onPrtBatchDelete, onPrtDetail,
      onPrtAdd, onPrtEdit, onPrtFormSave, resetPrtForm,
      onPrtPoPickConfirm, onPrtMatPickConfirm, onPrtAddLine, onPrtBatchDeleteLines, onPrtSupplierPickConfirm,
      """
content = content.replace(return_marker, return_insert + '\n' + return_marker, 1)
print('✓ JS: added to return statement')

# ==================== Write back ====================
with open(DEMO_PATH, 'w', encoding='utf-8') as f:
    f.write(content)

print('\\nAll insertions complete.')
