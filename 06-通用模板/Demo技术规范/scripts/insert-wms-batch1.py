#!/usr/bin/env python3
"""Insert 空包材 3 modules + 生产 3 modules into Demo HTML."""

FILE = "/Users/yuanjie/PARA/01_Projects/20260612_系统基础_方案搭建/04-Demo原型/01-源代码/初始化系统_Demo.html"

with open(FILE, "r", encoding="utf-8") as f:
    content = f.read()

# ═══════════════════════════════════════════════════════════════════════════
# 1. PC Sidebar: Add empty-pack menu items + new wms-production submenu
# ═══════════════════════════════════════════════════════════════════════════

# Find the exiting wms-empty-pack in PC mode
old_empty_pack_pc = '''    <el-sub-menu index="wms-empty-pack">
            <template #title>
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">空包材</span>
            </template>
            <el-menu-item index="empty-pack-out-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">空包材出厂</span>
            </el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="wms-purchase">'''

new_empty_pack_pc = '''    <el-sub-menu index="wms-empty-pack">
            <template #title>
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">空包材</span>
            </template>
            <el-menu-item index="empty-inbound-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">空包材入厂</span>
            </el-menu-item>
            <el-menu-item index="empty-pack-out-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">空包材出厂</span>
            </el-menu-item>
            <el-menu-item index="empty-return-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">空包材退回</span>
            </el-menu-item>
            <el-menu-item index="empty-issue-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">空包材领用</span>
            </el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="wms-production">
            <template #title>
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">生产</span>
            </template>
            <el-menu-item index="production-inbound-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">生产入库</span>
            </el-menu-item>
            <el-menu-item index="production-return-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">生产退料</span>
            </el-menu-item>
            <el-menu-item index="production-pick-list">
              <menu-icon name="doc"></menu-icon>
              <span class="menu-item-label">生产领料</span>
            </el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="wms-purchase">'''

if old_empty_pack_pc in content:
    content = content.replace(old_empty_pack_pc, new_empty_pack_pc, 1)  # PC first
    print("✓ PC sidebar: empty-pack items + wms-production added")
else:
    print("✗ PC sidebar marker not found")

# ═══════════════════════════════════════════════════════════════════════════
# 2. APP Sidebar: Same changes
# ═══════════════════════════════════════════════════════════════════════════

# The APP sidebar has the same wms-empty-pack structure. Let's find it.
old_empty_pack_app = '''    <el-sub-menu index="wms-empty-pack">
      <template #title>
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">空包材</span>
      </template>
      <el-menu-item index="empty-pack-out-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">空包材出厂</span>
      </el-menu-item>
    </el-sub-menu>
    <el-sub-menu index="wms-purchase">'''

new_empty_pack_app = '''    <el-sub-menu index="wms-empty-pack">
      <template #title>
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">空包材</span>
      </template>
      <el-menu-item index="empty-inbound-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">空包材入厂</span>
      </el-menu-item>
      <el-menu-item index="empty-pack-out-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">空包材出厂</span>
      </el-menu-item>
      <el-menu-item index="empty-return-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">空包材退回</span>
      </el-menu-item>
      <el-menu-item index="empty-issue-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">空包材领用</span>
      </el-menu-item>
    </el-sub-menu>
    <el-sub-menu index="wms-production">
      <template #title>
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">生产</span>
      </template>
      <el-menu-item index="production-inbound-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">生产入库</span>
      </el-menu-item>
      <el-menu-item index="production-return-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">生产退料</span>
      </el-menu-item>
      <el-menu-item index="production-pick-list">
        <menu-icon name="doc"></menu-icon>
        <span class="menu-item-label">生产领料</span>
      </el-menu-item>
    </el-sub-menu>
    <el-sub-menu index="wms-purchase">'''

if old_empty_pack_app in content:
    content = content.replace(old_empty_pack_app, new_empty_pack_app, 1)
    print("✓ APP sidebar: empty-pack items + wms-production added")
else:
    print("✗ APP sidebar marker not found")

# Update APP default-openeds to include wms-production
old_app_default = ":default-openeds=\"['wms-mgmt', 'wms-empty-pack', 'wms-purchase']\""
new_app_default = ":default-openeds=\"['wms-mgmt', 'wms-empty-pack', 'wms-purchase', 'wms-production']\""
if old_app_default in content:
    content = content.replace(old_app_default, new_app_default)
    print("✓ APP default-openeds: wms-production added")
else:
    print("✗ APP default-openeds not found")

# ═══════════════════════════════════════════════════════════════════════════
# 3. Menu key constants
# ═══════════════════════════════════════════════════════════════════════════

old_keys = "const WMS_EMPTY_PACK_MENU_KEYS = ['emptypackout'];\nconst WMS_PURCHASE_MENU_KEYS = ['purchasereceipt', 'purchasereturn'];"
new_keys = "const WMS_EMPTY_PACK_MENU_KEYS = ['emptyinbound', 'emptypackout', 'emptyreturn', 'emptyissue'];\nconst WMS_PRODUCTION_MENU_KEYS = ['productioninbound', 'productionreturn', 'productionpick'];\nconst WMS_PURCHASE_MENU_KEYS = ['purchasereceipt', 'purchasereturn'];"
if old_keys in content:
    content = content.replace(old_keys, new_keys)
    print("✓ Menu key constants updated")
else:
    print("✗ Menu key constants not found")

# ═══════════════════════════════════════════════════════════════════════════
# 4. Menu-to-index mappings
# ═══════════════════════════════════════════════════════════════════════════

old_menu_map = "      emptypackout: 'empty-pack-out-list',"
new_menu_map = """      emptyinbound: 'empty-inbound-list',
      emptypackout: 'empty-pack-out-list',
      emptyreturn: 'empty-return-list',
      emptyissue: 'empty-issue-list',
      productioninbound: 'production-inbound-list',
      productionreturn: 'production-return-list',
      productionpick: 'production-pick-list',"""
if old_menu_map in content:
    content = content.replace(old_menu_map, new_menu_map)
    print("✓ Menu-to-index mappings updated")
else:
    print("✗ Menu map not found")

# ═══════════════════════════════════════════════════════════════════════════
# 5. Breadcrumb root/middle + menuOpeneds logic
# ═══════════════════════════════════════════════════════════════════════════

# menuOpeneds: add after WMS_EMPTY_PACK line
old_opened = "    if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-empty-pack');\n    if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-purchase');"
new_opened = "    if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-empty-pack');\n    if (WMS_PRODUCTION_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-production');\n    if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) open.push('wms-mgmt', 'wms-purchase');"
if old_opened in content:
    content = content.replace(old_opened, new_opened)
    print("✓ MenuOpeneds logic updated")
else:
    print("✗ MenuOpeneds not found")

# breadcrumbRoot: add after WMS_EMPTY_PACK line
old_root = "    if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';\n    if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';"
new_root = "    if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';\n    if (WMS_PRODUCTION_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';\n    if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) return '仓储管理';"
if old_root in content:
    content = content.replace(old_root, new_root)
    print("✓ BreadcrumbRoot updated")
else:
    print("✗ BreadcrumbRoot not found")

# breadcrumbMiddle
old_mid = "    if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '空包材';\n    if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) return '采购';"
new_mid = "    if (WMS_EMPTY_PACK_MENU_KEYS.includes(currentMenu.value)) return '空包材';\n    if (WMS_PRODUCTION_MENU_KEYS.includes(currentMenu.value)) return '生产';\n    if (WMS_PURCHASE_MENU_KEYS.includes(currentMenu.value)) return '采购';"
if old_mid in content:
    content = content.replace(old_mid, new_mid)
    print("✓ BreadcrumbMiddle updated")
else:
    print("✗ BreadcrumbMiddle not found")

# breadcrumbTitle
old_title = "      emptyinbound: '空包材入厂',\n      emptypackout: '空包材出厂',"
if old_title not in content:
    # Add emptyinbound entry
    old_title2 = "      emptypackout: '空包材出厂',\n      emptyreturn: '空包材退回',"
    if old_title2 not in content:
        old_title2 = "      emptypackout: '空包材出厂',"
    new_t = "      emptyinbound: '空包材入厂',\n      emptypackout: '空包材出厂',\n      emptyreturn: '空包材退回',\n      emptyissue: '空包材领用',\n      productioninbound: '生产入库',\n      productionreturn: '生产退料',\n      productionpick: '生产领料',"
    content = content.replace(old_title2, new_t)
    print("✓ BreadcrumbTitle updated")

# ═══════════════════════════════════════════════════════════════════════════
# 6. onMenuSelect handler
# ═══════════════════════════════════════════════════════════════════════════

old_select = "      else if (index === 'purchase-order-list') currentMenu.value = 'purchaseorder';"
new_select = """      else if (index === 'empty-inbound-list') currentMenu.value = 'emptyinbound';
      else if (index === 'empty-return-list') currentMenu.value = 'emptyreturn';
      else if (index === 'empty-issue-list') currentMenu.value = 'emptyissue';
      else if (index === 'production-inbound-list') currentMenu.value = 'productioninbound';
      else if (index === 'production-return-list') currentMenu.value = 'productionreturn';
      else if (index === 'production-pick-list') currentMenu.value = 'productionpick';
      else if (index === 'purchase-order-list') currentMenu.value = 'purchaseorder';"""
if old_select in content:
    content = content.replace(old_select, new_select)
    print("✓ onMenuSelect updated")
else:
    print("✗ onMenuSelect not found")

# ═══════════════════════════════════════════════════════════════════════════
# 7-12. Page-panel templates + JS code
# ═══════════════════════════════════════════════════════════════════════════

# Insert point: right before purchasereceipt page-panel
insert_marker = '        <!-- 仓储管理 · 采购入库 -->'

# Build all 6 templates + JS in one big block

templates_and_js = r'''
        <!-- 仓储管理 · 空包材入厂 -->
        <div class="page-panel" v-else-if="currentMenu === 'emptyinbound'">
          <div class="page-tabs">
            <el-tabs v-model="eibActiveTab">
              <el-tab-pane name="order" label="空瓶入厂单" />
              <el-tab-pane name="flow" label="入厂流水" />
            </el-tabs>
          </div>
          <!-- Tab1 空瓶入厂单 -->
          <template v-if="eibActiveTab === 'order'">
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onEibOrderQuery">
                  <el-form-item label="入厂单号"><el-input v-model="eibOrderQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="单据状态">
                    <el-select v-model="eibOrderQuery.docStatus" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="s in EIB_ORDER_STATUSES" :key="s" :label="s" :value="s" /></el-select>
                  </el-form-item>
                  <el-form-item label="单据类型">
                    <el-select v-model="eibOrderQuery.docType" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="t in EIB_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select>
                  </el-form-item>
                  <template v-if="eibOrderQueryExpanded">
                    <el-form-item label="往来对象类型"><el-select v-model="eibOrderQuery.partnerType" clearable placeholder="全部"><el-option label="全部" value="" /><el-option label="客户" value="客户" /><el-option label="供应商" value="供应商" /></el-select></el-form-item>
                    <el-form-item label="往来对象名称"><el-input v-model="eibOrderQuery.partnerName" clearable placeholder="请输入" /></el-form-item>
                  </template>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onEibOrderQuery">查询</el-button>
                <el-button @click="onEibOrderResetQuery">重置</el-button>
                <el-button link type="primary" @click="eibOrderQueryExpanded = !eibOrderQueryExpanded">{{ eibOrderQueryExpanded ? '收起' : '更多' }}</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info"><span class="list-toolbar__title">空瓶入厂单</span></div>
              <div class="list-toolbar__actions">
                <el-button type="primary" @click="onEibOrderAdd">新增</el-button>
                <el-button type="danger" @click="onEibOrderBatchDelete">批量删除</el-button>
                <el-button @click="onEibOrderExport">导出数据</el-button>
                <div class="list-toolbar__icons"><el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onEibOrderQuery">⟳</button></el-tooltip><el-tooltip content="设置"><button type="button" class="icon-btn" @click="ElMessage.info('设置')">⚙</button></el-tooltip></div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="eibPagedData" :columns="eibOrderColumns" :selected-ids="eibSelectedIds" @update:selected-ids="eibSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #eib_status="{ row }"><span class="tag" :class="eibStatusTag(row.docStatus)">{{ row.docStatus }}</span></template>
                <template #eib_actions="{ row }"><div class="row-op"><el-button v-if="eibCanEdit(row)" link type="primary" @click="onEibOrderEdit(row)">编辑</el-button></div></template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="eibPage" v-model:page-size="eibPageSize" :total="eibFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="eibPage = 1"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination>
              </div>
            </div>
          </section>
          </template>
          <!-- Tab2 入厂流水 -->
          <template v-if="eibActiveTab === 'flow'">
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onEibFlowQuery">
                  <el-form-item label="流水状态"><el-select v-model="eibFlowQuery.flowStatus" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="s in EIB_FLOW_STATUSES" :key="s" :label="s" :value="s" /></el-select></el-form-item>
                  <el-form-item label="条码号"><el-input v-model="eibFlowQuery.barcode" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="包材编号"><el-input v-model="eibFlowQuery.packNo" clearable placeholder="请输入" /></el-form-item>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onEibFlowQuery">查询</el-button>
                <el-button @click="onEibFlowResetQuery">重置</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info"><span class="list-toolbar__title">入厂流水</span></div>
              <div class="list-toolbar__actions">
                <el-button @click="ElMessage.success('导出任务已创建，请稍后在下载中心查看')">导出数据</el-button>
                <div class="list-toolbar__icons"><el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onEibFlowQuery">⟳</button></el-tooltip></div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="eibFlowPagedData" :columns="eibFlowColumns" :selected-ids="eibFlowSelectedIds" @update:selected-ids="eibFlowSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #eib_fl_status="{ row }"><span class="tag" :class="eibStatusTag(row.flowStatus)">{{ row.flowStatus }}</span></template>
                <template #eib_fl_actions="{ row }"><div class="row-op"><el-button link type="primary" @click="ElMessage.info('作业详情: ' + row.barcode)">作业详情</el-button></div></template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="eibFlowPage" v-model:page-size="eibFlowPageSize" :total="eibFlowFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="eibFlowPage = 1"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination>
              </div>
            </div>
          </section>
          </template>
          <!-- 空包材入厂 · 新增/编辑弹窗 -->
          <el-dialog v-model="eibFormVisible" class="demo-dialog--biz" :title="eibFormMode === 'add' ? '新增' : '编辑'" width="960px" top="8vh" align-center destroy-on-close append-to-body @closed="resetEibForm">
            <el-form ref="eibFormRef" :model="eibForm" :rules="eibFormRules" label-width="120px">
              <div class="demo-form-grid">
                <el-form-item label="入厂单号" prop="orderNo"><el-input v-model="eibForm.orderNo" placeholder="6位数字" /></el-form-item>
                <el-form-item label="往来对象类型" prop="partnerType"><el-select v-model="eibForm.partnerType" placeholder="请选择" style="width:100%"><el-option label="客户" value="客户" /><el-option label="供应商" value="供应商" /></el-select></el-form-item>
                <el-form-item label="往来对象名称" prop="partnerName"><el-input v-model="eibForm.partnerName" placeholder="请输入" /></el-form-item>
                <el-form-item label="单据类型" prop="docType"><el-select v-model="eibForm.docType" placeholder="请选择" style="width:100%"><el-option v-for="t in EIB_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item>
                <el-form-item label="备注" class="span-2"><el-input v-model="eibForm.remark" placeholder="请输入" /></el-form-item>
              </div>
            </el-form>
            <template #footer><el-button @click="eibFormVisible = false">取消</el-button><el-button type="primary" @click="onEibFormSave">保存</el-button></template>
          </el-dialog>
        </div>

        <!-- 仓储管理 · 空包材退回 -->
        <div class="page-panel" v-else-if="currentMenu === 'emptyreturn'">
          <div class="page-tabs"><el-tabs><el-tab-pane name="list" label="空包材退回申请单" /></el-tabs></div>
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onErtQuery">
                  <el-form-item label="申请单号"><el-input v-model="ertQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="单据状态"><el-select v-model="ertQuery.docStatus" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="s in ERT_STATUSES" :key="s" :label="s" :value="s" /></el-select></el-form-item>
                  <el-form-item label="单据类型"><el-select v-model="ertQuery.docType" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="t in ERT_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item>
                  <template v-if="ertQueryExpanded">
                    <el-form-item label="计划日期"><el-date-picker v-model="ertQuery.planDate" type="date" value-format="YYYY-MM-DD" clearable placeholder="选择日期" /></el-form-item>
                    <el-form-item label="制单人"><el-input v-model="ertQuery.creator" clearable placeholder="请输入" /></el-form-item>
                  </template>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onErtQuery">查询</el-button>
                <el-button @click="onErtResetQuery">重置</el-button>
                <el-button link type="primary" @click="ertQueryExpanded = !ertQueryExpanded">{{ ertQueryExpanded ? '收起' : '更多' }}</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info"><span class="list-toolbar__title">空包材退回申请单</span></div>
              <div class="list-toolbar__actions">
                <el-button type="primary" @click="onErtAdd">新增</el-button>
                <el-button type="danger" @click="onErtBatchDelete">批量删除</el-button>
                <el-button @click="ElMessage.success('导出任务已创建，请稍后在下载中心查看')">导出数据</el-button>
                <div class="list-toolbar__icons"><el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onErtQuery">⟳</button></el-tooltip><el-tooltip content="设置"><button type="button" class="icon-btn" @click="ElMessage.info('设置')">⚙</button></el-tooltip></div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="ertPagedData" :columns="ertColumns" :selected-ids="ertSelectedIds" @update:selected-ids="ertSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #ert_status="{ row }"><span class="tag" :class="ertStatusTag(row.docStatus)">{{ row.docStatus }}</span></template>
                <template #ert_actions="{ row }"><div class="row-op"><el-button link type="primary" @click="onErtDetail(row)">详情</el-button><el-button v-if="ertCanEdit(row)" link type="primary" @click="onErtEdit(row)">编辑</el-button></div></template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="ertPage" v-model:page-size="ertPageSize" :total="ertFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="ertPage = 1"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination>
              </div>
            </div>
          </section>
          <!-- 空包材退回 · 新增/编辑弹窗 -->
          <el-dialog v-model="ertFormVisible" class="demo-dialog--biz" :title="ertFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetErtForm">
            <el-form ref="ertFormRef" :model="ertForm" :rules="ertFormRules" label-width="120px">
              <el-row :gutter="20">
                <el-col :span="6"><el-form-item label="单据类型"><el-input v-model="ertForm.docType" disabled placeholder="自动生成" /></el-form-item></el-col>
                <el-col :span="6"><el-form-item label="申请单号" prop="orderNo"><el-input v-model="ertForm.orderNo" placeholder="请输入" /></el-form-item></el-col>
                <el-col :span="6"><el-form-item label="计划日期"><el-date-picker v-model="ertForm.planDate" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" style="width:100%" /></el-form-item></el-col>
                <el-col :span="6"><el-form-item label="备注"><el-input v-model="ertForm.remark" placeholder="请输入" /></el-form-item></el-col>
              </el-row>
            </el-form>
            <div class="list-toolbar" style="border-top:none;padding-top:0;"><div class="list-toolbar__actions"><el-button type="primary" @click="onErtAddLine">添加明细行</el-button><el-button type="danger" @click="onErtBatchDeleteLines">批量删除</el-button></div></div>
            <div class="list-body" style="padding:0 0 8px;">
              <demo-vxe-grid :data="ertForm.detailLines" :columns="ertDetailColumns" :selected-ids="ertLineSelectedIds" @update:selected-ids="ertLineSelectedIds = $event" max-height="360px">
                <template #ert_dl_archive="{ row }"><el-select v-model="row.archiveType" size="small" clearable placeholder="选择" style="width:100%" @change="ertOnArchiveChange(row)"><el-option v-for="a in ERT_ARCHIVE_TYPES" :key="a" :label="a" :value="a" /></el-select></template>
                <template #ert_dl_pack_type="{ row }"><el-select v-model="row.packType" size="small" clearable placeholder="选择" style="width:100%"><el-option v-for="p in ertPackTypeOptions(row.archiveType)" :key="p" :label="p" :value="p" /></el-select></template>
                <template #ert_dl_pieces="{ row }"><el-input-number v-model="row.planPieces" :min="1" size="small" controls-position="right" style="width:100%"></el-input-number></template>
                <template #ert_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
              </demo-vxe-grid>
            </div>
            <template #footer><el-button @click="ertFormVisible = false">取消</el-button><el-button type="primary" @click="onErtFormSave">保存</el-button></template>
          </el-dialog>
          <!-- 空包材退回 · 详情弹窗 -->
          <el-dialog v-model="ertDetailVisible" class="demo-dialog--biz" title="详情" width="min(96vw,1200px)" top="4vh" align-center destroy-on-close append-to-body @closed="ertDetailRow = null">
            <template v-if="ertDetailRow">
              <el-descriptions :column="4" border>
                <el-descriptions-item label="申请单号">{{ ertDetailRow.orderNo }}</el-descriptions-item>
                <el-descriptions-item label="单据状态"><span class="tag" :class="ertStatusTag(ertDetailRow.docStatus)">{{ ertDetailRow.docStatus }}</span></el-descriptions-item>
                <el-descriptions-item label="单据类型">{{ ertDetailRow.docType }}</el-descriptions-item>
                <el-descriptions-item label="计划日期">{{ ertDetailRow.planDate || '—' }}</el-descriptions-item>
                <el-descriptions-item label="备注" :span="2">{{ ertDetailRow.remark || '—' }}</el-descriptions-item>
                <el-descriptions-item label="制单时间">{{ ertDetailRow.createdAt || '—' }}</el-descriptions-item>
                <el-descriptions-item label="制单人">{{ ertDetailRow.creator || '—' }}</el-descriptions-item>
              </el-descriptions>
              <div class="list-body" style="padding:0;margin-top:12px;"><demo-vxe-grid :data="ertDetailRow.detailLines || []" :columns="ertDetailReadonlyColumns" max-height="280px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #ert_dr_status="{ row }"><span class="tag tag-gr">{{ row.lineStatus || '待执行' }}</span></template></demo-vxe-grid></div>
              <h4 style="margin:12px 0 8px;">流水记录</h4>
              <div class="list-body" style="padding:0;"><demo-vxe-grid :data="ertDetailRow.flowLines || []" :columns="ertFlowDetailColumns" max-height="280px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>
            </template>
            <template #footer><el-button @click="ertDetailVisible = false">关闭</el-button></template>
          </el-dialog>
        </div>

        <!-- 仓储管理 · 空包材领用 -->
        <div class="page-panel" v-else-if="currentMenu === 'emptyissue'">
          <div class="page-tabs"><el-tabs><el-tab-pane name="list" label="空包材领用申请单" /></el-tabs></div>
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onEisQuery">
                  <el-form-item label="申请单号"><el-input v-model="eisQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="单据状态"><el-select v-model="eisQuery.docStatus" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="s in EIS_STATUSES" :key="s" :label="s" :value="s" /></el-select></el-form-item>
                  <el-form-item label="单据类型"><el-select v-model="eisQuery.docType" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="t in EIS_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item>
                  <template v-if="eisQueryExpanded"><el-form-item label="计划日期"><el-date-picker v-model="eisQuery.planDate" type="date" value-format="YYYY-MM-DD" clearable placeholder="选择日期" /></el-form-item></template>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onEisQuery">查询</el-button>
                <el-button @click="onEisResetQuery">重置</el-button>
                <el-button link type="primary" @click="eisQueryExpanded = !eisQueryExpanded">{{ eisQueryExpanded ? '收起' : '更多' }}</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info"><span class="list-toolbar__title">空包材领用申请单</span></div>
              <div class="list-toolbar__actions">
                <el-button type="primary" @click="onEisAdd">新增</el-button>
                <el-button type="danger" @click="onEisBatchDelete">批量删除</el-button>
                <el-button @click="ElMessage.success('导出任务已创建，请稍后在下载中心查看')">导出数据</el-button>
                <div class="list-toolbar__icons"><el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onEisQuery">⟳</button></el-tooltip><el-tooltip content="设置"><button type="button" class="icon-btn" @click="ElMessage.info('设置')">⚙</button></el-tooltip></div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="eisPagedData" :columns="eisColumns" :selected-ids="eisSelectedIds" @update:selected-ids="eisSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #eis_status="{ row }"><span class="tag" :class="eisStatusTag(row.docStatus)">{{ row.docStatus }}</span></template>
                <template #eis_actions="{ row }"><div class="row-op"><el-button link type="primary" @click="onEisDetail(row)">详情</el-button><el-button v-if="eisCanEdit(row)" link type="primary" @click="onEisEdit(row)">编辑</el-button></div></template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="eisPage" v-model:page-size="eisPageSize" :total="eisFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="eisPage = 1"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination>
              </div>
            </div>
          </section>
          <!-- 空包材领用 · 新增/编辑弹窗 (same structure as 退回 but 包材类型 not 钢包材类型) -->
          <el-dialog v-model="eisFormVisible" class="demo-dialog--biz" :title="eisFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetEisForm">
            <el-form ref="eisFormRef" :model="eisForm" :rules="eisFormRules" label-width="120px">
              <el-row :gutter="20">
                <el-col :span="8"><el-form-item label="单据类型"><el-input v-model="eisForm.docType" disabled placeholder="自动生成" /></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="申请单号" prop="orderNo"><el-input v-model="eisForm.orderNo" placeholder="请输入" /></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="计划日期"><el-date-picker v-model="eisForm.planDate" type="date" value-format="YYYY-MM-DD" placeholder="选择日期" style="width:100%" /></el-form-item></el-col>
              </el-row>
            </el-form>
            <div class="list-toolbar" style="border-top:none;padding-top:0;"><div class="list-toolbar__actions"><el-button type="primary" @click="onEisAddLine">添加明细行</el-button><el-button type="danger" @click="onEisBatchDeleteLines">批量删除</el-button></div></div>
            <div class="list-body" style="padding:0 0 8px;">
              <demo-vxe-grid :data="eisForm.detailLines" :columns="eisDetailColumns" :selected-ids="eisLineSelectedIds" @update:selected-ids="eisLineSelectedIds = $event" max-height="360px">
                <template #eis_dl_archive="{ row }"><el-select v-model="row.archiveType" size="small" clearable placeholder="选择" style="width:100%" @change="eisOnArchiveChange(row)"><el-option v-for="a in EIS_ARCHIVE_TYPES" :key="a" :label="a" :value="a" /></el-select></template>
                <template #eis_dl_pack_type="{ row }"><el-select v-model="row.packType" size="small" clearable placeholder="选择" style="width:100%"><el-option v-for="p in eisPackTypeOptions(row.archiveType)" :key="p" :label="p" :value="p" /></el-select></template>
                <template #eis_dl_pieces="{ row }"><el-input-number v-model="row.planPieces" :min="1" size="small" controls-position="right" style="width:100%"></el-input-number></template>
                <template #eis_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
              </demo-vxe-grid>
            </div>
            <template #footer><el-button @click="eisFormVisible = false">取消</el-button><el-button type="primary" @click="onEisFormSave">保存</el-button></template>
          </el-dialog>
          <!-- 空包材领用 · 详情弹窗 -->
          <el-dialog v-model="eisDetailVisible" class="demo-dialog--biz" title="详情" width="min(96vw,1200px)" top="4vh" align-center destroy-on-close append-to-body @closed="eisDetailRow = null">
            <template v-if="eisDetailRow">
              <el-descriptions :column="4" border>
                <el-descriptions-item label="申请单号">{{ eisDetailRow.orderNo }}</el-descriptions-item>
                <el-descriptions-item label="单据状态"><span class="tag" :class="eisStatusTag(eisDetailRow.docStatus)">{{ eisDetailRow.docStatus }}</span></el-descriptions-item>
                <el-descriptions-item label="单据类型">{{ eisDetailRow.docType }}</el-descriptions-item>
                <el-descriptions-item label="计划日期">{{ eisDetailRow.planDate || '—' }}</el-descriptions-item>
                <el-descriptions-item label="备注" :span="2">{{ eisDetailRow.remark || '—' }}</el-descriptions-item>
                <el-descriptions-item label="制单时间">{{ eisDetailRow.createdAt || '—' }}</el-descriptions-item>
                <el-descriptions-item label="制单人">{{ eisDetailRow.creator || '—' }}</el-descriptions-item>
              </el-descriptions>
              <div class="list-body" style="padding:0;margin-top:12px;"><demo-vxe-grid :data="eisDetailRow.detailLines || []" :columns="eisDetailReadonlyColumns" max-height="280px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #eis_dr_status="{ row }"><span class="tag tag-gr">{{ row.lineStatus || '待执行' }}</span></template></demo-vxe-grid></div>
              <h4 style="margin:12px 0 8px;">流水记录</h4>
              <div class="list-body" style="padding:0;"><demo-vxe-grid :data="eisDetailRow.flowLines || []" :columns="eisFlowDetailColumns" max-height="280px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>
            </template>
            <template #footer><el-button @click="eisDetailVisible = false">关闭</el-button></template>
          </el-dialog>
        </div>

        <!-- 仓储管理 · 生产入库 -->
        <div class="page-panel" v-else-if="currentMenu === 'productioninbound'">
          <div class="page-tabs">
            <el-tabs v-model="pibActiveTab">
              <el-tab-pane name="order" label="生产入库申请单" />
              <el-tab-pane name="inbound" label="生产入库单" />
              <el-tab-pane name="flow" label="入库流水" />
            </el-tabs>
          </div>
          <template v-if="pibActiveTab === 'order'">
          <section class="query-area">
            <div class="query-area__row"><div class="query-area__fields"><el-form :inline="true" class="query-form" @keyup.enter="onPibQuery"><el-form-item label="单号"><el-input v-model="pibQuery.orderNo" clearable placeholder="请输入" /></el-form-item><el-form-item label="单据状态"><el-select v-model="pibQuery.docStatus" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="s in PIB_STATUSES" :key="s" :label="s" :value="s" /></el-select></el-form-item><el-form-item label="单据类型"><el-select v-model="pibQuery.docType" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="t in PIB_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item><template v-if="pibQueryExpanded"><el-form-item label="计划执行日期"><el-date-picker v-model="pibQuery.planExecDate" type="date" value-format="YYYY-MM-DD" clearable placeholder="选择日期" /></el-form-item><el-form-item label="物料信息"><el-input v-model="pibQuery.materialInfo" clearable placeholder="请输入" /></el-form-item></template></el-form></div><div class="query-area__actions"><el-button type="primary" @click="onPibQuery">查询</el-button><el-button @click="onPibResetQuery">重置</el-button><el-button link type="primary" @click="pibQueryExpanded = !pibQueryExpanded">{{ pibQueryExpanded ? '收起' : '更多' }}</el-button></div></div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">生产入库申请单</span></div><div class="list-toolbar__actions"><el-button type="primary" @click="onPibAdd">新增</el-button><el-button type="danger" @click="onPibBatchDelete">批量删除</el-button><el-button @click="ElMessage.success('导出任务已创建')">导出数据</el-button><div class="list-toolbar__icons"><el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onPibQuery">⟳</button></el-tooltip></div></div></div>
            <div class="list-body"><demo-vxe-grid :data="pibPagedData" :columns="pibOrderColumns" :selected-ids="pibSelectedIds" @update:selected-ids="pibSelectedIds = $event"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #pib_status="{ row }"><span class="tag" :class="pibStatusTag(row.docStatus)">{{ row.docStatus }}</span></template><template #pib_actions="{ row }"><div class="row-op"><el-button link type="primary" @click="onPibDetail(row)">详情</el-button><el-button v-if="pibCanEdit(row)" link type="primary" @click="onPibEdit(row)">编辑</el-button></div></template></demo-vxe-grid>
            <div class="list-pager"><el-pagination v-model:current-page="pibPage" v-model:page-size="pibPageSize" :total="pibFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="pibPage = 1"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div>
          </section>
          </template>
          <template v-if="pibActiveTab === 'inbound'">
          <section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">生产入库单</span></div></div>
            <div class="list-body"><demo-vxe-grid :data="pibInboundPagedData" :columns="pibInboundColumns" max-height="400px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid>
            <div class="list-pager"><el-pagination v-model:current-page="pibInboundPage" v-model:page-size="pibInboundPageSize" :total="pibInboundData.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <template v-if="pibActiveTab === 'flow'">
          <section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">入库流水</span></div></div>
            <div class="list-body"><demo-vxe-grid :data="pibFlowPagedData" :columns="pibFlowColumns" max-height="400px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #pib_fl_status="{ row }"><span class="tag" :class="pibStatusTag(row.flowStatus)">{{ row.flowStatus }}</span></template></demo-vxe-grid>
            <div class="list-pager"><el-pagination v-model:current-page="pibFlowPage" v-model:page-size="pibFlowPageSize" :total="pibFlowData.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <!-- 生产入库 · 新增/编辑弹窗 -->
          <el-dialog v-model="pibFormVisible" class="demo-dialog--biz" :title="pibFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetPibForm">
            <el-form ref="pibFormRef" :model="pibForm" :rules="pibFormRules" label-width="120px">
              <el-row :gutter="20">
                <el-col :span="8"><el-form-item label="单号"><span>{{ pibForm.orderNo || '自动生成' }}</span></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="单据类型" prop="docType"><el-select v-model="pibForm.docType" style="width:100%"><el-option v-for="t in PIB_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="计划执行日期"><el-date-picker v-model="pibForm.planExecDate" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item></el-col>
              </el-row>
              <el-row :gutter="20">
                <el-col :span="8"><el-form-item label="关联订单类型"><el-select v-model="pibForm.orderType" style="width:100%"><el-option label="生产订单" value="生产订单" /><el-option label="充装订单" value="充装订单" /></el-select></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="关联订单号"><el-input v-model="pibForm.orderLinkNo" placeholder="选择关联订单" readonly @click="ElMessage.info('选择关联订单')"><template #suffix><span class="suffix-btn">选择</span></template></el-input></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="备注"><el-input v-model="pibForm.remark" placeholder="请输入" /></el-form-item></el-col>
              </el-row>
            </el-form>
            <div class="list-toolbar" style="border-top:none;padding-top:0;"><div class="list-toolbar__actions"><el-button type="primary" @click="onPibAddLine">选择物料</el-button><el-button type="danger" @click="onPibBatchDeleteLines">批量删除</el-button></div></div>
            <div class="list-body" style="padding:0 0 8px;"><demo-vxe-grid :data="pibForm.detailLines" :columns="pibDetailColumns" :selected-ids="pibLineSelectedIds" @update:selected-ids="pibLineSelectedIds = $event" max-height="320px"><template #pib_dl_qty="{ row }"><el-input-number v-model="row.planQty" :min="0.01" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number></template><template #pib_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>
            <template #footer><el-button @click="pibFormVisible = false">取消</el-button><el-button type="primary" @click="onPibFormSave">确认</el-button></template>
          </el-dialog>
          <!-- 生产入库 · 详情弹窗 -->
          <el-dialog v-model="pibDetailVisible" class="demo-dialog--biz" title="详情" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body>
            <template v-if="pibDetailRow"><el-descriptions :column="3" border><el-descriptions-item label="单号">{{ pibDetailRow.orderNo }}</el-descriptions-item><el-descriptions-item label="单据状态"><span class="tag" :class="pibStatusTag(pibDetailRow.docStatus)">{{ pibDetailRow.docStatus }}</span></el-descriptions-item><el-descriptions-item label="单据类型">{{ pibDetailRow.docType }}</el-descriptions-item><el-descriptions-item label="计划执行日期">{{ pibDetailRow.planExecDate || '—' }}</el-descriptions-item><el-descriptions-item label="关联订单类型">{{ pibDetailRow.orderType || '—' }}</el-descriptions-item><el-descriptions-item label="关联订单号">{{ pibDetailRow.orderLinkNo || '—' }}</el-descriptions-item><el-descriptions-item label="备注" :span="3">{{ pibDetailRow.remark || '—' }}</el-descriptions-item></el-descriptions>
            <div class="list-body" style="padding:0;margin-top:12px;"><demo-vxe-grid :data="pibDetailRow.detailLines || []" :columns="pibDetailReadonlyColumns" max-height="280px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #pib_dr_status="{ row }"><span class="tag tag-gr">{{ row.lineStatus || '待执行' }}</span></template></demo-vxe-grid></div></template>
            <template #footer><el-button @click="pibDetailVisible = false">关闭</el-button></template>
          </el-dialog>
        </div>

        <!-- 仓储管理 · 生产退料 -->
        <div class="page-panel" v-else-if="currentMenu === 'productionreturn'">
          <div class="page-tabs"><el-tabs v-model="prdActiveTab"><el-tab-pane name="order" label="生产退料申请单" /><el-tab-pane name="outbound" label="退料出库单" /><el-tab-pane name="flow" label="退料流水" /></el-tabs></div>
          <template v-if="prdActiveTab === 'order'">
          <section class="query-area"><div class="query-area__row"><div class="query-area__fields"><el-form :inline="true" class="query-form" @keyup.enter="onPrdQuery"><el-form-item label="单号"><el-input v-model="prdQuery.orderNo" clearable placeholder="请输入" /></el-form-item><el-form-item label="单据状态"><el-select v-model="prdQuery.docStatus" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="s in PRD_STATUSES" :key="s" :label="s" :value="s" /></el-select></el-form-item><el-form-item label="单据类型"><el-select v-model="prdQuery.docType" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="t in PRD_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item></el-form></div><div class="query-area__actions"><el-button type="primary" @click="onPrdQuery">查询</el-button><el-button @click="onPrdResetQuery">重置</el-button></div></div></section>
          <section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">生产退料申请单</span></div><div class="list-toolbar__actions"><el-button type="primary" @click="onPrdAdd">新增</el-button><el-button type="danger" @click="onPrdBatchDelete">批量删除</el-button><el-button @click="ElMessage.success('导出任务已创建')">导出数据</el-button></div></div><div class="list-body"><demo-vxe-grid :data="prdPagedData" :columns="prdOrderColumns" :selected-ids="prdSelectedIds" @update:selected-ids="prdSelectedIds = $event"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #prd_status="{ row }"><span class="tag" :class="prdStatusTag(row.docStatus)">{{ row.docStatus }}</span></template><template #prd_actions="{ row }"><div class="row-op"><el-button link type="primary" @click="onPrdDetail(row)">详情</el-button><el-button v-if="prdCanEdit(row)" link type="primary" @click="onPrdEdit(row)">编辑</el-button></div></template></demo-vxe-grid><div class="list-pager"><el-pagination v-model:current-page="prdPage" v-model:page-size="prdPageSize" :total="prdFiltered.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="prdPage = 1"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <template v-if="prdActiveTab === 'outbound'"><section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">退料出库单</span></div></div><div class="list-body"><demo-vxe-grid :data="prdOutboundPagedData" :columns="prdOutboundColumns" max-height="400px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid><div class="list-pager"><el-pagination v-model:current-page="prdOutboundPage" v-model:page-size="prdOutboundPageSize" :total="prdOutboundData.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <template v-if="prdActiveTab === 'flow'"><section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">退料流水</span></div></div><div class="list-body"><demo-vxe-grid :data="prdFlowPagedData" :columns="prdFlowColumns" max-height="400px"><template #prd_fl_status="{ row }"><span class="tag" :class="prdStatusTag(row.flowStatus)">{{ row.flowStatus }}</span></template></demo-vxe-grid><div class="list-pager"><el-pagination v-model:current-page="prdFlowPage" v-model:page-size="prdFlowPageSize" :total="prdFlowData.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <!-- 生产退料 · 新增/编辑弹窗 -->
          <el-dialog v-model="prdFormVisible" class="demo-dialog--biz" :title="prdFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetPrdForm">
            <el-form ref="prdFormRef" :model="prdForm" :rules="prdFormRules" label-width="130px">
              <el-row :gutter="20">
                <el-col :span="8"><el-form-item label="单号"><span>{{ prdForm.orderNo || '自动生成' }}</span></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="单据类型" prop="docType"><el-select v-model="prdForm.docType" style="width:100%"><el-option v-for="t in PRD_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="计划执行日期"><el-date-picker v-model="prdForm.planExecDate" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item></el-col>
              </el-row>
              <el-row :gutter="20">
                <el-col :span="8"><el-form-item label="关联生产领料单"><el-input v-model="prdForm.relPickOrder" placeholder="选择领料单" readonly @click="ElMessage.info('选择关联生产领料单')"><template #suffix><span class="suffix-btn">选择</span></template></el-input></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="关联生产订单"><el-input v-model="prdForm.relProdOrder" disabled placeholder="自动带入" /></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="备注"><el-input v-model="prdForm.remark" placeholder="请输入" /></el-form-item></el-col>
              </el-row>
            </el-form>
            <div class="list-toolbar" style="border-top:none;padding-top:0;"><div class="list-toolbar__actions"><el-button type="primary" @click="onPrdAddLine">选择物料</el-button><el-button type="danger" @click="onPrdBatchDeleteLines">批量删除</el-button></div></div>
            <div class="list-body" style="padding:0 0 8px;"><demo-vxe-grid :data="prdForm.detailLines" :columns="prdDetailColumns" :selected-ids="prdLineSelectedIds" @update:selected-ids="prdLineSelectedIds = $event" max-height="320px"><template #prd_dl_qty="{ row }"><el-input-number v-model="row.planQty" :min="0.01" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number></template><template #prd_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>
            <template #footer><el-button @click="prdFormVisible = false">取消</el-button><el-button type="primary" @click="onPrdFormSave">确认</el-button></template>
          </el-dialog>
          <!-- 生产退料 · 详情弹窗 -->
          <el-dialog v-model="prdDetailVisible" class="demo-dialog--biz" title="详情" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body>
            <template v-if="prdDetailRow"><el-descriptions :column="3" border><el-descriptions-item label="单号">{{ prdDetailRow.orderNo }}</el-descriptions-item><el-descriptions-item label="单据状态"><span class="tag" :class="prdStatusTag(prdDetailRow.docStatus)">{{ prdDetailRow.docStatus }}</span></el-descriptions-item><el-descriptions-item label="单据类型">{{ prdDetailRow.docType }}</el-descriptions-item><el-descriptions-item label="计划执行日期">{{ prdDetailRow.planExecDate || '—' }}</el-descriptions-item><el-descriptions-item label="关联生产领料单">{{ prdDetailRow.relPickOrder || '—' }}</el-descriptions-item><el-descriptions-item label="关联生产订单">{{ prdDetailRow.relProdOrder || '—' }}</el-descriptions-item><el-descriptions-item label="备注" :span="3">{{ prdDetailRow.remark || '—' }}</el-descriptions-item></el-descriptions>
            <div class="list-body" style="padding:0;margin-top:12px;"><demo-vxe-grid :data="prdDetailRow.detailLines || []" :columns="prdDetailReadonlyColumns" max-height="280px"><template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #prd_dr_status="{ row }"><span class="tag tag-gr">{{ row.lineStatus || '待执行' }}</span></template></demo-vxe-grid></div></template>
            <template #footer><el-button @click="prdDetailVisible = false">关闭</el-button></template>
          </el-dialog>
        </div>

        <!-- 仓储管理 · 生产领料 -->
        <div class="page-panel" v-else-if="currentMenu === 'productionpick'">
          <div class="page-tabs"><el-tabs v-model="ppkActiveTab"><el-tab-pane name="order" label="生产领料申请单" /><el-tab-pane name="outbound" label="领料出库单" /><el-tab-pane name="flow" label="领料流水" /></el-tabs></div>
          <template v-if="ppkActiveTab === 'order'">
          <section class="query-area"><div class="query-area__row"><div class="query-area__fields"><el-form :inline="true" class="query-form" @keyup.enter="onPpkQuery"><el-form-item label="单号"><el-input v-model="ppkQuery.orderNo" clearable placeholder="请输入" /></el-form-item><el-form-item label="单据状态"><el-select v-model="ppkQuery.docStatus" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="s in PPK_STATUSES" :key="s" :label="s" :value="s" /></el-select></el-form-item><el-form-item label="领至线边仓"><el-select v-model="ppkQuery.lineSideWarehouse" clearable placeholder="全部"><el-option label="全部" value="" /><el-option v-for="w in PPK_WAREHOUSES" :key="w" :label="w" :value="w" /></el-select></el-form-item></el-form></div><div class="query-area__actions"><el-button type="primary" @click="onPpkQuery">查询</el-button><el-button @click="onPpkResetQuery">重置</el-button></div></div></section>
          <section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">生产领料申请单</span></div><div class="list-toolbar__actions"><el-button type="primary" @click="onPpkAdd">新增</el-button><el-button type="danger" @click="onPpkBatchDelete">批量删除</el-button><el-button @click="ElMessage.success('导出任务已创建')">导出数据</el-button></div></div><div class="list-body"><demo-vxe-grid :data="ppkPagedData" :columns="ppkOrderColumns" :selected-ids="ppkSelectedIds" @update:selected-ids="ppkSelectedIds = $event"><template #pk_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #ppk_status="{ row }"><span class="tag" :class="ppkStatusTag(row.docStatus)">{{ row.docStatus }}</span></template><template #ppk_actions="{ row }"><div class="row-op"><el-button link type="primary" @click="onPpkDetail(row)">详情</el-button><el-button v-if="ppkCanEdit(row)" link type="primary" @click="onPpkEdit(row)">编辑</el-button></div></template></demo-vxe-grid><div class="list-pager"><el-pagination v-model:current-page="ppkPage" v-model:page-size="ppkPageSize" :total="ppkFiltered.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="ppkPage = 1"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <template v-if="ppkActiveTab === 'outbound'"><section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">领料出库单</span></div></div><div class="list-body"><demo-vxe-grid :data="ppkOutboundPagedData" :columns="ppkOutboundColumns" max-height="400px"><template #pk_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid><div class="list-pager"><el-pagination v-model:current-page="ppkOutboundPage" v-model:page-size="ppkOutboundPageSize" :total="ppkOutboundData.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <template v-if="ppkActiveTab === 'flow'"><section class="list-area list-area--with-bottom"><div class="list-toolbar"><div class="list-toolbar__info"><span class="list-toolbar__title">领料流水</span></div></div><div class="list-body"><demo-vxe-grid :data="ppkFlowPagedData" :columns="ppkFlowColumns" max-height="400px"><template #ppk_fl_status="{ row }"><span class="tag" :class="ppkStatusTag(row.flowStatus)">{{ row.flowStatus }}</span></template></demo-vxe-grid><div class="list-pager"><el-pagination v-model:current-page="ppkFlowPage" v-model:page-size="ppkFlowPageSize" :total="ppkFlowData.length" :page-sizes="[10,20,50,100]" layout="prev, pager, next, sizes, jumper, ->, total"><template #total="{ total }">共 {{ total }} 条记录</template></el-pagination></div></div></section></template>
          <!-- 生产领料 · 新增/编辑弹窗 -->
          <el-dialog v-model="ppkFormVisible" class="demo-dialog--biz" :title="ppkFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetPpkForm">
            <el-form ref="ppkFormRef" :model="ppkForm" :rules="ppkFormRules" label-width="140px">
              <el-row :gutter="20">
                <el-col :span="8"><el-form-item label="单号"><span>{{ ppkForm.orderNo || '自动生成' }}</span></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="单据类型" prop="docType"><el-select v-model="ppkForm.docType" style="width:100%"><el-option v-for="t in PPK_DOC_TYPES" :key="t" :label="t" :value="t" /></el-select></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="计划执行日期"><el-date-picker v-model="ppkForm.planExecDate" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item></el-col>
              </el-row>
              <el-row :gutter="20">
                <el-col :span="8"><el-form-item label="领至线边仓编码" prop="lineSideWarehouse"><el-select v-model="ppkForm.lineSideWarehouse" style="width:100%"><el-option v-for="w in PPK_WAREHOUSES" :key="w" :label="w" :value="w" /></el-select></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="关联生产订单"><el-input v-model="ppkForm.relProdOrder" placeholder="选择生产订单" readonly @click="ElMessage.info('选择关联生产订单')"><template #suffix><span class="suffix-btn">选择</span></template></el-input></el-form-item></el-col>
                <el-col :span="8"><el-form-item label="关联BOM编号"><el-input v-model="ppkForm.relBomNo" disabled placeholder="自动带入" /></el-form-item></el-col>
              </el-row>
              <el-row :gutter="20"><el-col :span="8"><el-form-item label="备注"><el-input v-model="ppkForm.remark" placeholder="请输入" /></el-form-item></el-col></el-row>
            </el-form>
            <div class="list-toolbar" style="border-top:none;padding-top:0;"><div class="list-toolbar__actions"><el-button type="primary" @click="onPpkAddLine">选择物料</el-button><el-button type="danger" @click="onPpkBatchDeleteLines">批量删除</el-button></div></div>
            <div class="list-body" style="padding:0 0 8px;"><demo-vxe-grid :data="ppkForm.detailLines" :columns="ppkDetailColumns" :selected-ids="ppkLineSelectedIds" @update:selected-ids="ppkLineSelectedIds = $event" max-height="320px"><template #ppk_dl_qty="{ row }"><el-input-number v-model="row.planQty" :min="0.01" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number></template><template #pk_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>
            <template #footer><el-button @click="ppkFormVisible = false">取消</el-button><el-button type="primary" @click="onPpkFormSave">确认</el-button></template>
          </el-dialog>
          <!-- 生产领料 · 详情弹窗 -->
          <el-dialog v-model="ppkDetailVisible" class="demo-dialog--biz" title="详情" width="min(96vw,1100px)" top="4vh" align-center destroy-on-close append-to-body>
            <template v-if="ppkDetailRow"><el-descriptions :column="3" border><el-descriptions-item label="单号">{{ ppkDetailRow.orderNo }}</el-descriptions-item><el-descriptions-item label="单据状态"><span class="tag" :class="ppkStatusTag(ppkDetailRow.docStatus)">{{ ppkDetailRow.docStatus }}</span></el-descriptions-item><el-descriptions-item label="单据类型">{{ ppkDetailRow.docType }}</el-descriptions-item><el-descriptions-item label="计划执行日期">{{ ppkDetailRow.planExecDate || '—' }}</el-descriptions-item><el-descriptions-item label="领至线边仓编码">{{ ppkDetailRow.lineSideWarehouse || '—' }}</el-descriptions-item><el-descriptions-item label="关联生产订单">{{ ppkDetailRow.relProdOrder || '—' }}</el-descriptions-item><el-descriptions-item label="关联BOM编号">{{ ppkDetailRow.relBomNo || '—' }}</el-descriptions-item><el-descriptions-item label="备注" :span="2">{{ ppkDetailRow.remark || '—' }}</el-descriptions-item></el-descriptions>
            <div class="list-body" style="padding:0;margin-top:12px;"><demo-vxe-grid :data="ppkDetailRow.detailLines || []" :columns="ppkDetailReadonlyColumns" max-height="280px"><template #pk_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template><template #ppk_dr_status="{ row }"><span class="tag tag-gr">{{ row.lineStatus || '待执行' }}</span></template></demo-vxe-grid></div></template>
            <template #footer><el-button @click="ppkDetailVisible = false">关闭</el-button></template>
          </el-dialog>
        </div>
'''

if insert_marker in content:
    content = content.replace(insert_marker, templates_and_js + '\n' + insert_marker)
    print("✓ Page-panel templates inserted")
else:
    print("✗ Template insertion marker not found")

# ═══════════════════════════════════════════════════════════════════════════
# 13. JS code for all 6 modules
# ═══════════════════════════════════════════════════════════════════════════

# Insert point: right before the purchasereceipt JS section
js_insert_marker = '\n    // ========== 采购入库 (purchasereceipt) =========='

js_code = r'''

    // ========== 空包材入厂 (emptyinbound) ==========
    const EIB_ORDER_STATUSES = ['待执行', '执行中', '已完成', '已关闭'];
    const EIB_FLOW_STATUSES = ['执行中', '已完成', '已关闭'];
    const EIB_DOC_TYPES = ['返回客供', '采购入库', '调拨入库'];
    const EIB_ORDER_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'eib_status' } },
      { field: 'orderNo', title: '入厂单号', width: 140, fixed: 'left' },
      { field: 'docType', title: '单据类型', width: 120 },
      { field: 'partnerType', title: '往来对象类型', width: 120, slots: { default: 'dash' } },
      { field: 'partnerName', title: '往来对象名称', width: 180, slots: { default: 'dash' } },
      { field: 'warehouseCode', title: '入库仓库编码', width: 130, slots: { default: 'dash' } },
      { field: 'locationCode', title: '入库库位编码', width: 130, slots: { default: 'dash' } },
      { field: 'outerPackNo', title: '外包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'dash' } },
      { field: 'operateTime', title: '操作时间', width: 170, slots: { default: 'dash' } },
      { field: 'operateUser', title: '操作人', width: 120, slots: { default: 'dash' } },
      { title: '操作', width: 100, fixed: 'right', slots: { default: 'eib_actions' } },
    ];
    const eibOrderColumns = EIB_ORDER_COLUMNS;
    const EIB_FLOW_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'flowStatus', title: '流水状态', width: 100, slots: { default: 'eib_fl_status' } },
      { field: 'currentProcess', title: '当前工序', width: 120, slots: { default: 'dash' } },
      { field: 'checkResult', title: '检查结果', width: 100, slots: { default: 'dash' } },
      { field: 'archiveSource', title: '档案来源', width: 100, slots: { default: 'dash' } },
      { field: 'barcode', title: '条码号', width: 170 },
      { field: 'packNo', title: '包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'totalQty', title: '总数量', width: 100 },
      { field: 'unit', title: '库存单位', width: 100 },
      { title: '操作', width: 100, fixed: 'right', slots: { default: 'eib_fl_actions' } },
    ];
    const eibFlowColumns = EIB_FLOW_COLUMNS;
    const SEED_EIB_ORDERS = [
      { id: 'eib-001', orderNo: '000001', docStatus: '已完成', docType: '返回客供', partnerType: '客户', partnerName: '深圳华强电子', warehouseCode: 'WH-A01', locationCode: 'A01-001', outerPackNo: '', remark: '', operateTime: '2024-01-10 10:00:00', operateUser: '张伟', createdAt: '2024-01-10 10:00:00' },
      { id: 'eib-002', orderNo: '000002', docStatus: '执行中', docType: '采购入库', partnerType: '供应商', partnerName: '广州联合包装', warehouseCode: 'WH-B02', locationCode: 'B02-001', outerPackNo: 'OW-001', remark: '加急', operateTime: '2024-01-11 14:00:00', operateUser: '李丽', createdAt: '2024-01-11 14:00:00' },
      { id: 'eib-003', orderNo: '000003', docStatus: '待执行', docType: '调拨入库', partnerType: '供应商', partnerName: '上海精密机械', warehouseCode: 'WH-C03', locationCode: 'C03-001', outerPackNo: '', remark: '', operateTime: '', operateUser: '', createdAt: '2024-01-12 08:00:00' },
      { id: 'eib-004', orderNo: '000004', docStatus: '已关闭', docType: '返回客供', partnerType: '客户', partnerName: '东莞恒达', warehouseCode: 'WH-D04', locationCode: 'D04-001', outerPackNo: 'OW-002', remark: '关闭', operateTime: '2024-01-13 16:00:00', operateUser: '王强', createdAt: '2024-01-13 16:00:00' },
      { id: 'eib-005', orderNo: '000005', docStatus: '待执行', docType: '采购入库', partnerType: '供应商', partnerName: '深圳华强电子', warehouseCode: 'WH-A01', locationCode: 'A01-002', outerPackNo: '', remark: '', operateTime: '', operateUser: '', createdAt: '2024-01-14 09:00:00' },
    ];
    const SEED_EIB_FLOW = [
      { id: 'eibfl-001', flowStatus: '已完成', currentProcess: '入库上架', checkResult: '合格', archiveSource: '桶装', barcode: 'TM20240001', packNo: 'PK-001', totalQty: 10, unit: '件', createdAt: '2024-01-10 10:30:00' },
      { id: 'eibfl-002', flowStatus: '执行中', currentProcess: '质量检验', checkResult: '—', archiveSource: '槽车', barcode: 'TM20240002', packNo: 'PK-002', totalQty: 5, unit: '件', createdAt: '2024-01-11 14:30:00' },
      { id: 'eibfl-003', flowStatus: '已关闭', flowStatus: '已关闭', currentProcess: '', checkResult: '', archiveSource: '', barcode: 'TM20240003', packNo: 'PK-003', totalQty: 3, unit: '件', createdAt: '2024-01-13 17:00:00' },
      { id: 'eibfl-004', flowStatus: '执行中', currentProcess: '入库扫描', checkResult: '—', archiveSource: '储罐', barcode: 'TM20240004', packNo: 'PK-004', totalQty: 8, unit: '件', createdAt: '2024-01-14 10:00:00' },
      { id: 'eibfl-005', flowStatus: '已完成', currentProcess: '入库完成', checkResult: '合格', archiveSource: '不锈钢瓶', barcode: 'TM20240005', packNo: 'PK-005', totalQty: 12, unit: '件', createdAt: '2024-01-14 11:00:00' },
    ];
    const eibData = usePersistedRef('emptyInboundOrders', SEED_EIB_ORDERS);
    const eibFlowData = usePersistedRef('emptyInboundFlows', SEED_EIB_FLOW);
    const eibActiveTab = ref('order');
    const eibOrderQuery = reactive({ orderNo: '', docStatus: '', docType: '', partnerType: '', partnerName: '' });
    const eibOrderQueryExpanded = ref(false);
    const eibSelectedIds = ref([]);
    const eibPage = ref(1);
    const eibPageSize = ref(10);
    const eibFiltered = computed(() => eibData.value.filter(r => {
      if (eibOrderQuery.orderNo && !(r.orderNo||'').includes(eibOrderQuery.orderNo.trim())) return false;
      if (eibOrderQuery.docStatus && r.docStatus !== eibOrderQuery.docStatus) return false;
      if (eibOrderQuery.docType && r.docType !== eibOrderQuery.docType) return false;
      if (eibOrderQuery.partnerType && r.partnerType !== eibOrderQuery.partnerType) return false;
      if (eibOrderQuery.partnerName && !(r.partnerName||'').includes(eibOrderQuery.partnerName.trim())) return false;
      return true;
    }).sort((a,b)=>(b.createdAt||'').localeCompare(a.createdAt||'')));
    const eibPagedData = computed(()=>eibFiltered.value.slice((eibPage.value-1)*eibPageSize.value,(eibPage.value-1)*eibPageSize.value+eibPageSize.value));
    const eibFlowQuery = reactive({ flowStatus: '', barcode: '', packNo: '' });
    const eibFlowSelectedIds = ref([]);
    const eibFlowPage = ref(1);
    const eibFlowPageSize = ref(10);
    const eibFlowFiltered = computed(()=>eibFlowData.value.filter(r=>{
      if(eibFlowQuery.flowStatus&&r.flowStatus!==eibFlowQuery.flowStatus)return false;
      if(eibFlowQuery.barcode&&!(r.barcode||'').includes(eibFlowQuery.barcode.trim()))return false;
      if(eibFlowQuery.packNo&&!(r.packNo||'').includes(eibFlowQuery.packNo.trim()))return false;
      return true;
    }).sort((a,b)=>(b.createdAt||'').localeCompare(a.createdAt||'')));
    const eibFlowPagedData = computed(()=>eibFlowFiltered.value.slice((eibFlowPage.value-1)*eibFlowPageSize.value,(eibFlowPage.value-1)*eibFlowPageSize.value+eibFlowPageSize.value));
    function eibStatusTag(s){return{待执行:'tag-gr',执行中:'tag-o',已完成:'tag-g',已关闭:'tag-w'}[s]||'tag-gr';}
    function eibCanEdit(r){return r&&r.docStatus==='待执行';}
    function onEibOrderQuery(){eibPage.value=1;}
    function onEibOrderResetQuery(){Object.assign(eibOrderQuery,{orderNo:'',docStatus:'',docType:'',partnerType:'',partnerName:''});eibOrderQueryExpanded.value=false;eibPage.value=1;}
    function onEibOrderExport(){ElMessage.success('导出任务已创建');}
    function onEibOrderBatchDelete(){if(!eibSelectedIds.value.length){ElMessage.warning('请先勾选数据');return;}const inv=eibFiltered.value.filter(r=>eibSelectedIds.value.includes(r.id)&&r.docStatus!=='待执行');if(inv.length){ElMessage.warning('仅待执行状态的单据可删除');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{eibData.value=eibData.value.filter(r=>!eibSelectedIds.value.includes(r.id));eibSelectedIds.value=[];ElMessage.success('删除成功');}).catch(()=>{});}
    function onEibOrderAdd(){eibFormMode.value='add';Object.assign(eibForm,{orderNo:'',partnerType:'客户',partnerName:'',docType:'返回客供',remark:''});eibFormVisible.value=true;}
    function onEibOrderEdit(row){eibFormMode.value='edit';Object.assign(eibForm,{orderNo:row.orderNo,partnerType:row.partnerType,partnerName:row.partnerName,docType:row.docType,remark:row.remark||''});eibFormVisible.value=true;}
    const eibFormMode=ref('add');const eibFormVisible=ref(false);const eibFormRef=ref(null);
    const eibForm=reactive({orderNo:'',partnerType:'客户',partnerName:'',docType:'返回客供',remark:''});
    const eibFormRules={orderNo:[{required:true,message:'请输入入厂单号'}],partnerType:[{required:true}],partnerName:[{required:true}],docType:[{required:true}]};
    function onEibFormSave(){eibFormRef.value&&eibFormRef.value.validate(v=>{if(!v)return;if(eibFormMode.value==='add'){const id='eib-'+Date.now();eibData.value.unshift({id,orderNo:eibForm.orderNo,docStatus:'待执行',docType:eibForm.docType,partnerType:eibForm.partnerType,partnerName:eibForm.partnerName,warehouseCode:'',locationCode:'',outerPackNo:'',remark:eibForm.remark,operateTime:'',operateUser:'',createdAt:new Date().toISOString().slice(0,19).replace('T',' ')});}else{const idx=eibData.value.findIndex(o=>o.orderNo===eibForm.orderNo);if(idx>=0)eibData.value[idx]={...eibData.value[idx],partnerType:eibForm.partnerType,partnerName:eibForm.partnerName,docType:eibForm.docType,remark:eibForm.remark};}eibFormVisible.value=false;ElMessage.success('保存成功');});}
    function resetEibForm(){Object.assign(eibForm,{orderNo:'',partnerType:'客户',partnerName:'',docType:'返回客供',remark:''});}
    function onEibFlowQuery(){eibFlowPage.value=1;}
    function onEibFlowResetQuery(){Object.assign(eibFlowQuery,{flowStatus:'',barcode:'',packNo:''});eibFlowPage.value=1;}

    // ========== 空包材退回 (emptyreturn) ==========
    const ERT_STATUSES = ['待执行', '执行中', '已完成'];
    const ERT_DOC_TYPES = ['退回申请'];
    const ERT_ARCHIVE_TYPES = ['桶装', '槽车', '储罐', '不锈钢瓶', '气瓶'];
    const ERT_PACK_TYPES = {桶装:['标准钢桶','锥形钢桶'],槽车:['高压槽车','低温槽车'],储罐:['立式储罐','卧式储罐'],不锈钢瓶:['标准瓶','定制瓶'],气瓶:['高压气瓶','低压气瓶']};
    const ertPackTypeOptions = (at) => ERT_PACK_TYPES[at] || [];
    const ERT_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'ert_status' } },
      { field: 'orderNo', title: '申请单号', width: 160, fixed: 'left' },
      { field: 'docType', title: '单据类型', width: 120 },
      { field: 'planDate', title: '计划日期', width: 130, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'dash' } },
      { field: 'createdAt', title: '制单时间', width: 170, slots: { default: 'dash' } },
      { field: 'creator', title: '制单人', width: 120, slots: { default: 'dash' } },
      { title: '操作', width: 140, fixed: 'right', slots: { default: 'ert_actions' } },
    ];
    const ertColumns = ERT_COLUMNS;
    const ERT_DETAIL_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'lineStatus', title: '行状态', width: 90, slots: { default: 'ert_dl_dash' } },
      { field: 'archiveType', title: '档案类型', width: 120, slots: { default: 'ert_dl_archive' } },
      { field: 'fillMedium', title: '充装介质', width: 120, slots: { default: 'ert_dl_dash' } },
      { field: 'packType', title: '钢包材类型', width: 140, slots: { default: 'ert_dl_pack_type' } },
      { field: 'volume', title: '容积', width: 100, slots: { default: 'ert_dl_dash' } },
      { field: 'valveModel', title: '阀门型号', width: 120, slots: { default: 'ert_dl_dash' } },
      { field: 'planPieces', title: '计划件数', width: 110, slots: { default: 'ert_dl_pieces' } },
      { field: 'completedPieces', title: '已完成件数', width: 110, slots: { default: 'ert_dl_dash' } },
      { field: 'pendingPieces', title: '未完成件数', width: 110, slots: { default: 'ert_dl_dash' } },
    ];
    const ertDetailColumns = ERT_DETAIL_COLUMNS;
    const ERT_DETAIL_READONLY_COLUMNS = ERT_DETAIL_COLUMNS.map(c=>({...c,slots: c.field==='archiveType'?undefined:c.slots?.default==='ert_dl_archive'?undefined:c.slots?.default==='ert_dl_pack_type'?undefined:c.slots?.default==='ert_dl_pieces'?undefined:c.slots?.default==='ert_dl_dash'?{default:'dash'}:c.slots}));
    const ertDetailReadonlyColumns = ERT_DETAIL_READONLY_COLUMNS;
    const ERT_FLOW_DETAIL_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'flowStatus', title: '流水状态', width: 100 },
      { field: 'currentProcess', title: '当前工序', width: 120, slots: { default: 'dash' } },
      { field: 'checkResult', title: '检查结果', width: 100, slots: { default: 'dash' } },
      { field: 'archiveType', title: '档案类型', width: 100, slots: { default: 'dash' } },
      { field: 'barcode', title: '条码号', width: 170 },
      { field: 'packNo', title: '包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'inWarehouseCode', title: '入库仓库编码', width: 130, slots: { default: 'dash' } },
      { field: 'inLocationCode', title: '入库库位编码', width: 130, slots: { default: 'dash' } },
      { field: 'outLineSideCode', title: '出库线边仓编码', width: 140, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 120, slots: { default: 'dash' } },
      { field: 'inboundNo', title: '入库单号', width: 160, slots: { default: 'dash' } },
      { field: 'orderNo', title: '申请单号', width: 160, slots: { default: 'dash' } },
      { field: 'docType', title: '单据类型', width: 120, slots: { default: 'dash' } },
      { field: 'operateTime', title: '操作时间', width: 170, slots: { default: 'dash' } },
      { field: 'operateUser', title: '操作人', width: 120, slots: { default: 'dash' } },
    ];
    const ertFlowDetailColumns = ERT_FLOW_DETAIL_COLUMNS;
    const SEED_ERT = [
      { id:'ert-001',orderNo:'RT20240001',docStatus:'已完成',docType:'退回申请',planDate:'2024-01-10',remark:'',createdAt:'2024-01-10 09:00:00',creator:'张伟',detailLines:[{id:'ertl-1',lineStatus:'已完成',archiveType:'桶装',fillMedium:'氮气',packType:'标准钢桶',volume:'200L',valveModel:'V-001',planPieces:5,completedPieces:5,pendingPieces:0},{id:'ertl-2',lineStatus:'已完成',archiveType:'槽车',fillMedium:'液氧',packType:'高压槽车',volume:'20m³',valveModel:'',planPieces:2,completedPieces:2,pendingPieces:0}],flowLines:[{flowStatus:'已完成',currentProcess:'入库上架',checkResult:'正常',archiveType:'桶装',barcode:'TM0001',packNo:'PK-001',inWarehouseCode:'WH-A01',inLocationCode:'A01-001',inboundNo:'CRK-2024-001',orderNo:'RT20240001',docType:'退回申请',operateTime:'2024-01-10 10:00:00',operateUser:'张伟'}]},
      { id:'ert-002',orderNo:'RT20240002',docStatus:'执行中',docType:'退回申请',planDate:'2024-01-12',remark:'紧急退回',createdAt:'2024-01-12 14:00:00',creator:'李丽',detailLines:[{id:'ertl-3',lineStatus:'执行中',archiveType:'气瓶',fillMedium:'氢气',packType:'高压气瓶',volume:'50L',valveModel:'V-003',planPieces:10,completedPieces:4,pendingPieces:6}],flowLines:[{flowStatus:'执行中',currentProcess:'质量检验',checkResult:'正常',archiveType:'气瓶',barcode:'TM0002',packNo:'PK-002',inWarehouseCode:'WH-B02',inLocationCode:'B02-001',inboundNo:'CRK-2024-002',orderNo:'RT20240002',docType:'退回申请',operateTime:'2024-01-12 15:00:00',operateUser:'李丽'}]},
      { id:'ert-003',orderNo:'RT20240003',docStatus:'待执行',docType:'退回申请',planDate:'2024-01-15',remark:'',createdAt:'2024-01-15 08:00:00',creator:'王强',detailLines:[{id:'ertl-4',lineStatus:'待执行',archiveType:'储罐',fillMedium:'液氮',packType:'立式储罐',volume:'30m³',valveModel:'',planPieces:1,completedPieces:0,pendingPieces:1}],flowLines:[]},
      { id:'ert-004',orderNo:'RT20240004',docStatus:'待执行',docType:'退回申请',planDate:'2024-01-18',remark:'',createdAt:'2024-01-18 10:00:00',creator:'张伟',detailLines:[{id:'ertl-5',lineStatus:'待执行',archiveType:'不锈钢瓶',fillMedium:'氩气',packType:'标准瓶',volume:'40L',valveModel:'V-002',planPieces:8,completedPieces:0,pendingPieces:8}],flowLines:[]},
      { id:'ert-005',orderNo:'RT20240005',docStatus:'已完成',docType:'退回申请',planDate:'2024-01-20',remark:'整理退回',createdAt:'2024-01-20 16:00:00',creator:'李丽',detailLines:[{id:'ertl-6',lineStatus:'已完成',archiveType:'桶装',fillMedium:'二氧化碳',packType:'锥形钢桶',volume:'100L',valveModel:'V-001',planPieces:3,completedPieces:3,pendingPieces:0}],flowLines:[{flowStatus:'已完成',currentProcess:'入库完成',checkResult:'正常',archiveType:'桶装',barcode:'TM0003',packNo:'PK-003',inWarehouseCode:'WH-C03',inLocationCode:'C03-001',inboundNo:'CRK-2024-003',orderNo:'RT20240005',docType:'退回申请',operateTime:'2024-01-20 17:00:00',operateUser:'李丽'}]},
    ];
    const ertData = usePersistedRef('emptyReturnOrders', SEED_ERT);
    const ertQuery = reactive({ orderNo: '', docStatus: '', docType: '', planDate: '', creator: '' });
    const ertQueryExpanded = ref(false);
    const ertSelectedIds = ref([]);
    const ertPage = ref(1);
    const ertPageSize = ref(10);
    const ertFiltered = computed(() => ertData.value.filter(r => {
      if (ertQuery.orderNo && !(r.orderNo||'').includes(ertQuery.orderNo.trim())) return false;
      if (ertQuery.docStatus && r.docStatus !== ertQuery.docStatus) return false;
      if (ertQuery.docType && r.docType !== ertQuery.docType) return false;
      if (ertQuery.planDate && r.planDate !== ertQuery.planDate) return false;
      if (ertQuery.creator && !(r.creator||'').includes(ertQuery.creator.trim())) return false;
      return true;
    }).sort((a,b) => (b.createdAt||'').localeCompare(a.createdAt||'')));
    const ertPagedData = computed(() => ertFiltered.value.slice((ertPage.value-1)*ertPageSize.value,(ertPage.value-1)*ertPageSize.value+ertPageSize.value));
    function ertStatusTag(s) { return { 待执行: 'tag-gr', 执行中: 'tag-o', 已完成: 'tag-g' }[s] || 'tag-gr'; }
    function ertCanEdit(r) { return r && r.docStatus === '待执行'; }
    function onErtQuery() { ertPage.value = 1; }
    function onErtResetQuery() { Object.assign(ertQuery, { orderNo: '', docStatus: '', docType: '', planDate: '', creator: '' }); ertQueryExpanded.value = false; ertPage.value = 1; }
    function onErtBatchDelete() { if (!ertSelectedIds.value.length) { ElMessage.warning('请先勾选数据'); return; } const inv = ertFiltered.value.filter(r => ertSelectedIds.value.includes(r.id) && r.docStatus !== '待执行'); if (inv.length) { ElMessage.warning('仅待执行状态的单据可删除'); return; } ElMessageBox.confirm('确认是否删除', '提示', { confirmButtonText: '删除', cancelButtonText: '取消', type: 'warning' }).then(() => { ertData.value = ertData.value.filter(r => !ertSelectedIds.value.includes(r.id)); ertSelectedIds.value = []; ElMessage.success('删除成功'); }).catch(() => {}); }
    function onErtDetail(row) { ertDetailRow.value = JSON.parse(JSON.stringify(row)); ertDetailVisible.value = true; }
    const ertFormMode = ref('add');
    const ertFormVisible = ref(false);
    const ertFormRef = ref(null);
    const ertForm = reactive({ docType: '退回申请', orderNo: '', planDate: '', remark: '', detailLines: [] });
    const ertFormRules = { orderNo: [{ required: true, message: '请输入申请单号' }] };
    const ertLineSelectedIds = ref([]);
    const ertDetailVisible = ref(false);
    const ertDetailRow = ref(null);
    function buildErtEmptyLine() { return { id: 'ertl-' + Date.now(), lineStatus: '待执行', archiveType: '', fillMedium: '', packType: '', volume: '', valveModel: '', planPieces: 1, completedPieces: 0, pendingPieces: 1 }; }
    function ertOnArchiveChange(row) { row.packType = ''; }
    function onErtAdd() { ertFormMode.value = 'add'; ertForm.docType = '退回申请'; ertForm.orderNo = ''; ertForm.planDate = ''; ertForm.remark = ''; ertForm.detailLines = []; ertFormVisible.value = true; }
    function onErtEdit(row) { ertFormMode.value = 'edit'; Object.assign(ertForm, { docType: row.docType, orderNo: row.orderNo, planDate: row.planDate || '', remark: row.remark || '', detailLines: JSON.parse(JSON.stringify(row.detailLines || [])) }); ertFormVisible.value = true; }
    function onErtAddLine() { ertForm.detailLines.push(buildErtEmptyLine()); }
    function onErtBatchDeleteLines() { if (!ertLineSelectedIds.value.length) { ElMessage.warning('请先勾选明细行'); return; } ElMessageBox.confirm('确认是否删除', '提示', { confirmButtonText: '删除', cancelButtonText: '取消', type: 'warning' }).then(() => { ertForm.detailLines = ertForm.detailLines.filter(l => !ertLineSelectedIds.value.includes(l.id)); ertLineSelectedIds.value = []; }).catch(() => {}); }
    function onErtFormSave() { ertFormRef.value && ertFormRef.value.validate(v => { if (!v) return; if (!ertForm.detailLines.length) { ElMessage.warning('请至少添加一行明细'); return; } if (ertFormMode.value === 'add') { ertData.value.unshift({ id: 'ert-' + Date.now(), orderNo: ertForm.orderNo, docStatus: '待执行', docType: ertForm.docType, planDate: ertForm.planDate, remark: ertForm.remark, createdAt: new Date().toISOString().slice(0, 19).replace('T', ' '), creator: '当前用户', detailLines: ertForm.detailLines, flowLines: [] }); } else { const idx = ertData.value.findIndex(o => o.orderNo === ertForm.orderNo); if (idx >= 0) { ertData.value[idx] = { ...ertData.value[idx], planDate: ertForm.planDate, remark: ertForm.remark, detailLines: ertForm.detailLines }; } } ertFormVisible.value = false; ElMessage.success('保存成功'); }); }
    function resetErtForm() { Object.assign(ertForm, { orderNo: '', planDate: '', remark: '', detailLines: [] }); ertLineSelectedIds.value = []; }

    // ========== 空包材领用 (emptyissue) ==========
    const EIS_STATUSES = ['待执行', '执行中', '已完成'];
    const EIS_DOC_TYPES = ['领用申请'];
    const EIS_ARCHIVE_TYPES = ['桶装', '槽车', '储罐', '不锈钢瓶', '气瓶'];
    const EIS_PACK_TYPES = {桶装:['标准钢桶','锥形钢桶'],槽车:['高压槽车','低温槽车'],储罐:['立式储罐','卧式储罐'],不锈钢瓶:['标准瓶','定制瓶'],气瓶:['高压气瓶','低压气瓶']};
    const eisPackTypeOptions = (at) => EIS_PACK_TYPES[at] || [];
    const EIS_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'eis_status' } },
      { field: 'orderNo', title: '申请单号', width: 160, fixed: 'left' },
      { field: 'docType', title: '单据类型', width: 120 },
      { field: 'planDate', title: '计划日期', width: 130, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'dash' } },
      { field: 'createdAt', title: '制单时间', width: 170, slots: { default: 'dash' } },
      { field: 'creator', title: '制单人', width: 120, slots: { default: 'dash' } },
      { title: '操作', width: 140, fixed: 'right', slots: { default: 'eis_actions' } },
    ];
    const eisColumns = EIS_COLUMNS;
    const EIS_DETAIL_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'lineStatus', title: '行状态', width: 90, slots: { default: 'eis_dl_dash' } },
      { field: 'archiveType', title: '档案类型', width: 120, slots: { default: 'eis_dl_archive' } },
      { field: 'fillMedium', title: '充装介质', width: 120, slots: { default: 'eis_dl_dash' } },
      { field: 'packType', title: '包材类型', width: 140, slots: { default: 'eis_dl_pack_type' } },
      { field: 'volume', title: '容积', width: 100, slots: { default: 'eis_dl_dash' } },
      { field: 'valveModel', title: '阀门型号', width: 120, slots: { default: 'eis_dl_dash' } },
      { field: 'planPieces', title: '计划件数', width: 110, slots: { default: 'eis_dl_pieces' } },
      { field: 'completedPieces', title: '已完成件数', width: 110, slots: { default: 'eis_dl_dash' } },
      { field: 'pendingPieces', title: '未完成件数', width: 110, slots: { default: 'eis_dl_dash' } },
    ];
    const eisDetailColumns = EIS_DETAIL_COLUMNS;
    const EIS_DETAIL_RO_COLUMNS = EIS_DETAIL_COLUMNS.map(c=>({...c,slots:['ert_dl_archive','eis_dl_archive','ert_dl_pack_type','eis_dl_pack_type','ert_dl_pieces','eis_dl_pieces','ert_dl_dash','eis_dl_dash'].includes(c.slots?.default)?undefined:c.slots?.default==='eis_dl_dash'?{default:'dash'}:c.slots||undefined}));
    const eisDetailReadonlyColumns = EIS_DETAIL_RO_COLUMNS;
    const EIS_FLOW_DETAIL_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'flowStatus', title: '流水状态', width: 100 },
      { field: 'currentProcess', title: '当前工序', width: 120, slots: { default: 'dash' } },
      { field: 'checkResult', title: '检查结果', width: 100, slots: { default: 'dash' } },
      { field: 'archiveType', title: '档案类型', width: 100, slots: { default: 'dash' } },
      { field: 'barcode', title: '条码号', width: 170 },
      { field: 'packNo', title: '包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'warehouseCode', title: '仓库编码', width: 130, slots: { default: 'dash' } },
      { field: 'locationCode', title: '库位编码', width: 130, slots: { default: 'dash' } },
      { field: 'lineSideCode', title: '线边仓编码', width: 140, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 120, slots: { default: 'dash' } },
      { field: 'outboundNo', title: '出库单号', width: 160, slots: { default: 'dash' } },
      { field: 'orderNo', title: '申请单号', width: 160, slots: { default: 'dash' } },
      { field: 'docType', title: '单据类型', width: 120, slots: { default: 'dash' } },
      { field: 'operateTime', title: '操作时间', width: 170, slots: { default: 'dash' } },
      { field: 'operateUser', title: '操作人', width: 120, slots: { default: 'dash' } },
    ];
    const eisFlowDetailColumns = EIS_FLOW_DETAIL_COLUMNS;
    const SEED_EIS = [
      { id:'eis-001',orderNo:'LY20240001',docStatus:'已完成',docType:'领用申请',planDate:'2024-01-10',remark:'',createdAt:'2024-01-10 09:00:00',creator:'张伟',detailLines:[{id:'eisl-1',lineStatus:'已完成',archiveType:'桶装',fillMedium:'氮气',packType:'标准钢桶',volume:'200L',valveModel:'V-001',planPieces:8,completedPieces:8,pendingPieces:0}],flowLines:[{flowStatus:'已完成',currentProcess:'出库完成',checkResult:'正常',archiveType:'桶装',barcode:'TM-L001',packNo:'PK-L01',warehouseCode:'WH-A01',locationCode:'A01-001',lineSideCode:'LW-B02',outboundNo:'CCK-2024-001',orderNo:'LY20240001',docType:'领用申请',operateTime:'2024-01-10 10:00:00',operateUser:'张伟'}]},
      { id:'eis-002',orderNo:'LY20240002',docStatus:'执行中',docType:'领用申请',planDate:'2024-01-12',remark:'加急',createdAt:'2024-01-12 14:00:00',creator:'李丽',detailLines:[{id:'eisl-2',lineStatus:'执行中',archiveType:'气瓶',fillMedium:'氢气',packType:'高压气瓶',volume:'50L',valveModel:'V-003',planPieces:6,completedPieces:2,pendingPieces:4}],flowLines:[{flowStatus:'执行中',currentProcess:'出库扫描',checkResult:'正常',archiveType:'气瓶',barcode:'TM-L002',packNo:'PK-L02',warehouseCode:'WH-B02',locationCode:'B02-001',lineSideCode:'LW-B02',outboundNo:'CCK-2024-002',orderNo:'LY20240002',docType:'领用申请',operateTime:'2024-01-12 15:00:00',operateUser:'李丽'}]},
      { id:'eis-003',orderNo:'LY20240003',docStatus:'待执行',docType:'领用申请',planDate:'2024-01-15',remark:'',createdAt:'2024-01-15 08:00:00',creator:'王强',detailLines:[{id:'eisl-3',lineStatus:'待执行',archiveType:'储罐',fillMedium:'液氮',packType:'立式储罐',volume:'30m³',valveModel:'',planPieces:1,completedPieces:0,pendingPieces:1}],flowLines:[]},
      { id:'eis-004',orderNo:'LY20240004',docStatus:'待执行',docType:'领用申请',planDate:'2024-01-18',remark:'',createdAt:'2024-01-18 10:00:00',creator:'张伟',detailLines:[{id:'eisl-4',lineStatus:'待执行',archiveType:'不锈钢瓶',fillMedium:'氩气',packType:'标准瓶',volume:'40L',valveModel:'V-002',planPieces:4,completedPieces:0,pendingPieces:4}],flowLines:[]},
      { id:'eis-005',orderNo:'LY20240005',docStatus:'已完成',docType:'领用申请',planDate:'2024-01-20',remark:'生产领用',createdAt:'2024-01-20 16:00:00',creator:'李丽',detailLines:[{id:'eisl-5',lineStatus:'已完成',archiveType:'槽车',fillMedium:'液氧',packType:'低温槽车',volume:'20m³',valveModel:'',planPieces:2,completedPieces:2,pendingPieces:0}],flowLines:[{flowStatus:'已完成',currentProcess:'出库完成',checkResult:'正常',archiveType:'槽车',barcode:'TM-L003',packNo:'PK-L03',warehouseCode:'WH-C03',locationCode:'C03-001',lineSideCode:'LW-D04',outboundNo:'CCK-2024-003',orderNo:'LY20240005',docType:'领用申请',operateTime:'2024-01-20 17:00:00',operateUser:'李丽'}]},
    ];
    const eisData = usePersistedRef('emptyIssueOrders', SEED_EIS);
    const eisQuery = reactive({ orderNo: '', docStatus: '', docType: '', planDate: '' });
    const eisQueryExpanded = ref(false);
    const eisSelectedIds = ref([]);
    const eisPage = ref(1);
    const eisPageSize = ref(10);
    const eisFiltered = computed(() => eisData.value.filter(r => { if(eisQuery.orderNo&&!(r.orderNo||'').includes(eisQuery.orderNo.trim()))return false; if(eisQuery.docStatus&&r.docStatus!==eisQuery.docStatus)return false; if(eisQuery.docType&&r.docType!==eisQuery.docType)return false; if(eisQuery.planDate&&r.planDate!==eisQuery.planDate)return false; return true; }).sort((a,b)=>(b.createdAt||'').localeCompare(a.createdAt||'')));
    const eisPagedData = computed(()=>eisFiltered.value.slice((eisPage.value-1)*eisPageSize.value,(eisPage.value-1)*eisPageSize.value+eisPageSize.value));
    function eisStatusTag(s){return{待执行:'tag-gr',执行中:'tag-o',已完成:'tag-g'}[s]||'tag-gr';}
    function eisCanEdit(r){return r&&r.docStatus==='待执行';}
    function onEisQuery(){eisPage.value=1;}
    function onEisResetQuery(){Object.assign(eisQuery,{orderNo:'',docStatus:'',docType:'',planDate:''});eisQueryExpanded.value=false;eisPage.value=1;}
    function onEisBatchDelete(){if(!eisSelectedIds.value.length){ElMessage.warning('请先勾选数据');return;}const inv=eisFiltered.value.filter(r=>eisSelectedIds.value.includes(r.id)&&r.docStatus!=='待执行');if(inv.length){ElMessage.warning('仅待执行状态的单据可删除');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{eisData.value=eisData.value.filter(r=>!eisSelectedIds.value.includes(r.id));eisSelectedIds.value=[];ElMessage.success('删除成功');}).catch(()=>{});}
    function onEisDetail(row){eisDetailRow.value=JSON.parse(JSON.stringify(row));eisDetailVisible.value=true;}
    const eisFormMode=ref('add');const eisFormVisible=ref(false);const eisFormRef=ref(null);
    const eisForm=reactive({docType:'领用申请',orderNo:'',planDate:'',detailLines:[]});
    const eisFormRules={orderNo:[{required:true,message:'请输入申请单号'}]};
    const eisLineSelectedIds=ref([]);const eisDetailVisible=ref(false);const eisDetailRow=ref(null);
    function buildEisEmptyLine(){return{id:'eisl-'+Date.now(),lineStatus:'待执行',archiveType:'',fillMedium:'',packType:'',volume:'',valveModel:'',planPieces:1,completedPieces:0,pendingPieces:1};}
    function eisOnArchiveChange(row){row.packType='';}
    function onEisAdd(){eisFormMode.value='add';eisForm.docType='领用申请';eisForm.orderNo='';eisForm.planDate='';eisForm.detailLines=[];eisFormVisible.value=true;}
    function onEisEdit(row){eisFormMode.value='edit';Object.assign(eisForm,{docType:row.docType,orderNo:row.orderNo,planDate:row.planDate||'',detailLines:JSON.parse(JSON.stringify(row.detailLines||[]))});eisFormVisible.value=true;}
    function onEisAddLine(){eisForm.detailLines.push(buildEisEmptyLine());}
    function onEisBatchDeleteLines(){if(!eisLineSelectedIds.value.length){ElMessage.warning('请先勾选明细行');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{eisForm.detailLines=eisForm.detailLines.filter(l=>!eisLineSelectedIds.value.includes(l.id));eisLineSelectedIds.value=[];}).catch(()=>{});}
    function onEisFormSave(){eisFormRef.value&&eisFormRef.value.validate(v=>{if(!v)return;if(!eisForm.detailLines.length){ElMessage.warning('请至少添加一行明细');return;}if(eisFormMode.value==='add'){eisData.value.unshift({id:'eis-'+Date.now(),orderNo:eisForm.orderNo,docStatus:'待执行',docType:eisForm.docType,planDate:eisForm.planDate,remark:'',createdAt:new Date().toISOString().slice(0,19).replace('T',' '),creator:'当前用户',detailLines:eisForm.detailLines,flowLines:[]});}else{const idx=eisData.value.findIndex(o=>o.orderNo===eisForm.orderNo);if(idx>=0){eisData.value[idx]={...eisData.value[idx],planDate:eisForm.planDate,detailLines:eisForm.detailLines};}}eisFormVisible.value=false;ElMessage.success('保存成功');});}
    function resetEisForm(){Object.assign(eisForm,{orderNo:'',planDate:'',detailLines:[]});eisLineSelectedIds.value=[];}

    // ========== 生产入库 (productioninbound) ==========
    const PIB_STATUSES = ['待执行', '执行中', '已完成', '已关闭'];
    const PIB_DOC_TYPES = ['生产入库', '充装入库'];
    const PIB_ORDER_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'pib_status' } },
      { field: 'orderNo', title: '单号', width: 170, fixed: 'left' },
      { field: 'docType', title: '单据类型', width: 120 },
      { field: 'planExecDate', title: '计划执行日期', width: 140, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 220, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'dash' } },
      { title: '操作', width: 140, fixed: 'right', slots: { default: 'pib_actions' } },
    ];
    const pibOrderColumns = PIB_ORDER_COLUMNS;
    const PIB_INBOUND_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'docStatus', title: '单据状态', width: 100 },
      { field: 'orderNo', title: '出/入库单号', width: 170 },
      { field: 'refOrderNo', title: '关联通知/申请单号', width: 180, slots: { default: 'dash' } },
      { field: 'docType', title: '单据类型', width: 120, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'completedPieces', title: '已完成件数', width: 110, slots: { default: 'dash' } },
      { field: 'completedQty', title: '已完成数量', width: 110, slots: { default: 'dash' } },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'dash' } },
      { field: 'operateTime', title: '操作时间', width: 170, slots: { default: 'dash' } },
      { field: 'operateUser', title: '操作人', width: 120, slots: { default: 'dash' } },
      { field: 'relProdOrder', title: '关联生产订单', width: 170, slots: { default: 'dash' } },
    ];
    const pibInboundColumns = PIB_INBOUND_COLUMNS;
    const PIB_FLOW_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'orderNo', title: '入库单号', width: 170 },
      { field: 'flowStatus', title: '流水状态', width: 100, slots: { default: 'pib_fl_status' } },
      { field: 'currentProcess', title: '当前工序', width: 120, slots: { default: 'dash' } },
      { field: 'checkResult', title: '检查结果', width: 100, slots: { default: 'dash' } },
      { field: 'archiveType', title: '档案类型', width: 100, slots: { default: 'dash' } },
      { field: 'barcode', title: '条码号', width: 170 },
      { field: 'packNo', title: '包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'batchNo', title: '物料批号', width: 140, slots: { default: 'dash' } },
      { field: 'totalQty', title: '总数量', width: 100 },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'dash' } },
    ];
    const pibFlowColumns = PIB_FLOW_COLUMNS;
    const PIB_DETAIL_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'unit', title: '库存单位', width: 100, slots: { default: 'pib_dl_dash' } },
      { field: 'manageMethod', title: '管理方式', width: 100, slots: { default: 'pib_dl_dash' } },
      { field: 'planPieces', title: '计划件数', width: 110, slots: { default: 'pib_dl_dash' } },
      { field: 'planQty', title: '计划数量', width: 110, slots: { default: 'pib_dl_qty' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'pib_dl_dash' } },
      { field: 'lineStatus', title: '行状态', width: 90, slots: { default: 'pib_dl_dash' } },
    ];
    const pibDetailColumns = PIB_DETAIL_COLUMNS;
    const PIB_DETAIL_RO_COLUMNS = PIB_DETAIL_COLUMNS.map(c=>(c.field==='id'?null:c.slots?.default==='pib_dl_qty'?{...c,slots:{default:'dash'}}:{...c,slots:c.slots?.default==='pib_dl_dash'?{default:'dash'}:c.slots||undefined})).filter(Boolean);
    const pibDetailReadonlyColumns = PIB_DETAIL_RO_COLUMNS;
    const SEED_PIB = [
      { id:'pib-001',orderNo:'SCRK20240001',docStatus:'已完成',docType:'生产入库',planExecDate:'2024-01-10',orderType:'生产订单',orderLinkNo:'SC20240001',remark:'',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',createdAt:'2024-01-10 09:00:00',detailLines:[{id:'pibl-1',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',unit:'kg',manageMethod:'条码',planPieces:10,planQty:500,remark:'',lineStatus:'已完成'}]},
      { id:'pib-002',orderNo:'SCRK20240002',docStatus:'执行中',docType:'充装入库',planExecDate:'2024-01-12',orderType:'充装订单',orderLinkNo:'CZ20240001',remark:'加急',materialInfo:'MAT-003/润滑油/工业级/耗材',createdAt:'2024-01-12 14:00:00',detailLines:[{id:'pibl-2',materialInfo:'MAT-003/润滑油/工业级/耗材',unit:'L',manageMethod:'条码',planPieces:5,planQty:100,remark:'',lineStatus:'执行中'}]},
      { id:'pib-003',orderNo:'SCRK20240003',docStatus:'待执行',docType:'生产入库',planExecDate:'2024-01-15',orderType:'生产订单',orderLinkNo:'',remark:'',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',createdAt:'2024-01-15 08:00:00',detailLines:[{id:'pibl-3',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',unit:'卷',manageMethod:'计数',planPieces:null,planQty:300,remark:'',lineStatus:'待执行'}]},
      { id:'pib-004',orderNo:'SCRK20240004',docStatus:'已关闭',docType:'生产入库',planExecDate:'2024-01-18',orderType:'生产订单',orderLinkNo:'SC20240002',remark:'关闭',materialInfo:'MAT-005/氮气/99.99%/气体',createdAt:'2024-01-18 10:00:00',detailLines:[{id:'pibl-4',materialInfo:'MAT-005/氮气/99.99%/气体',unit:'m³',manageMethod:'条码',planPieces:2,planQty:1000,remark:'',lineStatus:'已关闭'}]},
      { id:'pib-005',orderNo:'SCRK20240005',docStatus:'待执行',docType:'充装入库',planExecDate:'2024-01-20',orderType:'充装订单',orderLinkNo:'',remark:'',materialInfo:'MAT-004/酒精/99.5%/化学品',createdAt:'2024-01-20 09:00:00',detailLines:[{id:'pibl-5',materialInfo:'MAT-004/酒精/99.5%/化学品',unit:'L',manageMethod:'条码',planPieces:3,planQty:80,remark:'',lineStatus:'待执行'}]},
    ];
    const SEED_PIB_INBOUND = [
      { id:'pibi-001',orderNo:'CRK-2024-101',refOrderNo:'SCRK20240001',docStatus:'已完成',docType:'生产入库',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',completedPieces:10,completedQty:500,unit:'kg',remark:'',operateTime:'2024-01-10 10:00:00',operateUser:'张伟',relProdOrder:'SC20240001',createdAt:'2024-01-10 10:00:00' },
      { id:'pibi-002',orderNo:'CRK-2024-102',refOrderNo:'SCRK20240002',docStatus:'执行中',docType:'充装入库',materialInfo:'MAT-003/润滑油/工业级/耗材',completedPieces:3,completedQty:60,unit:'L',remark:'',operateTime:'2024-01-12 15:00:00',operateUser:'李丽',relProdOrder:'CZ20240001',createdAt:'2024-01-12 15:00:00' },
      { id:'pibi-003',orderNo:'CRK-2024-103',refOrderNo:'SCRK20240005',docStatus:'待执行',docType:'充装入库',materialInfo:'MAT-004/酒精/99.5%/化学品',completedPieces:null,completedQty:0,unit:'L',remark:'',operateTime:'',operateUser:'',relProdOrder:'',createdAt:'2024-01-20 09:00:00' },
    ];
    const SEED_PIB_FLOW = [
      { id:'pibfl-001',orderNo:'CRK-2024-101',flowStatus:'已完成',currentProcess:'入库完成',checkResult:'合格',archiveType:'钢瓶',barcode:'TM-P001',packNo:'PK-P01',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',batchNo:'LOT20240101',totalQty:500,unit:'kg',remark:'',createdAt:'2024-01-10 10:30:00' },
      { id:'pibfl-002',orderNo:'CRK-2024-102',flowStatus:'执行中',currentProcess:'质量检验',checkResult:'—',archiveType:'桶',barcode:'TM-P002',packNo:'PK-P02',materialInfo:'MAT-003/润滑油/工业级/耗材',batchNo:'',totalQty:60,unit:'L',remark:'',createdAt:'2024-01-12 15:30:00' },
    ];
    const pibData = usePersistedRef('prodInboundOrders', SEED_PIB);
    const pibInboundData = usePersistedRef('prodInboundDocs', SEED_PIB_INBOUND);
    const pibFlowData = usePersistedRef('prodInboundFlows', SEED_PIB_FLOW);
    const pibActiveTab = ref('order');
    const pibQuery = reactive({ orderNo: '', docStatus: '', docType: '', planExecDate: '', materialInfo: '' });
    const pibQueryExpanded = ref(false);
    const pibSelectedIds = ref([]);
    const pibPage = ref(1); const pibPageSize = ref(10);
    const pibFiltered = computed(() => pibData.value.filter(r => { if(pibQuery.orderNo&&!(r.orderNo||'').includes(pibQuery.orderNo.trim()))return false;if(pibQuery.docStatus&&r.docStatus!==pibQuery.docStatus)return false;if(pibQuery.docType&&r.docType!==pibQuery.docType)return false;if(pibQuery.planExecDate&&r.planExecDate!==pibQuery.planExecDate)return false;if(pibQuery.materialInfo&&!(r.materialInfo||'').includes(pibQuery.materialInfo.trim()))return false;return true; }).sort((a,b)=>(b.createdAt||'').localeCompare(a.createdAt||'')));
    const pibPagedData = computed(()=>pibFiltered.value.slice((pibPage.value-1)*pibPageSize.value,(pibPage.value-1)*pibPageSize.value+pibPageSize.value));
    const pibInboundPage = ref(1); const pibInboundPageSize = ref(10);
    const pibInboundPagedData = computed(()=>pibInboundData.value.slice((pibInboundPage.value-1)*pibInboundPageSize.value,(pibInboundPage.value-1)*pibInboundPageSize.value+pibInboundPageSize.value));
    const pibFlowPage = ref(1); const pibFlowPageSize = ref(10);
    const pibFlowPagedData = computed(()=>pibFlowData.value.slice((pibFlowPage.value-1)*pibFlowPageSize.value,(pibFlowPage.value-1)*pibFlowPageSize.value+pibFlowPageSize.value));
    function pibStatusTag(s){return{待执行:'tag-gr',执行中:'tag-o',已完成:'tag-g',已关闭:'tag-w'}[s]||'tag-gr';}
    function pibCanEdit(r){return r&&r.docStatus==='待执行';}
    function onPibQuery(){pibPage.value=1;}
    function onPibResetQuery(){Object.assign(pibQuery,{orderNo:'',docStatus:'',docType:'',planExecDate:'',materialInfo:''});pibQueryExpanded.value=false;pibPage.value=1;}
    function onPibBatchDelete(){if(!pibSelectedIds.value.length){ElMessage.warning('请先勾选数据');return;}const inv=pibFiltered.value.filter(r=>pibSelectedIds.value.includes(r.id)&&r.docStatus!=='待执行');if(inv.length){ElMessage.warning('仅待执行状态的单据可删除');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{pibData.value=pibData.value.filter(r=>!pibSelectedIds.value.includes(r.id));pibSelectedIds.value=[];ElMessage.success('删除成功');}).catch(()=>{});}
    function onPibDetail(row){pibDetailRow.value=JSON.parse(JSON.stringify(row));pibDetailVisible.value=true;}
    const pibFormMode=ref('add');const pibFormVisible=ref(false);const pibFormRef=ref(null);
    const pibForm=reactive({orderNo:'',docType:'生产入库',planExecDate:'',orderType:'生产订单',orderLinkNo:'',remark:'',detailLines:[]});
    const pibFormRules={docType:[{required:true}]};
    const pibLineSelectedIds=ref([]);const pibDetailVisible=ref(false);const pibDetailRow=ref(null);
    function onPibAdd(){pibFormMode.value='add';Object.assign(pibForm,{orderNo:'',docType:'生产入库',planExecDate:'',orderType:'生产订单',orderLinkNo:'',remark:'',detailLines:[]});pibFormVisible.value=true;}
    function onPibEdit(row){pibFormMode.value='edit';Object.assign(pibForm,{orderNo:row.orderNo,docType:row.docType,planExecDate:row.planExecDate||'',orderType:row.orderType||'',orderLinkNo:row.orderLinkNo||'',remark:row.remark||'',detailLines:JSON.parse(JSON.stringify(row.detailLines||[]))});pibFormVisible.value=true;}
    function onPibAddLine(){pibForm.detailLines.push({id:'pibl-'+Date.now(),materialInfo:'',unit:'',manageMethod:'条码',planPieces:1,planQty:1,remark:'',lineStatus:'待执行'});}
    function onPibBatchDeleteLines(){if(!pibLineSelectedIds.value.length){ElMessage.warning('请先勾选明细行');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{pibForm.detailLines=pibForm.detailLines.filter(l=>!pibLineSelectedIds.value.includes(l.id));pibLineSelectedIds.value=[];}).catch(()=>{});}
    function onPibFormSave(){pibFormRef.value&&pibFormRef.value.validate(v=>{if(!v)return;if(!pibForm.detailLines.length){ElMessage.warning('请至少添加一行明细');return;}if(pibFormMode.value==='add'){pibData.value.unshift({id:'pib-'+Date.now(),orderNo:'SCRK'+new Date().toISOString().slice(0,10).replace(/-/g,'')+String(Math.floor(Math.random()*900)+100),docStatus:'待执行',docType:pibForm.docType,planExecDate:pibForm.planExecDate,orderType:pibForm.orderType,orderLinkNo:pibForm.orderLinkNo,remark:pibForm.remark,materialInfo:pibForm.detailLines[0]?.materialInfo||'',createdAt:new Date().toISOString().slice(0,19).replace('T',' '),detailLines:pibForm.detailLines});}else{const idx=pibData.value.findIndex(o=>o.orderNo===pibForm.orderNo);if(idx>=0){pibData.value[idx]={...pibData.value[idx],docType:pibForm.docType,planExecDate:pibForm.planExecDate,orderType:pibForm.orderType,orderLinkNo:pibForm.orderLinkNo,remark:pibForm.remark,detailLines:pibForm.detailLines,materialInfo:pibForm.detailLines[0]?.materialInfo||pibData.value[idx].materialInfo};}}pibFormVisible.value=false;ElMessage.success('保存成功');});}
    function resetPibForm(){Object.assign(pibForm,{orderNo:'',docType:'生产入库',planExecDate:'',orderType:'生产订单',orderLinkNo:'',remark:'',detailLines:[]});pibLineSelectedIds.value=[];}

    // ========== 生产退料 (productionreturn) ==========
    const PRD_STATUSES = ['待执行', '执行中', '已完成', '已关闭'];
    const PRD_DOC_TYPES = ['生产退料'];
    const PRD_ORDER_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'prd_status' } },
      { field: 'orderNo', title: '单号', width: 170, fixed: 'left' },
      { field: 'docType', title: '单据类型', width: 120 },
      { field: 'planExecDate', title: '计划执行日期', width: 140, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 220, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'dash' } },
      { title: '操作', width: 140, fixed: 'right', slots: { default: 'prd_actions' } },
    ];
    const prdOrderColumns = PRD_ORDER_COLUMNS;
    const PRD_OUTBOUND_COLUMNS = [
      { field: 'seq', title:'序号',width:60,type:'seq'},{field:'docStatus',title:'单据状态',width:100},{field:'orderNo',title:'出/入库单号',width:170},{field:'refOrderNo',title:'关联通知/申请单号',width:180,slots:{default:'dash'}},{field:'docType',title:'单据类型',width:120,slots:{default:'dash'}},{field:'materialInfo',title:'物料信息',width:200},{field:'completedPieces',title:'已完成件数',width:110,slots:{default:'dash'}},{field:'completedQty',title:'已完成数量',width:110,slots:{default:'dash'}},{field:'unit',title:'库存单位',width:100},{field:'remark',title:'备注',width:140,slots:{default:'dash'}},{field:'operateTime',title:'操作时间',width:170,slots:{default:'dash'}},{field:'operateUser',title:'操作人',width:120,slots:{default:'dash'}},{field:'relProdOrder',title:'关联生产订单',width:170,slots:{default:'dash'}},
    ];
    const prdOutboundColumns = PRD_OUTBOUND_COLUMNS;
    const PRD_FLOW_COLUMNS = [
      { field: 'seq', title:'序号',width:60,type:'seq'},{field:'orderNo',title:'出库单号',width:170},{field:'flowStatus',title:'流水状态',width:100,slots:{default:'prd_fl_status'}},{field:'currentProcess',title:'当前工序',width:120,slots:{default:'dash'}},{field:'checkResult',title:'检查结果',width:100,slots:{default:'dash'}},{field:'archiveType',title:'档案类型',width:100,slots:{default:'dash'}},{field:'barcode',title:'条码号',width:170},{field:'packNo',title:'包材编号',width:140,slots:{default:'dash'}},{field:'materialInfo',title:'物料信息',width:200},{field:'batchNo',title:'物料批号',width:140,slots:{default:'dash'}},{field:'totalQty',title:'总数量',width:100},{field:'unit',title:'库存单位',width:100},{field:'remark',title:'备注',width:140,slots:{default:'dash'}},
    ];
    const prdFlowColumns = PRD_FLOW_COLUMNS;
    const PRD_DETAIL_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },{ field: 'seq', title:'序号',width:60,type:'seq'},{field:'materialInfo',title:'物料信息',width:180},{field:'materialCode',title:'物料编码',width:120,slots:{default:'prd_dl_dash'}},{field:'materialName',title:'物料名称',width:140,slots:{default:'prd_dl_dash'}},{field:'materialSpec',title:'物料规格',width:120,slots:{default:'prd_dl_dash'}},{field:'unit',title:'库存单位',width:100,slots:{default:'prd_dl_dash'}},{field:'batchNo',title:'批号',width:120,slots:{default:'prd_dl_dash'}},{field:'manufacturer',title:'生产厂家',width:140,slots:{default:'prd_dl_dash'}},{field:'prodDate',title:'生产日期',width:120,slots:{default:'prd_dl_dash'}},{field:'manageMethod',title:'管理方式',width:100,slots:{default:'prd_dl_dash'}},{field:'planPieces',title:'计划件数',width:100,slots:{default:'prd_dl_dash'}},{field:'planQty',title:'计划数量',width:110,slots:{default:'prd_dl_qty'}},{field:'remark',title:'备注',width:140,slots:{default:'prd_dl_dash'}},{field:'lineStatus',title:'行状态',width:90,slots:{default:'prd_dl_dash'}},
    ];
    const prdDetailColumns = PRD_DETAIL_COLUMNS;
    const PRD_DETAIL_RO = PRD_DETAIL_COLUMNS.map(c=>(c.field==='id'?null:c.slots?.default==='prd_dl_qty'?{...c,slots:{default:'dash'}}:{...c,slots:c.slots?.default==='prd_dl_dash'?{default:'dash'}:c.slots||undefined})).filter(Boolean);
    const prdDetailReadonlyColumns = PRD_DETAIL_RO;
    const SEED_PRD = [
      { id:'prd-001',orderNo:'SCTL20240001',docStatus:'已完成',docType:'生产退料',planExecDate:'2024-01-10',relPickOrder:'SCLL20240001',relProdOrder:'SC20240001',remark:'',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',createdAt:'2024-01-10 09:00:00',detailLines:[{id:'prdl-1',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',materialCode:'MAT-001',materialName:'冷轧钢板',materialSpec:'1.5mm',unit:'kg',batchNo:'LOT001',manufacturer:'深圳华强',prodDate:'2024-01-05',manageMethod:'条码',planPieces:5,planQty:250,remark:'',lineStatus:'已完成'}]},
      { id:'prd-002',orderNo:'SCTL20240002',docStatus:'待执行',docType:'生产退料',planExecDate:'2024-01-15',relPickOrder:'',relProdOrder:'',remark:'',materialInfo:'MAT-003/润滑油/工业级/耗材',createdAt:'2024-01-15 08:00:00',detailLines:[{id:'prdl-2',materialInfo:'MAT-003/润滑油/工业级/耗材',materialCode:'MAT-003',materialName:'润滑油',materialSpec:'工业级',unit:'L',batchNo:'',manufacturer:'上海精密',prodDate:'2024-01-10',manageMethod:'条码',planPieces:3,planQty:80,remark:'',lineStatus:'待执行'}]},
      { id:'prd-003',orderNo:'SCTL20240003',docStatus:'执行中',docType:'生产退料',planExecDate:'2024-01-12',relPickOrder:'SCLL20240002',relProdOrder:'SC20240002',remark:'紧急退料',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',createdAt:'2024-01-12 14:00:00',detailLines:[{id:'prdl-3',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',materialCode:'MAT-002',materialName:'聚乙烯薄膜',materialSpec:'0.05mm',unit:'卷',batchNo:'',manufacturer:'广州联合',prodDate:'2024-01-08',manageMethod:'计数',planPieces:null,planQty:200,remark:'',lineStatus:'执行中'}]},
      { id:'prd-004',orderNo:'SCTL20240004',docStatus:'已关闭',docType:'生产退料',planExecDate:'2024-01-18',relPickOrder:'SCLL20240003',relProdOrder:'SC20240003',remark:'关闭',materialInfo:'MAT-005/氮气/99.99%/气体',createdAt:'2024-01-18 10:00:00',detailLines:[{id:'prdl-4',materialInfo:'MAT-005/氮气/99.99%/气体',materialCode:'MAT-005',materialName:'氮气',materialSpec:'99.99%',unit:'m³',batchNo:'LOT005',manufacturer:'东莞恒达',prodDate:'2024-01-15',manageMethod:'条码',planPieces:2,planQty:500,remark:'',lineStatus:'已关闭'}]},
      { id:'prd-005',orderNo:'SCTL20240005',docStatus:'待执行',docType:'生产退料',planExecDate:'2024-01-20',relPickOrder:'',relProdOrder:'',remark:'',materialInfo:'MAT-004/酒精/99.5%/化学品',createdAt:'2024-01-20 09:00:00',detailLines:[{id:'prdl-5',materialInfo:'MAT-004/酒精/99.5%/化学品',materialCode:'MAT-004',materialName:'酒精',materialSpec:'99.5%',unit:'L',batchNo:'',manufacturer:'深圳华强',prodDate:'2024-01-18',manageMethod:'条码',planPieces:4,planQty:60,remark:'',lineStatus:'待执行'}]},
    ];
    const SEED_PRD_OUTBOUND = [{ id:'prdo-001',orderNo:'CCK-2024-301',refOrderNo:'SCTL20240001',docStatus:'已完成',docType:'生产退料',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',completedPieces:5,completedQty:250,unit:'kg',remark:'',operateTime:'2024-01-10 10:00:00',operateUser:'张伟',relProdOrder:'SC20240001',createdAt:'2024-01-10 10:00:00'},{ id:'prdo-002',orderNo:'CCK-2024-302',refOrderNo:'SCTL20240003',docStatus:'执行中',docType:'生产退料',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',completedPieces:null,completedQty:120,unit:'卷',remark:'',operateTime:'2024-01-12 15:00:00',operateUser:'李丽',relProdOrder:'SC20240002',createdAt:'2024-01-12 15:00:00'}];
    const SEED_PRD_FLOW = [{ id:'prdfl-001',orderNo:'CCK-2024-301',flowStatus:'已完成',currentProcess:'出库完成',checkResult:'合格',archiveType:'钢瓶',barcode:'TM-R001',packNo:'PK-R01',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',batchNo:'LOT001',totalQty:250,unit:'kg',remark:'',createdAt:'2024-01-10 10:30:00'},{ id:'prdfl-002',orderNo:'CCK-2024-302',flowStatus:'执行中',currentProcess:'出库扫描',checkResult:'—',archiveType:'纸箱',barcode:'TM-R002',packNo:'PK-R02',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',batchNo:'',totalQty:120,unit:'卷',remark:'',createdAt:'2024-01-12 15:30:00'}];
    const prdData = usePersistedRef('prodReturnOrders',SEED_PRD);const prdOutboundData = usePersistedRef('prodReturnOutbound',SEED_PRD_OUTBOUND);const prdFlowData = usePersistedRef('prodReturnFlows',SEED_PRD_FLOW);
    const prdActiveTab = ref('order');const prdQuery = reactive({orderNo:'',docStatus:'',docType:''});const prdSelectedIds = ref([]);const prdPage = ref(1);const prdPageSize = ref(10);
    const prdFiltered = computed(()=>prdData.value.filter(r=>{if(prdQuery.orderNo&&!(r.orderNo||'').includes(prdQuery.orderNo.trim()))return false;if(prdQuery.docStatus&&r.docStatus!==prdQuery.docStatus)return false;if(prdQuery.docType&&r.docType!==prdQuery.docType)return false;return true;}).sort((a,b)=>(b.createdAt||'').localeCompare(a.createdAt||'')));
    const prdPagedData = computed(()=>prdFiltered.value.slice((prdPage.value-1)*prdPageSize.value,(prdPage.value-1)*prdPageSize.value+prdPageSize.value));
    const prdOutboundPage = ref(1);const prdOutboundPageSize = ref(10);const prdOutboundPagedData = computed(()=>prdOutboundData.value.slice((prdOutboundPage.value-1)*prdOutboundPageSize.value,(prdOutboundPage.value-1)*prdOutboundPageSize.value+prdOutboundPageSize.value));
    const prdFlowPage = ref(1);const prdFlowPageSize = ref(10);const prdFlowPagedData = computed(()=>prdFlowData.value.slice((prdFlowPage.value-1)*prdFlowPageSize.value,(prdFlowPage.value-1)*prdFlowPageSize.value+prdFlowPageSize.value));
    function prdStatusTag(s){return{待执行:'tag-gr',执行中:'tag-o',已完成:'tag-g',已关闭:'tag-w'}[s]||'tag-gr';}
    function prdCanEdit(r){return r&&r.docStatus==='待执行';}
    function onPrdQuery(){prdPage.value=1;}function onPrdResetQuery(){Object.assign(prdQuery,{orderNo:'',docStatus:'',docType:''});prdPage.value=1;}
    function onPrdBatchDelete(){if(!prdSelectedIds.value.length){ElMessage.warning('请先勾选数据');return;}const inv=prdFiltered.value.filter(r=>prdSelectedIds.value.includes(r.id)&&r.docStatus!=='待执行');if(inv.length){ElMessage.warning('仅待执行状态的单据可删除');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{prdData.value=prdData.value.filter(r=>!prdSelectedIds.value.includes(r.id));prdSelectedIds.value=[];ElMessage.success('删除成功');}).catch(()=>{});}
    function onPrdDetail(row){prdDetailRow.value=JSON.parse(JSON.stringify(row));prdDetailVisible.value=true;}
    const prdFormMode=ref('add');const prdFormVisible=ref(false);const prdFormRef=ref(null);
    const prdForm=reactive({orderNo:'',docType:'生产退料',planExecDate:'',relPickOrder:'',relProdOrder:'',remark:'',detailLines:[]});
    const prdFormRules={docType:[{required:true}]};const prdLineSelectedIds=ref([]);const prdDetailVisible=ref(false);const prdDetailRow=ref(null);
    function onPrdAdd(){prdFormMode.value='add';Object.assign(prdForm,{orderNo:'',docType:'生产退料',planExecDate:'',relPickOrder:'',relProdOrder:'',remark:'',detailLines:[]});prdFormVisible.value=true;}
    function onPrdEdit(row){prdFormMode.value='edit';Object.assign(prdForm,{orderNo:row.orderNo,docType:row.docType,planExecDate:row.planExecDate||'',relPickOrder:row.relPickOrder||'',relProdOrder:row.relProdOrder||'',remark:row.remark||'',detailLines:JSON.parse(JSON.stringify(row.detailLines||[]))});prdFormVisible.value=true;}
    function onPrdAddLine(){prdForm.detailLines.push({id:'prdl-'+Date.now(),materialInfo:'',materialCode:'',materialName:'',materialSpec:'',unit:'',batchNo:'',manufacturer:'',prodDate:'',manageMethod:'条码',planPieces:1,planQty:1,remark:'',lineStatus:'待执行'});}
    function onPrdBatchDeleteLines(){if(!prdLineSelectedIds.value.length){ElMessage.warning('请先勾选明细行');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{prdForm.detailLines=prdForm.detailLines.filter(l=>!prdLineSelectedIds.value.includes(l.id));prdLineSelectedIds.value=[];}).catch(()=>{});}
    function onPrdFormSave(){prdFormRef.value&&prdFormRef.value.validate(v=>{if(!v)return;if(!prdForm.detailLines.length){ElMessage.warning('请至少添加一行明细');return;}if(prdFormMode.value==='add'){prdData.value.unshift({id:'prd-'+Date.now(),orderNo:'SCTL'+new Date().toISOString().slice(0,10).replace(/-/g,'')+String(Math.floor(Math.random()*900)+100),docStatus:'待执行',docType:prdForm.docType,planExecDate:prdForm.planExecDate,relPickOrder:prdForm.relPickOrder,relProdOrder:prdForm.relProdOrder,remark:prdForm.remark,materialInfo:prdForm.detailLines[0]?.materialInfo||'',createdAt:new Date().toISOString().slice(0,19).replace('T',' '),detailLines:prdForm.detailLines});}else{const idx=prdData.value.findIndex(o=>o.orderNo===prdForm.orderNo);if(idx>=0){prdData.value[idx]={...prdData.value[idx],docType:prdForm.docType,planExecDate:prdForm.planExecDate,relPickOrder:prdForm.relPickOrder,relProdOrder:prdForm.relProdOrder,remark:prdForm.remark,detailLines:prdForm.detailLines,materialInfo:prdForm.detailLines[0]?.materialInfo||prdData.value[idx].materialInfo};}}prdFormVisible.value=false;ElMessage.success('保存成功');});}
    function resetPrdForm(){Object.assign(prdForm,{orderNo:'',docType:'生产退料',planExecDate:'',relPickOrder:'',relProdOrder:'',remark:'',detailLines:[]});prdLineSelectedIds.value=[];}

    // ========== 生产领料 (productionpick) ==========
    const PPK_STATUSES = ['待执行', '执行中', '已完成', '已关闭'];
    const PPK_DOC_TYPES = ['生产领料'];
    const PPK_WAREHOUSES = ['LW-A01', 'LW-B02', 'LW-C03', 'LW-D04'];
    const PPK_ORDER_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },{ field: 'seq', title:'序号',width:60,type:'seq',fixed:'left'},{field:'docStatus',title:'单据状态',width:100,slots:{default:'ppk_status'}},{field:'orderNo',title:'单号',width:170,fixed:'left'},{field:'docType',title:'单据类型',width:120},{field:'planExecDate',title:'计划执行日期',width:140,slots:{default:'pk_dash'}},{field:'materialInfo',title:'物料信息',width:220,slots:{default:'pk_dash'}},{field:'lineSideWarehouse',title:'领至线边仓编码',width:150,slots:{default:'pk_dash'}},{field:'remark',title:'备注',width:140,slots:{default:'pk_dash'}},{title:'操作',width:140,fixed:'right',slots:{default:'ppk_actions'}},
    ];
    const ppkOrderColumns = PPK_ORDER_COLUMNS;
    const PPK_OUTBOUND_COLUMNS = [
      { field: 'seq', title:'序号',width:60,type:'seq'},{field:'docStatus',title:'单据状态',width:100},{field:'orderNo',title:'出/入库单号',width:170},{field:'refOrderNo',title:'关联通知/申请单号',width:180,slots:{default:'pk_dash'}},{field:'docType',title:'单据类型',width:120,slots:{default:'pk_dash'}},{field:'materialInfo',title:'物料信息',width:200},{field:'completedPieces',title:'已完成件数',width:110,slots:{default:'pk_dash'}},{field:'completedQty',title:'已完成数量',width:110,slots:{default:'pk_dash'}},{field:'unit',title:'库存单位',width:100},{field:'remark',title:'备注',width:140,slots:{default:'pk_dash'}},{field:'operateTime',title:'操作时间',width:170,slots:{default:'pk_dash'}},{field:'operateUser',title:'操作人',width:120,slots:{default:'pk_dash'}},{field:'relProdOrder',title:'关联生产订单',width:170,slots:{default:'pk_dash'}},{field:'lineSideWarehouse',title:'领至线边仓编码',width:150,slots:{default:'pk_dash'}},
    ];
    const ppkOutboundColumns = PPK_OUTBOUND_COLUMNS;
    const PPK_FLOW_COLUMNS = [
      { field: 'seq', title:'序号',width:60,type:'seq'},{field:'orderNo',title:'出库单号',width:170},{field:'flowStatus',title:'流水状态',width:100,slots:{default:'ppk_fl_status'}},{field:'currentProcess',title:'当前工序',width:120,slots:{default:'pk_dash'}},{field:'checkResult',title:'检查结果',width:100,slots:{default:'pk_dash'}},{field:'archiveType',title:'档案类型',width:100,slots:{default:'pk_dash'}},{field:'barcode',title:'条码号',width:170},{field:'packNo',title:'包材编号',width:140,slots:{default:'pk_dash'}},{field:'materialInfo',title:'物料信息',width:200},{field:'batchNo',title:'物料批号',width:140,slots:{default:'pk_dash'}},{field:'totalQty',title:'总数量',width:100},{field:'unit',title:'库存单位',width:100},{field:'remark',title:'备注',width:140,slots:{default:'pk_dash'}},
    ];
    const ppkFlowColumns = PPK_FLOW_COLUMNS;
    const PPK_DETAIL_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },{ field: 'seq', title:'序号',width:60,type:'seq'},{field:'materialInfo',title:'物料信息',width:180},{field:'materialCode',title:'物料编码',width:120,slots:{default:'pk_dl_dash'}},{field:'materialName',title:'物料名称',width:140,slots:{default:'pk_dl_dash'}},{field:'materialSpec',title:'物料规格',width:120,slots:{default:'pk_dl_dash'}},{field:'unit',title:'库存单位',width:100,slots:{default:'pk_dl_dash'}},{field:'manageMethod',title:'管理方式',width:100,slots:{default:'pk_dl_dash'}},{field:'planPieces',title:'计划件数',width:100,slots:{default:'pk_dl_dash'}},{field:'planQty',title:'计划数量',width:110,slots:{default:'ppk_dl_qty'}},{field:'remark',title:'备注',width:140,slots:{default:'pk_dl_dash'}},{field:'lineStatus',title:'行状态',width:90,slots:{default:'pk_dl_dash'}},
    ];
    const ppkDetailColumns = PPK_DETAIL_COLUMNS;
    const PPK_DETAIL_RO = PPK_DETAIL_COLUMNS.map(c=>(c.field==='id'?null:c.slots?.default==='ppk_dl_qty'?{...c,slots:{default:'pk_dash'}}:{...c,slots:c.slots?.default==='pk_dl_dash'?{default:'pk_dash'}:c.slots||undefined})).filter(Boolean);
    const ppkDetailReadonlyColumns = PPK_DETAIL_RO;
    const SEED_PPK = [
      { id:'ppk-001',orderNo:'SCLL20240001',docStatus:'已完成',docType:'生产领料',planExecDate:'2024-01-10',lineSideWarehouse:'LW-A01',relProdOrder:'SC20240001',relBomNo:'BOM-001',remark:'',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',createdAt:'2024-01-10 09:00:00',detailLines:[{id:'ppkl-1',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',materialCode:'MAT-001',materialName:'冷轧钢板',materialSpec:'1.5mm',unit:'kg',manageMethod:'条码',planPieces:10,planQty:500,remark:'',lineStatus:'已完成'}]},
      { id:'ppk-002',orderNo:'SCLL20240002',docStatus:'执行中',docType:'生产领料',planExecDate:'2024-01-12',lineSideWarehouse:'LW-B02',relProdOrder:'SC20240002',relBomNo:'BOM-002',remark:'加急',materialInfo:'MAT-003/润滑油/工业级/耗材',createdAt:'2024-01-12 14:00:00',detailLines:[{id:'ppkl-2',materialInfo:'MAT-003/润滑油/工业级/耗材',materialCode:'MAT-003',materialName:'润滑油',materialSpec:'工业级',unit:'L',manageMethod:'条码',planPieces:5,planQty:100,remark:'',lineStatus:'执行中'}]},
      { id:'ppk-003',orderNo:'SCLL20240003',docStatus:'待执行',docType:'生产领料',planExecDate:'2024-01-15',lineSideWarehouse:'LW-C03',relProdOrder:'',relBomNo:'',remark:'',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',createdAt:'2024-01-15 08:00:00',detailLines:[{id:'ppkl-3',materialInfo:'MAT-002/聚乙烯薄膜/0.05mm/辅料',materialCode:'MAT-002',materialName:'聚乙烯薄膜',materialSpec:'0.05mm',unit:'卷',manageMethod:'计数',planPieces:null,planQty:300,remark:'',lineStatus:'待执行'}]},
      { id:'ppk-004',orderNo:'SCLL20240004',docStatus:'已关闭',docType:'生产领料',planExecDate:'2024-01-18',lineSideWarehouse:'LW-D04',relProdOrder:'SC20240003',relBomNo:'BOM-003',remark:'关闭',materialInfo:'MAT-005/氮气/99.99%/气体',createdAt:'2024-01-18 10:00:00',detailLines:[{id:'ppkl-4',materialInfo:'MAT-005/氮气/99.99%/气体',materialCode:'MAT-005',materialName:'氮气',materialSpec:'99.99%',unit:'m³',manageMethod:'条码',planPieces:2,planQty:1000,remark:'',lineStatus:'已关闭'}]},
      { id:'ppk-005',orderNo:'SCLL20240005',docStatus:'待执行',docType:'生产领料',planExecDate:'2024-01-20',lineSideWarehouse:'LW-A01',relProdOrder:'',relBomNo:'',remark:'',materialInfo:'MAT-004/酒精/99.5%/化学品',createdAt:'2024-01-20 09:00:00',detailLines:[{id:'ppkl-5',materialInfo:'MAT-004/酒精/99.5%/化学品',materialCode:'MAT-004',materialName:'酒精',materialSpec:'99.5%',unit:'L',manageMethod:'条码',planPieces:8,planQty:200,remark:'',lineStatus:'待执行'}]},
    ];
    const SEED_PPK_OUTBOUND = [{ id:'ppko-001',orderNo:'CCK-2024-501',refOrderNo:'SCLL20240001',docStatus:'已完成',docType:'生产领料',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',completedPieces:10,completedQty:500,unit:'kg',remark:'',operateTime:'2024-01-10 10:00:00',operateUser:'张伟',relProdOrder:'SC20240001',lineSideWarehouse:'LW-A01',createdAt:'2024-01-10 10:00:00'}];
    const SEED_PPK_FLOW = [{ id:'ppkfl-001',orderNo:'CCK-2024-501',flowStatus:'已完成',currentProcess:'出库完成',checkResult:'合格',archiveType:'钢瓶',barcode:'TM-K001',packNo:'PK-K01',materialInfo:'MAT-001/冷轧钢板/1.5mm/原材料',batchNo:'LOT001',totalQty:500,unit:'kg',remark:'',createdAt:'2024-01-10 10:30:00'}];
    const ppkData = usePersistedRef('prodPickOrders',SEED_PPK);const ppkOutboundData = usePersistedRef('prodPickOutbound',SEED_PPK_OUTBOUND);const ppkFlowData = usePersistedRef('prodPickFlows',SEED_PPK_FLOW);
    const ppkActiveTab = ref('order');const ppkQuery = reactive({orderNo:'',docStatus:'',lineSideWarehouse:''});const ppkSelectedIds = ref([]);const ppkPage = ref(1);const ppkPageSize = ref(10);
    const ppkFiltered = computed(()=>ppkData.value.filter(r=>{if(ppkQuery.orderNo&&!(r.orderNo||'').includes(ppkQuery.orderNo.trim()))return false;if(ppkQuery.docStatus&&r.docStatus!==ppkQuery.docStatus)return false;if(ppkQuery.lineSideWarehouse&&r.lineSideWarehouse!==ppkQuery.lineSideWarehouse)return false;return true;}).sort((a,b)=>(b.createdAt||'').localeCompare(a.createdAt||'')));
    const ppkPagedData = computed(()=>ppkFiltered.value.slice((ppkPage.value-1)*ppkPageSize.value,(ppkPage.value-1)*ppkPageSize.value+ppkPageSize.value));
    const ppkOutboundPage = ref(1);const ppkOutboundPageSize = ref(10);const ppkOutboundPagedData = computed(()=>ppkOutboundData.value.slice((ppkOutboundPage.value-1)*ppkOutboundPageSize.value,(ppkOutboundPage.value-1)*ppkOutboundPageSize.value+ppkOutboundPageSize.value));
    const ppkFlowPage = ref(1);const ppkFlowPageSize = ref(10);const ppkFlowPagedData = computed(()=>ppkFlowData.value.slice((ppkFlowPage.value-1)*ppkFlowPageSize.value,(ppkFlowPage.value-1)*ppkFlowPageSize.value+ppkFlowPageSize.value));
    function ppkStatusTag(s){return{待执行:'tag-gr',执行中:'tag-o',已完成:'tag-g',已关闭:'tag-w'}[s]||'tag-gr';}
    function ppkCanEdit(r){return r&&r.docStatus==='待执行';}
    function onPpkQuery(){ppkPage.value=1;}function onPpkResetQuery(){Object.assign(ppkQuery,{orderNo:'',docStatus:'',lineSideWarehouse:''});ppkPage.value=1;}
    function onPpkBatchDelete(){if(!ppkSelectedIds.value.length){ElMessage.warning('请先勾选数据');return;}const inv=ppkFiltered.value.filter(r=>ppkSelectedIds.value.includes(r.id)&&r.docStatus!=='待执行');if(inv.length){ElMessage.warning('仅待执行状态的单据可删除');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{ppkData.value=ppkData.value.filter(r=>!ppkSelectedIds.value.includes(r.id));ppkSelectedIds.value=[];ElMessage.success('删除成功');}).catch(()=>{});}
    function onPpkDetail(row){ppkDetailRow.value=JSON.parse(JSON.stringify(row));ppkDetailVisible.value=true;}
    const ppkFormMode=ref('add');const ppkFormVisible=ref(false);const ppkFormRef=ref(null);
    const ppkForm=reactive({orderNo:'',docType:'生产领料',planExecDate:'',lineSideWarehouse:'LW-A01',relProdOrder:'',relBomNo:'',remark:'',detailLines:[]});
    const ppkFormRules={docType:[{required:true}],lineSideWarehouse:[{required:true,message:'请选择线边仓'}]};const ppkLineSelectedIds=ref([]);const ppkDetailVisible=ref(false);const ppkDetailRow=ref(null);
    function onPpkAdd(){ppkFormMode.value='add';Object.assign(ppkForm,{orderNo:'',docType:'生产领料',planExecDate:'',lineSideWarehouse:'LW-A01',relProdOrder:'',relBomNo:'',remark:'',detailLines:[]});ppkFormVisible.value=true;}
    function onPpkEdit(row){ppkFormMode.value='edit';Object.assign(ppkForm,{orderNo:row.orderNo,docType:row.docType,planExecDate:row.planExecDate||'',lineSideWarehouse:row.lineSideWarehouse||'LW-A01',relProdOrder:row.relProdOrder||'',relBomNo:row.relBomNo||'',remark:row.remark||'',detailLines:JSON.parse(JSON.stringify(row.detailLines||[]))});ppkFormVisible.value=true;}
    function onPpkAddLine(){ppkForm.detailLines.push({id:'ppkl-'+Date.now(),materialInfo:'',materialCode:'',materialName:'',materialSpec:'',unit:'',manageMethod:'条码',planPieces:1,planQty:1,remark:'',lineStatus:'待执行'});}
    function onPpkBatchDeleteLines(){if(!ppkLineSelectedIds.value.length){ElMessage.warning('请先勾选明细行');return;}ElMessageBox.confirm('确认是否删除','提示',{confirmButtonText:'删除',cancelButtonText:'取消',type:'warning'}).then(()=>{ppkForm.detailLines=ppkForm.detailLines.filter(l=>!ppkLineSelectedIds.value.includes(l.id));ppkLineSelectedIds.value=[];}).catch(()=>{});}
    function onPpkFormSave(){ppkFormRef.value&&ppkFormRef.value.validate(v=>{if(!v)return;if(!ppkForm.detailLines.length){ElMessage.warning('请至少添加一行明细');return;}if(ppkFormMode.value==='add'){ppkData.value.unshift({id:'ppk-'+Date.now(),orderNo:'SCLL'+new Date().toISOString().slice(0,10).replace(/-/g,'')+String(Math.floor(Math.random()*900)+100),docStatus:'待执行',docType:ppkForm.docType,planExecDate:ppkForm.planExecDate,lineSideWarehouse:ppkForm.lineSideWarehouse,relProdOrder:ppkForm.relProdOrder,relBomNo:ppkForm.relBomNo,remark:ppkForm.remark,materialInfo:ppkForm.detailLines[0]?.materialInfo||'',createdAt:new Date().toISOString().slice(0,19).replace('T',' '),detailLines:ppkForm.detailLines});}else{const idx=ppkData.value.findIndex(o=>o.orderNo===ppkForm.orderNo);if(idx>=0){ppkData.value[idx]={...ppkData.value[idx],docType:ppkForm.docType,planExecDate:ppkForm.planExecDate,lineSideWarehouse:ppkForm.lineSideWarehouse,relProdOrder:ppkForm.relProdOrder,relBomNo:ppkForm.relBomNo,remark:ppkForm.remark,detailLines:ppkForm.detailLines,materialInfo:ppkForm.detailLines[0]?.materialInfo||ppkData.value[idx].materialInfo};}}ppkFormVisible.value=false;ElMessage.success('保存成功');});}
    function resetPpkForm(){Object.assign(ppkForm,{orderNo:'',docType:'生产领料',planExecDate:'',lineSideWarehouse:'LW-A01',relProdOrder:'',relBomNo:'',remark:'',detailLines:[]});ppkLineSelectedIds.value=[];}
'''

if js_insert_marker in content:
    content = content.replace(js_insert_marker, js_code + '\n' + js_insert_marker.lstrip('\n'))
    print("✓ JS code inserted")
else:
    print("✗ JS insertion marker not found")

# ═══════════════════════════════════════════════════════════════════════════
# 14. Return section - update to include all new variables
# ═══════════════════════════════════════════════════════════════════════════

old_ret = "      EPO_ORDER_STATUSES, EPO_DOC_TYPES, EPO_PARTNER_TYPES, EPO_FLOW_STATUSES,"
new_ret = """      // 空包材入厂
      EIB_ORDER_STATUSES, EIB_FLOW_STATUSES, EIB_DOC_TYPES, eibOrderColumns, eibFlowColumns, eibActiveTab,
      eibOrderQuery, eibOrderQueryExpanded, eibSelectedIds, eibPage, eibPageSize, eibFiltered, eibPagedData,
      eibFlowQuery, eibFlowSelectedIds, eibFlowPage, eibFlowPageSize, eibFlowFiltered, eibFlowPagedData,
      eibStatusTag, eibCanEdit, onEibOrderQuery, onEibOrderResetQuery, onEibOrderExport, onEibOrderBatchDelete,
      onEibOrderAdd, onEibOrderEdit, eibFormMode, eibFormVisible, eibFormRef, eibForm, eibFormRules, onEibFormSave, resetEibForm,
      onEibFlowQuery, onEibFlowResetQuery,
      // 空包材退回
      ERT_STATUSES, ERT_DOC_TYPES, ERT_ARCHIVE_TYPES, ertColumns, ertDetailColumns, ertDetailReadonlyColumns, ertFlowDetailColumns,
      ertQuery, ertQueryExpanded, ertSelectedIds, ertPage, ertPageSize, ertFiltered, ertPagedData,
      ertStatusTag, ertCanEdit, onErtQuery, onErtResetQuery, onErtBatchDelete, onErtDetail,
      ertFormMode, ertFormVisible, ertFormRef, ertForm, ertFormRules, ertLineSelectedIds, ertDetailVisible, ertDetailRow,
      ertPackTypeOptions, ertOnArchiveChange, onErtAdd, onErtEdit, onErtAddLine, onErtBatchDeleteLines, onErtFormSave, resetErtForm,
      // 空包材领用
      EIS_STATUSES, EIS_DOC_TYPES, EIS_ARCHIVE_TYPES, eisColumns, eisDetailColumns, eisDetailReadonlyColumns, eisFlowDetailColumns,
      eisQuery, eisQueryExpanded, eisSelectedIds, eisPage, eisPageSize, eisFiltered, eisPagedData,
      eisStatusTag, eisCanEdit, onEisQuery, onEisResetQuery, onEisBatchDelete, onEisDetail,
      eisFormMode, eisFormVisible, eisFormRef, eisForm, eisFormRules, eisLineSelectedIds, eisDetailVisible, eisDetailRow,
      eisPackTypeOptions, eisOnArchiveChange, onEisAdd, onEisEdit, onEisAddLine, onEisBatchDeleteLines, onEisFormSave, resetEisForm,
      // 生产入库
      PIB_STATUSES, PIB_DOC_TYPES, pibOrderColumns, pibInboundColumns, pibFlowColumns, pibDetailColumns, pibDetailReadonlyColumns,
      pibActiveTab, pibQuery, pibQueryExpanded, pibSelectedIds, pibPage, pibPageSize, pibFiltered, pibPagedData,
      pibInboundPage, pibInboundPageSize, pibInboundData, pibInboundPagedData,
      pibFlowPage, pibFlowPageSize, pibFlowData, pibFlowPagedData,
      pibStatusTag, pibCanEdit, onPibQuery, onPibResetQuery, onPibBatchDelete, onPibDetail,
      pibFormMode, pibFormVisible, pibFormRef, pibForm, pibFormRules, pibLineSelectedIds, pibDetailVisible, pibDetailRow,
      onPibAdd, onPibEdit, onPibAddLine, onPibBatchDeleteLines, onPibFormSave, resetPibForm,
      // 生产退料
      PRD_STATUSES, PRD_DOC_TYPES, prdOrderColumns, prdOutboundColumns, prdFlowColumns, prdDetailColumns, prdDetailReadonlyColumns,
      prdActiveTab, prdQuery, prdSelectedIds, prdPage, prdPageSize, prdFiltered, prdPagedData,
      prdOutboundPage, prdOutboundPageSize, prdOutboundData, prdOutboundPagedData,
      prdFlowPage, prdFlowPageSize, prdFlowData, prdFlowPagedData,
      prdStatusTag, prdCanEdit, onPrdQuery, onPrdResetQuery, onPrdBatchDelete, onPrdDetail,
      prdFormMode, prdFormVisible, prdFormRef, prdForm, prdFormRules, prdLineSelectedIds, prdDetailVisible, prdDetailRow,
      onPrdAdd, onPrdEdit, onPrdAddLine, onPrdBatchDeleteLines, onPrdFormSave, resetPrdForm,
      // 生产领料
      PPK_STATUSES, PPK_DOC_TYPES, PPK_WAREHOUSES, ppkOrderColumns, ppkOutboundColumns, ppkFlowColumns, ppkDetailColumns, ppkDetailReadonlyColumns,
      ppkActiveTab, ppkQuery, ppkSelectedIds, ppkPage, ppkPageSize, ppkFiltered, ppkPagedData,
      ppkOutboundPage, ppkOutboundPageSize, ppkOutboundData, ppkOutboundPagedData,
      ppkFlowPage, ppkFlowPageSize, ppkFlowData, ppkFlowPagedData,
      ppkStatusTag, ppkCanEdit, onPpkQuery, onPpkResetQuery, onPpkBatchDelete, onPpkDetail,
      ppkFormMode, ppkFormVisible, ppkFormRef, ppkForm, ppkFormRules, ppkLineSelectedIds, ppkDetailVisible, ppkDetailRow,
      onPpkAdd, onPpkEdit, onPpkAddLine, onPpkBatchDeleteLines, onPpkFormSave, resetPpkForm,
      EPO_ORDER_STATUSES, EPO_DOC_TYPES, EPO_PARTNER_TYPES, EPO_FLOW_STATUSES,"""

if old_ret in content:
    content = content.replace(old_ret, new_ret)
    print("✓ Return section updated")
else:
    print("✗ Return marker not found")

# ═══════════════════════════════════════════════════════════════════════════
# Save
# ═══════════════════════════════════════════════════════════════════════════

with open(FILE, "w", encoding="utf-8") as f:
    f.write(content)

print("\n✓ All changes applied. Ready for verify-demo.")
