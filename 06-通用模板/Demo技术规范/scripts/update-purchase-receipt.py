#!/usr/bin/env python3
"""Update 采购入库 Demo: add 3 tabs (收料通知单/入库单/流水), batch-gen, and process detail tabs."""

import re

FILE = "/Users/yuanjie/PARA/01_Projects/20260612_系统基础_方案搭建/04-Demo原型/01-源代码/初始化系统_Demo.html"

with open(FILE, "r", encoding="utf-8") as f:
    content = f.read()

# ── 1. Replace purchasereceipt template (PC) ──────────────────────────────────
old_tpl = '''        <div class="page-panel" v-else-if="currentMenu === 'purchasereceipt'">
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
                  <el-input v-model="prForm.purchaseOrderNo" placeholder="点击选择采购订单" readonly @click="prPoPickVisible = true"><template #suffix><span class="suffix-btn">选择</span></template></el-input>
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
                <el-input v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.batchNo" size="small" placeholder="请输入批号"></el-input>
                <span v-else>{{ row.batchNo || (row.manageMethod === '计数' ? '（无需填写）' : '—') }}</span>
              </template>
              <template #pr_line_prod_date="{ row }">
                <el-date-picker v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.prodDate" type="date" value-format="YYYY-MM-DD" size="small" style="width:100%"></el-date-picker>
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
                <el-input v-if="!row.readonly" v-model="row.remark" size="small" placeholder="请输入"></el-input>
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

        </div>'''

# ========== NEW TEMPLATE ==========
new_tpl = r'''        <div class="page-panel" v-else-if="currentMenu === 'purchasereceipt'">
          <div class="page-tabs">
            <el-tabs v-model="prActiveTab">
              <el-tab-pane name="receipt" label="采购收料通知单" />
              <el-tab-pane name="inbound" label="采购入库单" />
              <el-tab-pane name="flow" label="入库流水" />
            </el-tabs>
          </div>

          <!-- ===== Tab1: 采购收料通知单 ===== -->
          <template v-if="prActiveTab === 'receipt'">
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onPrQuery">
                  <el-form-item label="单号"><el-input v-model="prQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="单据状态">
                    <el-select v-model="prQuery.docStatus" clearable placeholder="全部">
                      <el-option label="全部" value="" />
                      <el-option v-for="s in PR_ORDER_STATUSES" :key="s" :label="s" :value="s" />
                    </el-select>
                  </el-form-item>
                  <el-form-item label="单据类型">
                    <el-select v-model="prQuery.docType" clearable placeholder="全部">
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
                  <el-tooltip content="列设置"><button type="button" class="icon-btn" @click="ElMessage.info('列设置')">☰</button></el-tooltip>
                  <el-tooltip content="设置"><button type="button" class="icon-btn" @click="ElMessage.info('表格设置')">⚙</button></el-tooltip>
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
          </section>
          </template>

          <!-- ===== Tab2: 采购入库单 ===== -->
          <template v-if="prActiveTab === 'inbound'">
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onPrInboundQuery">
                  <el-form-item label="入库单号"><el-input v-model="prInboundQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="单据状态">
                    <el-select v-model="prInboundQuery.docStatus" clearable placeholder="全部">
                      <el-option label="全部" value="" />
                      <el-option v-for="s in PR_ORDER_STATUSES" :key="s" :label="s" :value="s" />
                    </el-select>
                  </el-form-item>
                  <el-form-item label="关联通知/申请单号"><el-input v-model="prInboundQuery.refOrderNo" clearable placeholder="请输入" /></el-form-item>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onPrInboundQuery">查询</el-button>
                <el-button @click="onPrInboundResetQuery">重置</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info">
                <span class="list-toolbar__title">采购入库单</span>
              </div>
              <div class="list-toolbar__actions">
                <el-button @click="prInboundExport()">导出数据</el-button>
                <div class="list-toolbar__icons">
                  <el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onPrInboundQuery">⟳</button></el-tooltip>
                </div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="prInboundPagedData" :columns="prInboundColumns" :selected-ids="prInboundSelectedIds" @update:selected-ids="prInboundSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #pr_ib_status="{ row }"><span class="tag" :class="prDocStatusTag(row.docStatus)">{{ row.docStatus }}</span></template>
                <template #pr_ib_actions="{ row }">
                  <div class="row-op">
                    <el-button link type="primary" @click="onPrIbDetail(row)">详情</el-button>
                  </div>
                </template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="prInboundPage" v-model:page-size="prInboundPageSize" :total="prInboundFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="prInboundPage = 1">
                  <template #total="{ total }">共 {{ total }} 条记录</template>
                </el-pagination>
              </div>
            </div>
          </section>
          </template>

          <!-- ===== Tab3: 入库流水 ===== -->
          <template v-if="prActiveTab === 'flow'">
          <section class="query-area">
            <div class="query-area__row">
              <div class="query-area__fields">
                <el-form :inline="true" class="query-form" @keyup.enter="onPrFlowQuery">
                  <el-form-item label="入库单号"><el-input v-model="prFlowQuery.orderNo" clearable placeholder="请输入" /></el-form-item>
                  <el-form-item label="流水状态">
                    <el-select v-model="prFlowQuery.flowStatus" clearable placeholder="全部">
                      <el-option label="全部" value="" />
                      <el-option v-for="s in PR_ORDER_STATUSES" :key="s" :label="s" :value="s" />
                    </el-select>
                  </el-form-item>
                  <el-form-item label="条码号"><el-input v-model="prFlowQuery.barcode" clearable placeholder="请输入" /></el-form-item>
                </el-form>
              </div>
              <div class="query-area__actions">
                <el-button type="primary" @click="onPrFlowQuery">查询</el-button>
                <el-button @click="onPrFlowResetQuery">重置</el-button>
              </div>
            </div>
          </section>
          <section class="list-area list-area--with-bottom">
            <div class="list-toolbar">
              <div class="list-toolbar__info">
                <span class="list-toolbar__title">入库流水</span>
              </div>
              <div class="list-toolbar__actions">
                <el-button @click="ElMessage.success('导出任务已创建')">导出数据</el-button>
                <div class="list-toolbar__icons">
                  <el-tooltip content="刷新"><button type="button" class="icon-btn" @click="onPrFlowQuery">⟳</button></el-tooltip>
                </div>
              </div>
            </div>
            <div class="list-body">
              <demo-vxe-grid :data="prFlowPagedData" :columns="prFlowColumns" :selected-ids="prFlowSelectedIds" @update:selected-ids="prFlowSelectedIds = $event">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #pr_fl_status="{ row }"><span class="tag" :class="prDocStatusTag(row.flowStatus)">{{ row.flowStatus }}</span></template>
                <template #pr_fl_actions="{ row }">
                  <div class="row-op">
                    <el-button link type="primary" @click="onPrDetail(row)">详情</el-button>
                  </div>
                </template>
              </demo-vxe-grid>
              <div class="list-pager">
                <el-pagination v-model:current-page="prFlowPage" v-model:page-size="prFlowPageSize" :total="prFlowFiltered.length" :page-sizes="[10, 20, 50, 100]" layout="prev, pager, next, sizes, jumper, ->, total" @size-change="prFlowPage = 1">
                  <template #total="{ total }">共 {{ total }} 条记录</template>
                </el-pagination>
              </div>
            </div>
          </section>
          </template>

          <div class="demo-bottom-notes" style="margin-top: 12px;">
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

        <!-- 采购入库 · 新增/编辑弹窗（物料明细 + 批量生成 双 Tab） -->
        <el-dialog v-model="prFormVisible" class="demo-dialog--biz" :title="prFormMode === 'add' ? '新增' : '编辑'" width="min(96vw,1280px)" top="4vh" align-center destroy-on-close append-to-body @closed="resetPrForm">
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
                  <el-input v-model="prForm.purchaseOrderNo" placeholder="点击选择采购订单" readonly @click="prPoPickVisible = true"><template #suffix><span class="suffix-btn">选择</span></template></el-input>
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
              <el-tab-pane name="batch" label="批量生成" />
            </el-tabs>
          </div>

          <!-- 物料明细 Tab -->
          <template v-if="prFormTab === 'detail'">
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
                  <el-input v-else v-model="row[column.field]" placeholder="请选择" readonly @click="prMatPickerLineIdx = prForm.detailLines.indexOf(row); prMatPickVisible = true"></el-input>
                </template>
                <template #pr_line_plan_qty="{ row }">
                  <el-input-number v-if="!row.readonly" v-model="row.planQty" :min="0.01" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number>
                  <span v-else>{{ row.planQty || '—' }}</span>
                </template>
                <template #pr_line_plan_pieces="{ row }">
                  <el-input-number v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.planPieces" :min="0" :step="1" size="small" controls-position="right" style="width:100%"></el-input-number>
                  <span v-else>{{ row.planPieces || (row.manageMethod === '计数' ? '（不填）' : '—') }}</span>
                </template>
                <template #pr_line_batch="{ row }">
                  <el-input v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.batchNo" size="small" placeholder="请输入批号"></el-input>
                  <span v-else>{{ row.batchNo || (row.manageMethod === '计数' ? '（无需填写）' : '—') }}</span>
                </template>
                <template #pr_line_prod_date="{ row }">
                  <el-date-picker v-if="!row.readonly && row.manageMethod !== '计数'" v-model="row.prodDate" type="date" value-format="YYYY-MM-DD" size="small" style="width:100%"></el-date-picker>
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
                  <el-input v-if="!row.readonly" v-model="row.remark" size="small" placeholder="请输入"></el-input>
                  <span v-else>{{ row.remark || '—' }}</span>
                </template>
              </demo-vxe-grid>
            </div>
          </template>

          <!-- 批量生成 Tab -->
          <template v-if="prFormTab === 'batch'">
            <div class="list-toolbar" style="border-top: none; padding-top: 0;">
              <div class="list-toolbar__actions">
                <el-button type="primary" @click="onPrBatchGen">批量生成</el-button>
              </div>
            </div>
            <div class="list-body" style="padding: 0 0 8px;">
              <demo-vxe-grid :data="prForm.detailLines" :columns="prBatchLineColumns" :selected-ids="prBatchSelectedIds" @update:selected-ids="prBatchSelectedIds = $event" max-height="360px">
                <template #pr_ba_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #pr_ba_prod_date="{ row }">
                  <el-date-picker v-model="row.prodDate" type="date" value-format="YYYY-MM-DD" size="small" style="width:100%"></el-date-picker>
                </template>
                <template #pr_ba_validity="{ row }">
                  <el-select v-model="row.validity" size="small" clearable placeholder="选择" style="width:100%">
                    <el-option v-for="o in PR_VALIDITY_OPTIONS" :key="o" :label="o" :value="o" />
                  </el-select>
                </template>
                <template #pr_ba_expire="{ row }">
                  <el-date-picker v-model="row.expireDate" type="date" value-format="YYYY-MM-DD" size="small" style="width:100%"></el-date-picker>
                </template>
                <template #pr_ba_mfr="{ row }">
                  <el-select v-model="row.manufacturer" size="small" clearable placeholder="选择" style="width:100%">
                    <el-option v-for="o in PR_MFR_OPTIONS" :key="o" :label="o" :value="o" />
                  </el-select>
                </template>
                <template #pr_ba_code_count="{ row }">
                  <el-input-number v-model="row.barcodeGenCount" :min="1" :step="1" size="small" controls-position="right" style="width:100%"></el-input-number>
                </template>
                <template #pr_ba_remark="{ row }">
                  <el-input v-model="row.remark" size="small" placeholder="请输入"></el-input>
                </template>
              </demo-vxe-grid>
            </div>
          </template>

          <template #footer>
            <el-button @click="prFormVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrFormSave">确认</el-button>
          </template>
        </el-dialog>

        <!-- 采购入库 · 详情弹窗（工序1 / 工序2 双 Tab） -->
        <el-dialog v-model="prDetailVisible" class="demo-dialog--biz" title="详情" width="min(96vw,1200px)" top="4vh" align-center destroy-on-close append-to-body @closed="prDetailRow = null">
          <template v-if="prDetailRow">
            <el-descriptions :column="3" border>
              <el-descriptions-item label="单号">{{ prDetailRow.orderNo }}</el-descriptions-item>
              <el-descriptions-item label="单据状态"><span class="tag" :class="prDocStatusTag(prDetailRow.docStatus)">{{ prDetailRow.docStatus }}</span></el-descriptions-item>
              <el-descriptions-item label="单据类型">{{ prDetailRow.docType }}</el-descriptions-item>
              <el-descriptions-item label="计划执行日期">{{ prDetailRow.planExecDate || '—' }}</el-descriptions-item>
              <el-descriptions-item label="关联采购订单">{{ prDetailRow.purchaseOrderNo || '—' }}</el-descriptions-item>
              <el-descriptions-item label="供应商名称">{{ prDetailRow.supplierName || '—' }}</el-descriptions-item>
              <el-descriptions-item label="ERP单据号">{{ prDetailRow.erpDocNo || '—' }}</el-descriptions-item>
              <el-descriptions-item label="备注" :span="2">{{ prDetailRow.remark || '—' }}</el-descriptions-item>
            </el-descriptions>
            <div class="page-tabs" style="margin-top: 12px;">
              <el-tabs v-model="prDetailTab">
                <el-tab-pane name="process1" label="工序1" />
                <el-tab-pane name="process2" label="工序2" />
              </el-tabs>
            </div>
            <div class="list-body" style="padding: 0; margin-top: 8px;">
              <demo-vxe-grid v-if="prDetailTab === 'process1'" :data="prDetailRow.detailLines || []" :columns="prDetailProcess1Columns" max-height="360px">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
                <template #pr_dp_status="{ row }"><span class="tag" :class="prDocStatusTag(row.lineStatus || '待执行')">{{ row.lineStatus || '待执行' }}</span></template>
              </demo-vxe-grid>
              <demo-vxe-grid v-else :data="(prDetailRow.containerLines && prDetailRow.containerLines.length ? prDetailRow.containerLines : [{ materialInfo:prDetailRow.materialInfo, unit:prDetailRow.detailLines?.[0]?.unit, quantity:prDetailRow.detailLines?.[0]?.planQty }])" :columns="prDetailProcess2Columns" max-height="360px">
                <template #dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template>
              </demo-vxe-grid>
            </div>
          </template>
          <template #footer>
            <el-button @click="prDetailVisible = false">关闭</el-button>
          </template>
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
            <el-button link type="primary" @click="prMatPickSelectedIds = []">清除</el-button>
            <el-button @click="prMatPickVisible = false">取消</el-button>
            <el-button type="primary" @click="onPrMatPickConfirm">确认</el-button>
          </template>
        </el-dialog>

        </div>'''

# ── Apply template replacement ──
if old_tpl in content:
    content = content.replace(old_tpl, new_tpl)
    print("✓ Template replaced")
else:
    print("✗ Template marker not found – printing context for debug")
    idx = content.find('v-else-if="currentMenu === \'purchasereceipt\'"')
    if idx >= 0:
        print(f"  Found at offset {idx}, context: ...{content[idx:idx+50]}...")

# ── 2. Replace purchasereceipt JS section ────────────────────────────────────

# Find the boundaries
js_start = content.find('    // ========== 采购入库 (purchasereceipt) ==========')
js_end_marker = '\n    // ========== 采购退料 (purchasereturn) =========='
js_end = content.find(js_end_marker, js_start)

if js_start >= 0 and js_end >= 0:
    old_js = content[js_start:js_end]
    new_js = r'''    // ========== 采购入库 (purchasereceipt) ==========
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
      { no: 4, name: '管理方式为计数', desc: '批号、生产日期、有效期、生产厂家、计划件数均置灰不可填写' },
    ];

    // ── Tab1 采购收料通知单 列定义 ──
    const PR_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'pr_doc_status' } },
      { field: 'orderNo', title: '单号', width: 180 },
      { field: 'docType', title: '单据类型', width: 140 },
      { field: 'planExecDate', title: '计划执行日期', width: 140, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 240 },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'dash' } },
      { title: '操作', width: 140, fixed: 'right', slots: { default: 'pr_actions' } },
    ];
    const prColumns = PR_COLUMNS;

    // ── 新增/编辑弹窗 · 物料明细列定义 ──
    const PR_LINE_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 220, slots: { default: 'pr_ma_cell' } },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
      { field: 'planPieces', title: '计划件数', width: 110, slots: { default: 'pr_line_plan_pieces' } },
      { field: 'planQty', title: '计划数量', width: 110, slots: { default: 'pr_line_plan_qty' } },
      { field: 'remark', title: '备注', width: 160, slots: { default: 'pr_line_remark' } },
      { field: 'batchNo', title: '批号', width: 140, slots: { default: 'pr_line_batch' } },
      { field: 'prodDate', title: '生产日期', width: 140, slots: { default: 'pr_line_prod_date' } },
      { field: 'validity', title: '有效期', width: 110, slots: { default: 'pr_line_validity' } },
      { field: 'manufacturer', title: '生产厂家', width: 160, slots: { default: 'pr_line_mfr' } },
    ];
    const prLineColumns = PR_LINE_COLUMNS;

    // ── 新增/编辑弹窗 · 批量生成 Tab 列定义 ──
    const PR_BATCH_LINE_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'batchNo', title: '物料批号', width: 140 },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'archivedQty', title: '建档数量', width: 100, slots: { default: 'pr_ba_dash' } },
      { field: 'currentQty', title: '当前数量', width: 100, slots: { default: 'pr_ba_dash' } },
      { field: 'supplierName', title: '供应商信息', width: 180, slots: { default: 'pr_ba_dash' } },
      { field: 'manufacturer', title: '生产厂家', width: 160, slots: { default: 'pr_ba_mfr' } },
      { field: 'prodDate', title: '生产日期', width: 140, slots: { default: 'pr_ba_prod_date' } },
      { field: 'validity', title: '有效期', width: 110, slots: { default: 'pr_ba_validity' } },
      { field: 'expireDate', title: '失效日期', width: 140, slots: { default: 'pr_ba_expire' } },
      { field: 'barcodeGenCount', title: '条码生成个数', width: 130, slots: { default: 'pr_ba_code_count' } },
      { field: 'packSpec', title: '包装规格', width: 120, slots: { default: 'pr_ba_dash' } },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'pr_ba_remark' } },
    ];
    const prBatchLineColumns = PR_BATCH_LINE_COLUMNS;

    // ── 详情 · 工序1 列定义 ──
    const PR_DETAIL_PROCESS1_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
      { field: 'planPieces', title: '计划件数', width: 100, slots: { default: 'dash' } },
      { field: 'planQty', title: '计划数量', width: 100 },
      { field: 'completedQty', title: '已完成数量', width: 110, slots: { default: 'dash' } },
      { field: 'pendingQty', title: '未完成数量', width: 110, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'dash' } },
      { field: 'inspectionStatus', title: '检验状态', width: 100, slots: { default: 'pr_dp_status' } },
      { field: 'batchNo', title: '批号', width: 140 },
      { field: 'prodDate', title: '生产日期', width: 120, slots: { default: 'dash' } },
      { field: 'validity', title: '有效期', width: 100, slots: { default: 'dash' } },
      { field: 'manufacturer', title: '生产厂家', width: 160, slots: { default: 'dash' } },
    ];
    const prDetailProcess1Columns = PR_DETAIL_PROCESS1_COLUMNS;

    // ── 详情 · 工序2 列定义 ──
    const PR_DETAIL_PROCESS2_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'archiveType', title: '档案类型', width: 100, slots: { default: 'dash' } },
      { field: 'barcode', title: '条码号', width: 160 },
      { field: 'packNo', title: '包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'outerPackNo', title: '外包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'tankBarcode', title: '储罐条码号', width: 150, slots: { default: 'dash' } },
      { field: 'tankNo', title: '储罐编号', width: 120, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'batchNo', title: '物料批号', width: 140, slots: { default: 'dash' } },
      { field: 'totalQty', title: '总数量', width: 100 },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'originalLocation', title: '原位置', width: 120, slots: { default: 'dash' } },
      { field: 'newLocation', title: '新位置', width: 120, slots: { default: 'dash' } },
      { field: 'fillMedium', title: '充装介质', width: 100, slots: { default: 'dash' } },
      { field: 'packType', title: '包材类型', width: 100, slots: { default: 'dash' } },
      { field: 'volume', title: '容积', width: 80, slots: { default: 'dash' } },
      { field: 'useCount', title: '使用次数', width: 80, slots: { default: 'dash' } },
      { field: 'manufactureDate', title: '制造日期', width: 120, slots: { default: 'dash' } },
      { field: 'firstUseDate', title: '首次投入使用日期', width: 140, slots: { default: 'dash' } },
      { field: 'lastAnnualDate', title: '上次年检日期', width: 130, slots: { default: 'dash' } },
      { field: 'ownershipUnit', title: '产权单位', width: 150, slots: { default: 'dash' } },
      { field: 'ownershipType', title: '产权类型', width: 100, slots: { default: 'dash' } },
      { field: 'fixedAssetNo', title: '固定资产编号', width: 140, slots: { default: 'dash' } },
      { field: 'assetCreateDate', title: '资产创建日期', width: 130, slots: { default: 'dash' } },
      { field: 'emptyWeight', title: '空重', width: 80, slots: { default: 'dash' } },
      { field: 'grossWeight', title: '毛重', width: 80, slots: { default: 'dash' } },
      { field: 'valveInfo', title: '阀门信息', width: 160, slots: { default: 'dash' } },
      { field: 'lastProcessTime', title: '上次处理时间', width: 150, slots: { default: 'dash' } },
      { field: 'dedicatedCustomer', title: '专供客户', width: 120, slots: { default: 'dash' } },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'dash' } },
    ];
    const prDetailProcess2Columns = PR_DETAIL_PROCESS2_COLUMNS;

    // ── Tab2 采购入库单 列定义 ──
    const PR_INBOUND_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'docStatus', title: '单据状态', width: 100, slots: { default: 'pr_ib_status' } },
      { field: 'orderNo', title: '出/入库单号', width: 170 },
      { field: 'refOrderNo', title: '关联通知/申请单号', width: 180 },
      { field: 'docType', title: '单据类型', width: 140 },
      { field: 'erpDocNo', title: 'ERP单据号', width: 160, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'completedPieces', title: '已完成件数', width: 110, slots: { default: 'dash' } },
      { field: 'completedQty', title: '已完成数量', width: 110, slots: { default: 'dash' } },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'dash' } },
      { field: 'operateTime', title: '操作时间', width: 170, slots: { default: 'dash' } },
      { field: 'operateUser', title: '操作人', width: 120, slots: { default: 'dash' } },
      { field: 'purchaseOrderNo', title: '关联采购订单', width: 170, slots: { default: 'dash' } },
      { field: 'supplierName', title: '供应商名称', width: 180, slots: { default: 'dash' } },
      { title: '操作', width: 100, fixed: 'right', slots: { default: 'pr_ib_actions' } },
    ];
    const prInboundColumns = PR_INBOUND_COLUMNS;

    // ── Tab3 入库流水 列定义 ──
    const PR_FLOW_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'seq', title: '序号', width: 60, type: 'seq', fixed: 'left' },
      { field: 'orderNo', title: '入库单号', width: 170 },
      { field: 'flowStatus', title: '流水状态', width: 100, slots: { default: 'pr_fl_status' } },
      { field: 'currentProcess', title: '当前工序', width: 120, slots: { default: 'dash' } },
      { field: 'checkResult', title: '检查结果', width: 100, slots: { default: 'dash' } },
      { field: 'archiveType', title: '档案类型', width: 100, slots: { default: 'dash' } },
      { field: 'barcode', title: '条码号', width: 170 },
      { field: 'packNo', title: '包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'outerPackNo', title: '外包材编号', width: 140, slots: { default: 'dash' } },
      { field: 'materialInfo', title: '物料信息', width: 200 },
      { field: 'batchNo', title: '物料批号', width: 140, slots: { default: 'dash' } },
      { field: 'totalQty', title: '总数量', width: 100 },
      { field: 'unit', title: '库存单位', width: 100 },
      { field: 'remark', title: '备注', width: 140, slots: { default: 'dash' } },
      { title: '操作', width: 100, fixed: 'right', slots: { default: 'pr_fl_actions' } },
    ];
    const prFlowColumns = PR_FLOW_COLUMNS;

    // ── 采购订单选择器列 ──
    const PR_PO_PICK_COLUMNS = [
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'orderNo', title: '订单号', width: 180 },
      { field: 'docStatus', title: '状态', width: 100, slots: { default: 'po_status_tag' } },
      { field: 'supplierName', title: '供应商', width: 200 },
      { field: 'planExecDate', title: '计划执行日期', width: 130 },
    ];

    // ── 物料选择器列 ──
    const PR_MAT_PICK_COLUMNS = [
      { field: 'id', type: 'checkbox', width: 48 },
      { field: 'seq', title: '序号', width: 60, type: 'seq' },
      { field: 'materialInfo', title: '物料信息', width: 240 },
      { field: 'unit', title: '库存单位', width: 120 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
    ];

    // ── 辅助函数 ──
    function buildPrEmptyDetailLine(seed) {
      return {
        id: `prl-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
        materialInfo: seed.materialInfo || '',
        unit: seed.unit || 'kg',
        manageMethod: seed.manageMethod || '条码',
        planPieces: seed.planPieces || null,
        planQty: seed.planQty || 0,
        remark: seed.remark || '',
        batchNo: seed.batchNo || '',
        prodDate: seed.prodDate || new Date().toISOString().slice(0, 10),
        validity: seed.validity || '',
        manufacturer: seed.manufacturer || '',
        archivedQty: seed.archivedQty || null,
        currentQty: seed.currentQty || null,
        supplierName: seed.supplierName || '',
        expireDate: seed.expireDate || '',
        barcodeGenCount: seed.barcodeGenCount || 1,
        packSpec: seed.packSpec || '',
        completedQty: 0,
        pendingQty: seed.planQty || 0,
        inspectionStatus: '',
        lineStatus: '待执行',
        readonly: false,
      };
    }

    // ── 种子数据（Tab1 采购收料通知单，≥5 条，覆盖全部状态）──
    const SEED_PR_ORDERS = [
      {
        id: 'pr-001',
        orderNo: 'RKTZ20240105001',
        docStatus: '已完成',
        docType: '采购入库通知',
        planExecDate: '2024-01-10',
        purchaseOrderNo: 'PO20240105001',
        supplierName: '深圳华强电子有限公司',
        erpDocNo: 'ERP20240105001',
        materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料',
        remark: '首批到货通知',
        createdAt: '2024-01-05 10:00:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料', unit: 'kg', manageMethod: '条码', planPieces: 10, planQty: 500, batchNo: 'LOT20240101', remark: '首批到货', completedQty: 500, pendingQty: 0, inspectionStatus: '合格', lineStatus: '已完成' }),
          buildPrEmptyDetailLine({ materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', unit: '卷', manageMethod: '计数', planQty: 200, batchNo: '', remark: '', completedQty: 200, pendingQty: 0, inspectionStatus: '合格', lineStatus: '已完成' }),
        ],
      },
      {
        id: 'pr-002',
        orderNo: 'RKTZ20240106002',
        docStatus: '执行中',
        docType: '采购入库通知',
        planExecDate: '2024-01-12',
        purchaseOrderNo: 'PO20240106002',
        supplierName: '广州联合包装材料',
        erpDocNo: '',
        materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料',
        remark: '紧急领料',
        createdAt: '2024-01-06 14:30:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', unit: '卷', manageMethod: '计数', planQty: 300, batchNo: '', remark: '紧急领料', completedQty: 150, pendingQty: 150, inspectionStatus: '', lineStatus: '执行中' }),
        ],
      },
      {
        id: 'pr-003',
        orderNo: 'RKTZ20240107003',
        docStatus: '待执行',
        docType: '采购入库通知',
        planExecDate: '2024-01-15',
        purchaseOrderNo: 'PO20240107003',
        supplierName: '上海精密机械制造',
        erpDocNo: '',
        materialInfo: 'MAT-003/润滑油/工业级/耗材',
        remark: '',
        createdAt: '2024-01-07 09:00:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-003/润滑油/工业级/耗材', unit: 'L', manageMethod: '条码', planPieces: 5, planQty: 100, batchNo: '', remark: '', completedQty: 0, pendingQty: 100 }),
          buildPrEmptyDetailLine({ materialInfo: 'MAT-004/酒精/99.5%/化学品', unit: 'L', manageMethod: '条码', planPieces: 3, planQty: 50, batchNo: '', remark: '', completedQty: 0, pendingQty: 50 }),
        ],
      },
      {
        id: 'pr-004',
        orderNo: 'RKTZ20240108004',
        docStatus: '已关闭',
        docType: '采购入库通知',
        planExecDate: '2024-01-18',
        purchaseOrderNo: 'PO20240108004',
        supplierName: '东莞恒达物料供应',
        erpDocNo: 'ERP20240109005',
        materialInfo: 'MAT-005/氮气/99.99%/气体',
        remark: '客户退回',
        createdAt: '2024-01-08 16:00:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-005/氮气/99.99%/气体', unit: 'm³', manageMethod: '条码', planPieces: 2, planQty: 1000, batchNo: 'LOT20240105', remark: '客户退回', completedQty: 200, pendingQty: 800, inspectionStatus: '不合格', lineStatus: '已关闭' }),
        ],
      },
      {
        id: 'pr-005',
        orderNo: 'RKTZ20240109005',
        docStatus: '待执行',
        docType: '采购入库通知',
        planExecDate: '2024-01-20',
        purchaseOrderNo: 'PO20240109005',
        supplierName: '深圳华强电子有限公司',
        erpDocNo: '',
        materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料',
        remark: '跨仓调拨',
        createdAt: '2024-01-09 11:00:00',
        detailLines: [
          buildPrEmptyDetailLine({ materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料', unit: 'kg', manageMethod: '条码', planPieces: 8, planQty: 400, batchNo: '', remark: '跨仓调拨', completedQty: 0, pendingQty: 400 }),
        ],
      },
    ];

    // ── 种子数据（Tab2 采购入库单）──
    const SEED_PR_INBOUND = [
      { id: 'prib-001', orderNo: 'CRK-2024-001', refOrderNo: 'RKTZ20240105001', docStatus: '已完成', docType: '采购入库通知', erpDocNo: 'ERP20240105001', materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料', completedPieces: 10, completedQty: 500, unit: 'kg', remark: '', operateTime: '2024-01-11 09:30:00', operateUser: '张伟', purchaseOrderNo: 'PO20240105001', supplierName: '深圳华强电子有限公司', createdAt: '2024-01-11 09:30:00' },
      { id: 'prib-002', orderNo: 'CRK-2024-002', refOrderNo: 'RKTZ20240106002', docStatus: '执行中', docType: '采购入库通知', erpDocNo: '', materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', completedPieces: null, completedQty: 150, unit: '卷', remark: '', operateTime: '2024-01-12 14:00:00', operateUser: '李丽', purchaseOrderNo: 'PO20240106002', supplierName: '广州联合包装材料', createdAt: '2024-01-12 14:00:00' },
      { id: 'prib-003', orderNo: 'CRK-2024-003', refOrderNo: 'RKTZ20240107003', docStatus: '待执行', docType: '采购入库通知', erpDocNo: '', materialInfo: 'MAT-003/润滑油/工业级/耗材', completedPieces: null, completedQty: 0, unit: 'L', remark: '', operateTime: '', operateUser: '', purchaseOrderNo: 'PO20240107003', supplierName: '上海精密机械制造', createdAt: '2024-01-13 08:00:00' },
      { id: 'prib-004', orderNo: 'CRK-2024-004', refOrderNo: 'RKTZ20240108004', docStatus: '已关闭', docType: '采购入库通知', erpDocNo: 'ERP20240109005', materialInfo: 'MAT-005/氮气/99.99%/气体', completedPieces: 2, completedQty: 200, unit: 'm³', remark: '关闭', operateTime: '2024-01-19 17:00:00', operateUser: '王强', purchaseOrderNo: 'PO20240108004', supplierName: '东莞恒达物料供应', createdAt: '2024-01-19 17:00:00' },
      { id: 'prib-005', orderNo: 'CRK-2024-005', refOrderNo: 'RKTZ20240105001', docStatus: '已完成', docType: '采购入库通知', erpDocNo: 'ERP20240105001', materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', completedPieces: null, completedQty: 200, unit: '卷', remark: '', operateTime: '2024-01-11 10:00:00', operateUser: '张伟', purchaseOrderNo: 'PO20240105001', supplierName: '深圳华强电子有限公司', createdAt: '2024-01-11 10:00:00' },
    ];

    // ── 种子数据（Tab3 入库流水）──
    const SEED_PR_FLOW = [
      { id: 'prfl-001', orderNo: 'CRK-2024-001', flowStatus: '已完成', currentProcess: '入库上架', checkResult: '合格', archiveType: '钢瓶', barcode: 'TM20240105001', packNo: 'WH-A01', outerPackNo: '', materialInfo: 'MAT-001/冷轧钢板/1.5mm/原材料', batchNo: 'LOT20240101', totalQty: 500, unit: 'kg', remark: '', createdAt: '2024-01-11 09:30:00' },
      { id: 'prfl-002', orderNo: 'CRK-2024-001', flowStatus: '已完成', currentProcess: '入库上架', checkResult: '合格', archiveType: '纸箱', barcode: 'TM20240106002', packNo: 'WH-A02', outerPackNo: '', materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', batchNo: '', totalQty: 200, unit: '卷', remark: '', createdAt: '2024-01-11 10:00:00' },
      { id: 'prfl-003', orderNo: 'CRK-2024-002', flowStatus: '执行中', currentProcess: '质量检验', checkResult: '—', archiveType: '纸箱', barcode: 'TM20240107003', packNo: 'WH-B01', outerPackNo: '', materialInfo: 'MAT-002/聚乙烯薄膜/0.05mm/辅料', batchNo: '', totalQty: 150, unit: '卷', remark: '', createdAt: '2024-01-12 14:00:00' },
      { id: 'prfl-004', orderNo: 'CRK-2024-003', flowStatus: '待执行', currentProcess: '待收货', checkResult: '—', archiveType: '桶', barcode: 'TM20240108004', packNo: 'WH-C03', outerPackNo: '', materialInfo: 'MAT-003/润滑油/工业级/耗材', batchNo: '', totalQty: 100, unit: 'L', remark: '', createdAt: '2024-01-13 08:00:00' },
      { id: 'prfl-005', orderNo: 'CRK-2024-004', flowStatus: '已关闭', currentProcess: '入库完成', checkResult: '不合格', archiveType: '钢瓶', barcode: 'TM20240109005', packNo: 'WH-D04', outerPackNo: 'OW-001', materialInfo: 'MAT-005/氮气/99.99%/气体', batchNo: 'LOT20240105', totalQty: 200, unit: 'm³', remark: '检验不合格关闭', createdAt: '2024-01-19 17:00:00' },
    ];

    // ── Tab1 收料通知单 响 应 式 状态 ──
    const prTableData = usePersistedRef('purchaseReceiptOrders', SEED_PR_ORDERS);
    const prActiveTab = ref('receipt');
    const prDetailVisible = ref(false);
    const prDetailRow = ref(null);
    const prDetailTab = ref('process1');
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

    // ── Tab2 采购入库单 响 应 式 状态 ──
    const prInboundData = usePersistedRef('purchaseInboundOrders', SEED_PR_INBOUND);
    const prInboundQuery = reactive({ orderNo: '', docStatus: '', refOrderNo: '' });
    const prInboundSelectedIds = ref([]);
    const prInboundPage = ref(1);
    const prInboundPageSize = ref(10);
    const prInboundFiltered = computed(() => prInboundData.value.filter((r) => {
      if (prInboundQuery.orderNo && !(r.orderNo || '').includes(prInboundQuery.orderNo.trim())) return false;
      if (prInboundQuery.docStatus && r.docStatus !== prInboundQuery.docStatus) return false;
      if (prInboundQuery.refOrderNo && !(r.refOrderNo || '').includes(prInboundQuery.refOrderNo.trim())) return false;
      return true;
    }).sort((a, b) => (b.createdAt || '').localeCompare(a.createdAt || '')));
    const prInboundPagedData = computed(() => {
      const start = (prInboundPage.value - 1) * prInboundPageSize.value;
      return prInboundFiltered.value.slice(start, start + prInboundPageSize.value);
    });

    // ── Tab3 入库流水 响 应 式 状态 ──
    const prFlowData = usePersistedRef('purchaseFlowRecords', SEED_PR_FLOW);
    const prFlowQuery = reactive({ orderNo: '', flowStatus: '', barcode: '' });
    const prFlowSelectedIds = ref([]);
    const prFlowPage = ref(1);
    const prFlowPageSize = ref(10);
    const prFlowFiltered = computed(() => prFlowData.value.filter((r) => {
      if (prFlowQuery.orderNo && !(r.orderNo || '').includes(prFlowQuery.orderNo.trim())) return false;
      if (prFlowQuery.flowStatus && r.flowStatus !== prFlowQuery.flowStatus) return false;
      if (prFlowQuery.barcode && !(r.barcode || '').includes(prFlowQuery.barcode.trim())) return false;
      return true;
    }).sort((a, b) => (b.createdAt || '').localeCompare(a.createdAt || '')));
    const prFlowPagedData = computed(() => {
      const start = (prFlowPage.value - 1) * prFlowPageSize.value;
      return prFlowFiltered.value.slice(start, start + prFlowPageSize.value);
    });

    // ── 公共函数 ──
    function prDocStatusTag(s) {
      if (s === '待执行') return 'tag-gr';
      if (s === '执行中') return 'tag-o';
      if (s === '已完成') return 'tag-g';
      if (s === '已关闭') return 'tag-w';
      return 'tag-gr';
    }
    function prCanEdit(row) { return row && row.docStatus === '待执行'; }
    function poStatusTagClass(s) {
      if (s === '待执行') return 'tag-gr';
      if (s === '执行中') return 'tag-o';
      if (s === '已完成') return 'tag-g';
      return 'tag-w';
    }

    // ── Tab1 查询与操作 ──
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
    function onPrDetail(row) {
      prDetailRow.value = JSON.parse(JSON.stringify(row));
      prDetailTab.value = 'process1';
      prDetailVisible.value = true;
    }

    // ── Tab2 查询与操作 ──
    function onPrInboundQuery() { prInboundPage.value = 1; }
    function onPrInboundResetQuery() {
      Object.assign(prInboundQuery, { orderNo: '', docStatus: '', refOrderNo: '' });
      prInboundPage.value = 1;
      prInboundSelectedIds.value = [];
    }
    function prInboundExport() {
      ElMessage.success('导出任务已创建，请稍后在下载中心查看');
    }
    function onPrIbDetail(row) {
      prDetailRow.value = JSON.parse(JSON.stringify(row));
      prDetailTab.value = 'process1';
      prDetailVisible.value = true;
    }

    // ── Tab3 查询与操作 ──
    function onPrFlowQuery() { prFlowPage.value = 1; }
    function onPrFlowResetQuery() {
      Object.assign(prFlowQuery, { orderNo: '', flowStatus: '', barcode: '' });
      prFlowPage.value = 1;
      prFlowSelectedIds.value = [];
    }

    // ── 新增/编辑 ──
    const prFormMode = ref('add');
    const prFormVisible = ref(false);
    const prFormRef = ref(null);
    const prForm = reactive({ id: '', orderNo: '', docType: '采购入库通知', planExecDate: '', purchaseOrderNo: '', supplierName: '', remark: '', detailLines: [] });
    const prFormTab = ref('detail');
    const prFormRules = { docType: [{ required: true, message: '请选择单据类型', trigger: 'change' }], purchaseOrderNo: [{ required: true, message: '请选择关联采购订单', trigger: 'change' }] };
    const prLineSelectedIds = ref([]);
    const prBatchSelectedIds = ref([]);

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
      return SEED_PR_ORDERS.find((o) => o.purchaseOrderNo === prForm.purchaseOrderNo)
        ? SEED_PR_ORDERS.filter((o) => o.purchaseOrderNo === prForm.purchaseOrderNo).flatMap((o) => (o.detailLines || []).map((l) => ({
            id: l.id || `ml-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
            materialInfo: l.materialInfo,
            unit: l.unit,
            manageMethod: l.manageMethod,
          })))
        : [];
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
    function onPrBatchGen() {
      if (!prBatchSelectedIds.value.length) { ElMessage.warning('请先勾选需批量生成的行'); return; }
      ElMessage.success('批量生成流水码成功');
      prBatchSelectedIds.value = [];
    }

    function onPrAdd() {
      prFormMode.value = 'add';
      prFormTab.value = 'detail';
      Object.assign(prForm, { id: '', orderNo: '', docType: '采购入库通知', planExecDate: '', purchaseOrderNo: '', supplierName: '', remark: '', detailLines: [] });
      prFormVisible.value = true;
    }
    function onPrEdit(row) {
      prFormMode.value = 'edit';
      prFormTab.value = 'detail';
      const src = JSON.parse(JSON.stringify(row));
      Object.assign(prForm, { id: src.id, orderNo: src.orderNo, docType: src.docType, planExecDate: src.planExecDate || '', purchaseOrderNo: src.purchaseOrderNo || '', supplierName: src.supplierName || '', remark: src.remark || '', detailLines: (src.detailLines || []).map((l) => ({ ...l, readonly: false })) });
      prFormVisible.value = true;
    }
    function onPrFormSave() {
      prFormRef.value && prFormRef.value.validate((valid) => {
        if (!valid) return;
        if (!prForm.detailLines.length) { ElMessage.warning('请至少添加一行物料明细'); return; }
        if (prForm.detailLines.some((l) => (l.planQty || 0) <= 0)) { ElMessage.warning('明细行计划数量必须大于 0'); return; }
        const payload = JSON.parse(JSON.stringify(prForm));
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
      prBatchSelectedIds.value = [];
      prFormRef.value && prFormRef.value.resetFields();
    }'''

    content = content[:js_start] + new_js + content[js_end:]
    print("✓ JS replaced")
else:
    print("✗ JS markers not found")

# ── 3. Remove purchasereceipt/purchasereturn from QUALITY_MENU_KEYS ──
old_quality = "const QUALITY_MENU_KEYS = ['inspectdoc', 'extrasample', 'pendingsample', 'sampleledger', 'dataentrybysample', 'purchasereceipt', 'purchasereturn'];"
new_quality = "const QUALITY_MENU_KEYS = ['inspectdoc', 'extrasample', 'pendingsample', 'sampleledger', 'dataentrybysample'];"
if old_quality in content:
    content = content.replace(old_quality, new_quality)
    print("✓ QUALITY_MENU_KEYS fixed")
else:
    print("✗ QUALITY_MENU_KEYS not found for exact match, searching...")
    idx = content.find("QUALITY_MENU_KEYS")
    if idx >= 0:
        end = content.find("\n", idx)
        print(f"  Found: {content[idx:end]}")

# ── 4. Update return section ──
old_return = """      PR_ORDER_STATUSES, PR_DOC_TYPES, PR_STATUS_REMARKS, PR_FUNC_REMARKS,
      prActiveTab, prFormVisible, prDetailVisible, prDetailRow,
      prColumns, prLineColumns, prDetailLineColumns, PR_PO_PICK_COLUMNS, PR_MAT_PICK_COLUMNS,
      prQueryExpanded, prQuery, prSelectedIds, prPage, prPageSize, prFiltered, prPagedData,
      prFormMode, prFormRef, prForm, prFormRules, prFormTab, prLineSelectedIds,
      prPoPickVisible, prPoPickRows, prPoPickSelected, prMatPickVisible, prMatPickRows, prMatPickSelectedIds,
      prDocStatusTag, prCanEdit, poStatusTagClass,
      onPrQuery, onPrPageSizeChange, onPrResetQuery, onPrExport, onPrBatchDelete, onPrDetail,
      onPrAdd, onPrEdit, onPrFormSave, resetPrForm,
      onPrPoPickConfirm, onPrMatPickConfirm, onPrAddLine, onPrBatchDeleteLines,"""

new_return = """      PR_ORDER_STATUSES, PR_DOC_TYPES, PR_STATUS_REMARKS, PR_FUNC_REMARKS,
      prActiveTab, prFormVisible, prDetailVisible, prDetailRow, prDetailTab,
      prColumns, prLineColumns, prBatchLineColumns, prDetailProcess1Columns, prDetailProcess2Columns,
      prInboundColumns, prFlowColumns, PR_PO_PICK_COLUMNS, PR_MAT_PICK_COLUMNS,
      prQueryExpanded, prQuery, prSelectedIds, prPage, prPageSize, prFiltered, prPagedData,
      prInboundQuery, prInboundSelectedIds, prInboundPage, prInboundPageSize, prInboundFiltered, prInboundPagedData,
      prFlowQuery, prFlowSelectedIds, prFlowPage, prFlowPageSize, prFlowFiltered, prFlowPagedData,
      prFormMode, prFormRef, prForm, prFormRules, prFormTab, prLineSelectedIds, prBatchSelectedIds,
      prPoPickVisible, prPoPickRows, prPoPickSelected, prMatPickVisible, prMatPickRows, prMatPickSelectedIds,
      prDocStatusTag, prCanEdit, poStatusTagClass,
      onPrQuery, onPrPageSizeChange, onPrResetQuery, onPrExport, onPrBatchDelete, onPrDetail,
      onPrAdd, onPrEdit, onPrFormSave, resetPrForm,
      onPrPoPickConfirm, onPrMatPickConfirm, onPrAddLine, onPrBatchDeleteLines, onPrBatchGen,
      onPrInboundQuery, onPrInboundResetQuery, prInboundExport, onPrIbDetail,
      onPrFlowQuery, onPrFlowResetQuery,"""

if old_return in content:
    content = content.replace(old_return, new_return)
    print("✓ Return section updated")
else:
    print("✗ Return section not found for exact match")

# ── 5. Save ──
with open(FILE, "w", encoding="utf-8") as f:
    f.write(content)

print("\n✓ All replacements applied. Running verify-demo...")
