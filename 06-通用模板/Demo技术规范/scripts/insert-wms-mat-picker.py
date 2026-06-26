#!/usr/bin/env python3
"""Add material picker dialogs to production modules (生产入库/退料/领料)."""

FILE = "/Users/yuanjie/PARA/01_Projects/20260612_系统基础_方案搭建/04-Demo原型/01-源代码/初始化系统_Demo.html"

with open(FILE, "r", encoding="utf-8") as f:
    content = f.read()

# ═══ 1. Change buttons from onXxxAddLine to onXxxOpenMatPick ═══
# 生产入库
content = content.replace(
    '<el-button type="primary" @click="onPibAddLine">选择物料</el-button>',
    '<el-button type="primary" @click="onPibOpenMatPick">选择物料</el-button>'
)
# 生产退料
content = content.replace(
    '<el-button type="primary" @click="onPrdAddLine">选择物料</el-button>',
    '<el-button type="primary" @click="onPrdOpenMatPick">选择物料</el-button>'
)
# 生产领料
content = content.replace(
    '<el-button type="primary" @click="onPpkAddLine">选择物料</el-button>',
    '<el-button type="primary" @click="onPpkOpenMatPick">选择物料</el-button>'
)
print("✓ Buttons changed to open mat pick")

# ═══ 2. Add material picker dialogs inside each add/edit dialog ═══
# Insert after the detail grid but before the footer, for each module

picker_dialog = '''
            <!-- 物料选择器 -->
            <el-dialog v-model="pibMatPickVisible" class="demo-dialog--biz" title="选择物料" width="960px" top="8vh" align-center destroy-on-close append-to-body :z-index="3500">
              <div style="display:flex;gap:8px;margin-bottom:12px;">
                <el-input v-model="pibMatPickKeyword" clearable placeholder="编码/名称/规格" style="width:260px" @keyup.enter="onPibMatPickQuery" />
                <el-button type="primary" @click="onPibMatPickQuery">查询</el-button>
              </div>
              <div class="list-body" style="padding:0;">
                <demo-vxe-grid :data="pibMatPickFiltered" :columns="PROD_MAT_PICK_COLUMNS" :selected-ids="pibMatPickSelectedIds" @update:selected-ids="pibMatPickSelectedIds = $event" max-height="380px" />
              </div>
              <template #footer>
                <el-button link type="primary" @click="pibMatPickSelectedIds = []">清除</el-button>
                <el-button @click="pibMatPickVisible = false">取消</el-button>
                <el-button type="primary" @click="onPibMatPickConfirm">确认</el-button>
              </template>
            </el-dialog>'''

# 生产入库: insert after the detail grid div, before <template #footer>
old1 = '''<div class="list-body" style="padding:0 0 8px;"><demo-vxe-grid :data="pibForm.detailLines" :columns="pibDetailColumns" :selected-ids="pibLineSelectedIds" @update:selected-ids="pibLineSelectedIds = $event" max-height="320px"><template #pib_dl_qty="{ row }"><el-input-number v-model="row.planQty" :min="0.01" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number></template><template #pib_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>'''
new1 = old1 + picker_dialog
content = content.replace(old1, new1, 1)
print("✓ PIB mat pick dialog inserted")

# 生产退料
picker_dialog2 = '''
            <!-- 物料选择器 -->
            <el-dialog v-model="prdMatPickVisible" class="demo-dialog--biz" title="选择物料" width="960px" top="8vh" align-center destroy-on-close append-to-body :z-index="3500">
              <div style="display:flex;gap:8px;margin-bottom:12px;">
                <el-input v-model="prdMatPickKeyword" clearable placeholder="编码/名称/规格" style="width:260px" @keyup.enter="onPrdMatPickQuery" />
                <el-button type="primary" @click="onPrdMatPickQuery">查询</el-button>
              </div>
              <div class="list-body" style="padding:0;">
                <demo-vxe-grid :data="prdMatPickFiltered" :columns="PROD_MAT_PICK_COLUMNS" :selected-ids="prdMatPickSelectedIds" @update:selected-ids="prdMatPickSelectedIds = $event" max-height="380px" />
              </div>
              <template #footer>
                <el-button link type="primary" @click="prdMatPickSelectedIds = []">清除</el-button>
                <el-button @click="prdMatPickVisible = false">取消</el-button>
                <el-button type="primary" @click="onPrdMatPickConfirm">确认</el-button>
              </template>
            </el-dialog>'''

old2 = '''<div class="list-body" style="padding:0 0 8px;"><demo-vxe-grid :data="prdForm.detailLines" :columns="prdDetailColumns" :selected-ids="prdLineSelectedIds" @update:selected-ids="prdLineSelectedIds = $event" max-height="320px"><template #prd_dl_qty="{ row }"><el-input-number v-model="row.planQty" :min="0.01" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number></template><template #prd_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>'''
new2 = old2 + picker_dialog2
content = content.replace(old2, new2, 1)
print("✓ PRD mat pick dialog inserted")

# 生产领料
picker_dialog3 = '''
            <!-- 物料选择器 -->
            <el-dialog v-model="ppkMatPickVisible" class="demo-dialog--biz" title="选择物料" width="960px" top="8vh" align-center destroy-on-close append-to-body :z-index="3500">
              <div style="display:flex;gap:8px;margin-bottom:12px;">
                <el-input v-model="ppkMatPickKeyword" clearable placeholder="编码/名称/规格" style="width:260px" @keyup.enter="onPpkMatPickQuery" />
                <el-button type="primary" @click="onPpkMatPickQuery">查询</el-button>
              </div>
              <div class="list-body" style="padding:0;">
                <demo-vxe-grid :data="ppkMatPickFiltered" :columns="PROD_MAT_PICK_COLUMNS" :selected-ids="ppkMatPickSelectedIds" @update:selected-ids="ppkMatPickSelectedIds = $event" max-height="380px" />
              </div>
              <template #footer>
                <el-button link type="primary" @click="ppkMatPickSelectedIds = []">清除</el-button>
                <el-button @click="ppkMatPickVisible = false">取消</el-button>
                <el-button type="primary" @click="onPpkMatPickConfirm">确认</el-button>
              </template>
            </el-dialog>'''

old3 = '''<div class="list-body" style="padding:0 0 8px;"><demo-vxe-grid :data="ppkForm.detailLines" :columns="ppkDetailColumns" :selected-ids="ppkLineSelectedIds" @update:selected-ids="ppkLineSelectedIds = $event" max-height="320px"><template #ppk_dl_qty="{ row }"><el-input-number v-model="row.planQty" :min="0.01" :precision="2" size="small" controls-position="right" style="width:100%"></el-input-number></template><template #pk_dl_dash="{ row, column }"><span>{{ row[column.field] || '—' }}</span></template></demo-vxe-grid></div>'''
new3 = old3 + picker_dialog3
content = content.replace(old3, new3, 1)
print("✓ PPK mat pick dialog inserted")

# ═══ 3. JS: Add seed materials and picker logic ═══
js_insert = r'''
    // ========== 生产模块 · 物料数据 ==========
    const SEED_PROD_MATERIALS = [
      { id:'mat-001',code:'MAT-001',name:'冷轧钢板',spec:'1.5mm',categoryName:'原材料',stockUnit:'kg',manageMethod:'条码',supplier:'深圳华强' },
      { id:'mat-002',code:'MAT-002',name:'聚乙烯薄膜',spec:'0.05mm',categoryName:'辅料',stockUnit:'卷',manageMethod:'计数',supplier:'广州联合' },
      { id:'mat-003',code:'MAT-003',name:'润滑油',spec:'工业级',categoryName:'耗材',stockUnit:'L',manageMethod:'条码',supplier:'上海精密' },
      { id:'mat-004',code:'MAT-004',name:'酒精',spec:'99.5%',categoryName:'化学品',stockUnit:'L',manageMethod:'条码',supplier:'深圳华强' },
      { id:'mat-005',code:'MAT-005',name:'氮气',spec:'99.99%',categoryName:'气体',stockUnit:'m³',manageMethod:'条码',supplier:'东莞恒达' },
      { id:'mat-006',code:'MAT-006',name:'不锈钢螺栓',spec:'M10×50',categoryName:'标准件',stockUnit:'个',manageMethod:'计数',supplier:'广州联合' },
      { id:'mat-007',code:'MAT-007',name:'密封垫圈',spec:'DN25',categoryName:'标准件',stockUnit:'个',manageMethod:'计数',supplier:'上海精密' },
      { id:'mat-008',code:'MAT-008',name:'液压油',spec:'46#',categoryName:'耗材',stockUnit:'L',manageMethod:'条码',supplier:'东莞恒达' },
    ];
    function prodMakeMaterialInfo(m) { return m ? `${m.code}/${m.name}/${m.spec}` : ''; }
    const PROD_MAT_PICK_COLUMNS = [
      { type: 'checkbox', width: 48, fixed: 'left' },
      { field: 'code', title: '物料编码', width: 130, fixed: 'left' },
      { field: 'name', title: '物料名称', width: 140 },
      { field: 'spec', title: '物料规格', width: 120 },
      { field: 'categoryName', title: '物料种类', width: 100 },
      { field: 'stockUnit', title: '库存单位', width: 90 },
      { field: 'manageMethod', title: '管理方式', width: 100 },
    ];

    // 生产入库 · 物料选择器
    const pibMatPickVisible = ref(false);
    const pibMatPickKeyword = ref('');
    const pibMatPickFilterKw = ref('');
    const pibMatPickSelectedIds = ref([]);
    const pibMatPickFiltered = computed(() => {
      const kw = pibMatPickFilterKw.value.toLowerCase();
      return SEED_PROD_MATERIALS.filter(m => !kw || m.code.toLowerCase().includes(kw) || m.name.toLowerCase().includes(kw) || m.spec.toLowerCase().includes(kw));
    });
    function onPibOpenMatPick() {
      pibMatPickKeyword.value = '';
      pibMatPickFilterKw.value = '';
      pibMatPickSelectedIds.value = [];
      pibMatPickVisible.value = true;
    }
    function onPibMatPickQuery() { pibMatPickFilterKw.value = pibMatPickKeyword.value.trim(); }
    function onPibMatPickConfirm() {
      if (!pibMatPickSelectedIds.value.length) { ElMessage.warning('请选择物料信息'); return; }
      const selected = SEED_PROD_MATERIALS.filter(m => pibMatPickSelectedIds.value.includes(m.id));
      for (const m of selected) {
        const exists = pibForm.detailLines.find(l => l.materialCode === m.code);
        if (exists) continue;
        pibForm.detailLines.push({
          id: 'pibl-' + Date.now() + '-' + Math.random().toString(36).slice(2,5),
          materialInfo: prodMakeMaterialInfo(m),
          materialCode: m.code, materialName: m.name, materialSpec: m.spec,
          unit: m.stockUnit, manageMethod: m.manageMethod,
          planPieces: 1, planQty: 1, remark: '', lineStatus: '待执行',
        });
      }
      pibMatPickVisible.value = false;
      ElMessage.success(`已添加 ${selected.length} 条物料`);
    }

    // 生产退料 · 物料选择器
    const prdMatPickVisible = ref(false);
    const prdMatPickKeyword = ref('');
    const prdMatPickFilterKw = ref('');
    const prdMatPickSelectedIds = ref([]);
    const prdMatPickFiltered = computed(() => {
      const kw = prdMatPickFilterKw.value.toLowerCase();
      return SEED_PROD_MATERIALS.filter(m => !kw || m.code.toLowerCase().includes(kw) || m.name.toLowerCase().includes(kw) || m.spec.toLowerCase().includes(kw));
    });
    function onPrdOpenMatPick() {
      prdMatPickKeyword.value = '';
      prdMatPickFilterKw.value = '';
      prdMatPickSelectedIds.value = [];
      prdMatPickVisible.value = true;
    }
    function onPrdMatPickQuery() { prdMatPickFilterKw.value = prdMatPickKeyword.value.trim(); }
    function onPrdMatPickConfirm() {
      if (!prdMatPickSelectedIds.value.length) { ElMessage.warning('请选择物料信息'); return; }
      const selected = SEED_PROD_MATERIALS.filter(m => prdMatPickSelectedIds.value.includes(m.id));
      for (const m of selected) {
        const exists = prdForm.detailLines.find(l => l.materialCode === m.code);
        if (exists) continue;
        prdForm.detailLines.push({
          id: 'prdl-' + Date.now() + '-' + Math.random().toString(36).slice(2,5),
          materialInfo: prodMakeMaterialInfo(m),
          materialCode: m.code, materialName: m.name, materialSpec: m.spec,
          unit: m.stockUnit, batchNo: '', manufacturer: m.supplier,
          prodDate: '', manageMethod: m.manageMethod,
          planPieces: 1, planQty: 1, remark: '', lineStatus: '待执行',
        });
      }
      prdMatPickVisible.value = false;
      ElMessage.success(`已添加 ${selected.length} 条物料`);
    }

    // 生产领料 · 物料选择器
    const ppkMatPickVisible = ref(false);
    const ppkMatPickKeyword = ref('');
    const ppkMatPickFilterKw = ref('');
    const ppkMatPickSelectedIds = ref([]);
    const ppkMatPickFiltered = computed(() => {
      const kw = ppkMatPickFilterKw.value.toLowerCase();
      return SEED_PROD_MATERIALS.filter(m => !kw || m.code.toLowerCase().includes(kw) || m.name.toLowerCase().includes(kw) || m.spec.toLowerCase().includes(kw));
    });
    function onPpkOpenMatPick() {
      ppkMatPickKeyword.value = '';
      ppkMatPickFilterKw.value = '';
      ppkMatPickSelectedIds.value = [];
      ppkMatPickVisible.value = true;
    }
    function onPpkMatPickQuery() { ppkMatPickFilterKw.value = ppkMatPickKeyword.value.trim(); }
    function onPpkMatPickConfirm() {
      if (!ppkMatPickSelectedIds.value.length) { ElMessage.warning('请选择物料信息'); return; }
      const selected = SEED_PROD_MATERIALS.filter(m => ppkMatPickSelectedIds.value.includes(m.id));
      for (const m of selected) {
        const exists = ppkForm.detailLines.find(l => l.materialCode === m.code);
        if (exists) continue;
        ppkForm.detailLines.push({
          id: 'ppkl-' + Date.now() + '-' + Math.random().toString(36).slice(2,5),
          materialInfo: prodMakeMaterialInfo(m),
          materialCode: m.code, materialName: m.name, materialSpec: m.spec,
          unit: m.stockUnit, manageMethod: m.manageMethod,
          planPieces: 1, planQty: 1, remark: '', lineStatus: '待执行',
        });
      }
      ppkMatPickVisible.value = false;
      ElMessage.success(`已添加 ${selected.length} 条物料`);
    }
'''

# Insert before the PIB JS section
js_marker = '    // ========== 生产入库 (productioninbound) =========='
content = content.replace(js_marker, js_insert + js_marker)
print("✓ JS picker logic inserted")

# ═══ 4. Return section: add new variables ═══
old_ret = "      onPibAdd, onPibEdit, onPibAddLine, onPibBatchDeleteLines, onPibFormSave, resetPibForm,"
new_ret = """      SEED_PROD_MATERIALS, PROD_MAT_PICK_COLUMNS,
      pibMatPickVisible, pibMatPickKeyword, pibMatPickFiltered, pibMatPickSelectedIds,
      onPibOpenMatPick, onPibMatPickQuery, onPibMatPickConfirm,
      onPibAdd, onPibEdit, onPibAddLine, onPibBatchDeleteLines, onPibFormSave, resetPibForm,"""
content = content.replace(old_ret, new_ret)
print("✓ PIB return updated")

old_ret2 = "      onPrdAdd, onPrdEdit, onPrdAddLine, onPrdBatchDeleteLines, onPrdFormSave, resetPrdForm,"
new_ret2 = """      prdMatPickVisible, prdMatPickKeyword, prdMatPickFiltered, prdMatPickSelectedIds,
      onPrdOpenMatPick, onPrdMatPickQuery, onPrdMatPickConfirm,
      onPrdAdd, onPrdEdit, onPrdAddLine, onPrdBatchDeleteLines, onPrdFormSave, resetPrdForm,"""
content = content.replace(old_ret2, new_ret2)
print("✓ PRD return updated")

old_ret3 = "      onPpkAdd, onPpkEdit, onPpkAddLine, onPpkBatchDeleteLines, onPpkFormSave, resetPpkForm,"
new_ret3 = """      ppkMatPickVisible, ppkMatPickKeyword, ppkMatPickFiltered, ppkMatPickSelectedIds,
      onPpkOpenMatPick, onPpkMatPickQuery, onPpkMatPickConfirm,
      onPpkAdd, onPpkEdit, onPpkAddLine, onPpkBatchDeleteLines, onPpkFormSave, resetPpkForm,"""
content = content.replace(old_ret3, new_ret3)
print("✓ PPK return updated")

# ═══ Save ═══
with open(FILE, "w", encoding="utf-8") as f:
    f.write(content)

print("\n✓ All mat picker changes applied.")
