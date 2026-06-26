// ── SPC资料 · 种子数据与常量 ──
const SPC_SIGMA_OPTIONS = ['样本标准差：STDEV.S', '标准法(AIAG)', '整体标准差：STDEV.P'];

const SPCR_DATA_REMARKS = [
  { no: 1, name: '数据源', desc: '系统固定，8 行内容（页面展示 9 行，含递增/递减变体）。' },
  { no: 2, name: '现行名称', desc: '系统中所有判异规则相关的内容，使用「现行名称」展示。' },
  { no: 3, name: 'n/m 数据输入类型', desc: 'n、m 均控制为正整数。' },
];
const SPCR_FUNC_REMARKS = [
  { no: 1, name: '编辑', desc: '提交编辑后，相应修改现行名称，系统 SPC 计算逻辑也需跟着设置的值相应调整。' },
  { no: 2, name: 'SPC 异常点', desc: 'SPC 判异使用放宽规则，如 6 递增只将第 6 个点异常显示；所有规则同理（2/3A、4/5C、6连串、8缺C、9单侧、14交替、15全C）。' },
];

const SPCIA_DATA_REMARKS = [
  { no: 1, name: '唯一性', desc: '授权编码、授权名称均唯一；同检验方案+检验项+授权规则不可重复，唯一。' },
  { no: 2, name: '列表排序', desc: '默认按照创建时间倒序。' },
  { no: 3, name: '启用状态', desc: '启用：可正常使用；禁用：该行数据禁用。' },
];
const SPCIA_FUNC_REMARKS = [
  { no: 1, name: '删除', desc: '若该数据存在被其他位置引用的数据，不可删除，给出提示：此数据正在使用，不可删除。' },
];

const SPCCA_DATA_REMARKS = SPCIA_DATA_REMARKS;
const SPCCA_FUNC_REMARKS = SPCIA_FUNC_REMARKS;

const SPCIQ_DATA_REMARKS = [
  { no: 1, name: '唯一性', desc: '方案编码、方案名称输入唯一（原型占位「输入,唯一」）。' },
];
const SPCIQ_FUNC_REMARKS = [
  { no: 1, name: '复制', desc: '逻辑与新增一致；反写数据；唯一项清空不复制。' },
  { no: 2, name: '批量删除', desc: '多选批量删除；需勾选。' },
  { no: 3, name: '物料校验', desc: '校验条件配置列表内物料唯一，否则不可确定。' },
  { no: 4, name: '导入导出', desc: '基线导入导出能力；须配置导入模板后方可下载。' },
];

const SPCCQ_DATA_REMARKS = SPCIQ_DATA_REMARKS;
const SPCCQ_FUNC_REMARKS = SPCIQ_FUNC_REMARKS;

const SPCS_FUNC_REMARKS = [
  { no: 1, name: '公式应用范围', desc: '设置后：系统内的 [检验数据台账]、[SPC统计]、[控制线变更] 全部使用该公式计算 σ、CL、UCL、LCL、Ca、Cp、CPU、CPL、CPK、CPK等级。' },
  { no: 2, name: '公式沿用下图', desc: '页面展示/附件《SPC各类指标计算公式》，含标准法(AIAG)、STDEV.S、STDEV.P 三类说明。' },
  { no: 3, name: '附件', desc: '支持点击预览/下载，将公式文件生成附件展示。' },
  { no: 4, name: '确定变更', desc: '点击后持久化配置；影响后续所有相关指标计算。' },
];

const SPCR_COLUMNS = [
  { field: 'ruleName', title: '规则名称', minWidth: 120 },
  { field: 'basis', title: '规则依据', minWidth: 320 },
  { field: 'currentName', title: '现行名称', minWidth: 120 },
  { field: 'currentRule', title: '现行规则', minWidth: 360 },
  { field: '_actions', title: '操作', width: 88, slots: { default: 'row_actions' } },
];

const SPCIA_COLUMNS = [
  { type: 'checkbox', width: 48 },
  { field: 'code', title: '授权编码', minWidth: 120 },
  { field: 'name', title: '授权名称', minWidth: 140 },
  { field: 'rulesDisplay', title: '授权规则', minWidth: 180, slots: { default: 'dash' } },
  { field: 'plansDisplay', title: '授权检验方案', minWidth: 180, slots: { default: 'dash' } },
  { field: 'remark', title: '备注', minWidth: 100, slots: { default: 'dash' } },
  { field: 'enableStatus', title: '启用状态', width: 96, slots: { default: 'enable_status_tag' } },
  { field: 'createdBy', title: '创建人', width: 100 },
  { field: 'createdAt', title: '创建时间', width: 148 },
  { field: '_actions', title: '操作', width: 72, slots: { default: 'row_actions' } },
];

const SPCIA_ITEM_COLUMNS = [
  { type: 'checkbox', width: 48, fixed: 'left' },
  { field: 'planName', title: '所属方案', minWidth: 100, showOverflow: true },
  { field: 'code', title: '检验项编码', width: 96 },
  { field: 'name', title: '检验项名称', minWidth: 88, showOverflow: true },
  { field: 'inspectCategory', title: '所属检验类', width: 96, showOverflow: true },
  { field: 'unitDisplay', title: '检验项单位', width: 88 },
];

const SPCIA_PLAN_COLUMNS = [
  { field: 'planCheck', width: 48, title: ' ', align: 'center', slots: { default: 'spcia_plan_check' } },
  { type: 'seq', width: 52, title: '序号' },
  { field: 'name', title: '方案名称', minWidth: 100, showOverflow: true },
  { field: 'planCategory', title: '方案类型', width: 108, showOverflow: true },
  { field: 'selectedCount', title: '已选择', width: 72, align: 'center', formatter: ({ cellValue }) => (cellValue == null || cellValue === '' ? 0 : cellValue) },
];

const SPCCA_COLUMNS = [
  { type: 'checkbox', width: 48 },
  { field: 'code', title: '授权编码', minWidth: 120 },
  { field: 'name', title: '授权名称', minWidth: 140 },
  { field: 'rulesDisplay', title: '授权规则', minWidth: 180, slots: { default: 'dash' } },
  { field: 'plansDisplay', title: '授权采集方案', minWidth: 180, slots: { default: 'dash' } },
  { field: 'remark', title: '备注', minWidth: 100, slots: { default: 'dash' } },
  { field: 'enableStatus', title: '启用状态', width: 96, slots: { default: 'enable_status_tag' } },
  { field: 'createdBy', title: '创建人', width: 100 },
  { field: 'createdAt', title: '创建时间', width: 148 },
  { field: '_actions', title: '操作', width: 72, slots: { default: 'row_actions' } },
];

const SPCIQ_COLUMNS = [
  { type: 'checkbox', width: 48 },
  { field: 'code', title: 'SPC查询方案编码', minWidth: 160 },
  { field: 'name', title: 'SPC查询方案名称', minWidth: 180 },
  { field: 'remark', title: '备注', minWidth: 120, slots: { default: 'dash' } },
  { field: 'createdBy', title: '创建人', width: 100 },
  { field: 'createdAt', title: '创建时间', width: 148 },
  { field: '_actions', title: '操作', width: 120, slots: { default: 'row_actions' } },
];

const SPCCQ_COLUMNS = [...SPCIQ_COLUMNS];

const SPC_RULE_DEFS = [
  { id: 'spcr-1', ruleName: '1界外', basis: '1个点落在[m]倍σ区以外', ruleType: 'outer', defaultM: 3 },
  { id: 'spcr-2', ruleName: '[m]/[n]A', basis: '连续[n]点中有[m]个点落在中心线同一侧的σ区以外', ruleType: 'mnA', defaultN: 3, defaultM: 2 },
  { id: 'spcr-3', ruleName: '[m]/[n]C', basis: '连续[n]点有[m]点在中心线同一侧的σ区以外', ruleType: 'mnC', defaultN: 5, defaultM: 4 },
  { id: 'spcr-4', ruleName: '[n]递增', basis: '连续[n]点递增', ruleType: 'increase', defaultN: 6 },
  { id: 'spcr-5', ruleName: '[n]递减', basis: '连续[n]点递减', ruleType: 'decrease', defaultN: 6 },
  { id: 'spcr-6', ruleName: '[n]缺C', basis: '连续[n]点在中心线两侧且无一在σ区内', ruleType: 'lackC', defaultN: 8 },
  { id: 'spcr-7', ruleName: '[n]单侧', basis: '连续[n]点落在中心线同一侧', ruleType: 'single', defaultN: 9 },
  { id: 'spcr-8', ruleName: '[n]交替', basis: '连续[n]个点中相邻点交替上下', ruleType: 'alternate', defaultN: 14 },
  { id: 'spcr-9', ruleName: '[n]全C', basis: '连续[n]点落在中心线两侧的σ区内', ruleType: 'fullC', defaultN: 15 },
];

function computeSpcRuleDisplay(def, n, m) {
  const nn = Number(n);
  const mm = Number(m);
  switch (def.ruleType) {
    case 'outer':
      return { currentName: '1界外', currentRule: `1个点落在${mm}倍σ区以外` };
    case 'mnA':
      return { currentName: `${mm}/${nn}A`, currentRule: `连续${nn}点中有${mm}个点落在中心线同一侧的σ区以外` };
    case 'mnC':
      return { currentName: `${mm}/${nn}C`, currentRule: `连续${nn}点有${mm}点在中心线同一侧的σ区以外` };
    case 'increase':
      return { currentName: `${nn}递增`, currentRule: `连续${nn}点递增` };
    case 'decrease':
      return { currentName: `${nn}递减`, currentRule: `连续${nn}点递减` };
    case 'lackC':
      return { currentName: `${nn}缺C`, currentRule: `连续${nn}点在中心线两侧且无一在σ区内` };
    case 'single':
      return { currentName: `${nn}单侧`, currentRule: `连续${nn}点落在中心线同一侧` };
    case 'alternate':
      return { currentName: `${nn}交替`, currentRule: `连续${nn}个点中相邻点交替上下` };
    case 'fullC':
      return { currentName: `${nn}全C`, currentRule: `连续${nn}点落在中心线两侧的σ区内` };
    default:
      return { currentName: def.ruleName, currentRule: def.basis };
  }
}

function buildSeedSpcRules() {
  return SPC_RULE_DEFS.map((def) => {
    const n = def.defaultN ?? null;
    const m = def.defaultM ?? null;
    const { currentName, currentRule } = computeSpcRuleDisplay(def, n, m);
    return { ...def, n, m, currentName, currentRule };
  });
}

const SEED_SPC_RULES = buildSeedSpcRules();

function buildSeedSpcCapturePlans() {
  return [
    {
      id: 'scap-1', code: 'CAP-001', name: '反应釜采集方案',
      items: [
        { id: 'scit-1', code: 'CI-001', name: '釜温', unit: '℃' },
        { id: 'scit-2', code: 'CI-002', name: '釜压', unit: 'MPa' },
      ],
    },
    {
      id: 'scap-2', code: 'CAP-002', name: '精馏塔采集方案',
      items: [
        { id: 'scit-3', code: 'CI-003', name: '塔顶温度', unit: '℃' },
        { id: 'scit-4', code: 'CI-004', name: '回流比', unit: '%' },
      ],
    },
    {
      id: 'scap-3', code: 'CAP-003', name: '储罐液位采集',
      items: [
        { id: 'scit-5', code: 'CI-005', name: '液位', unit: 'm' },
      ],
    },
  ];
}

const SEED_SPC_CAPTURE_PLANS = buildSeedSpcCapturePlans();

function emptySpcAuthBinding() {
  return { planId: '', itemIds: [] };
}

function emptySpciaForm() {
  return {
    id: '', code: '', name: '', remark: '', enableStatus: '启用',
    rules: [], bindings: [emptySpcAuthBinding()],
    createdBy: '当前用户', createdAt: '', inUse: false,
  };
}

function emptySpccqCondition() {
  return {
    id: `spc-c-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`, nodeName: '', inspectDocType: '', dateRange: [],
    materialId: '', samplePointId: '', planId: '', itemIds: [],
  };
}

function emptySpciqForm() {
  return {
    id: '', code: '', name: '', remark: '',
    conditions: [emptySpccqCondition()],
    createdBy: '当前用户', createdAt: '',
  };
}

function buildSeedSpciaAuths() {
  return [
    {
      id: 'spcia-1', code: 'IA-001', name: '原料入库SPC判异',
      rules: ['2/3A', '6递增', '1界外'],
      bindings: [{ planId: 'iqpl-2', itemIds: ['iqit-2'] }],
      remark: '', enableStatus: '启用', createdBy: '管理员', createdAt: '2024-01-10 09:00', inUse: false,
    },
  ];
}

function buildSeedSpccaAuths() {
  return [
    {
      id: 'spcca-1', code: 'CA-001', name: '反应釜中控判异',
      rules: ['4/5C', '9单侧'],
      bindings: [{ planId: 'scap-1', itemIds: ['scit-1', 'scit-2'] }],
      remark: '示例', enableStatus: '启用', createdBy: '张三', createdAt: '2024-02-15 14:30', inUse: false,
    },
  ];
}

function buildSeedSpciqSchemes() {
  return [
    {
      id: 'spciq-1', code: 'SPC-Q-001', name: '原料检验SPC查询',
      remark: '',
      conditions: [{
        id: 'spciq-c1', nodeName: '节点1', inspectDocType: '采购来料检',
        dateRange: ['2024-01-01', '2024-12-31'],
        materialId: '2', samplePointId: 'iqsp-2', planId: 'iqpl-2', itemIds: ['iqit-2'],
      }],
      createdBy: '管理员', createdAt: '2024-03-01 10:00',
    },
  ];
}

function buildSeedSpccqSchemes() {
  return [
    {
      id: 'spccq-1', code: 'SPC-CQ-001', name: '反应釜中控SPC查询',
      remark: '示例',
      conditions: [{
        id: 'spccq-c1', nodeName: '釜温节点', inspectDocType: '生产过程检',
        dateRange: [], materialId: '1', samplePointId: 'iqsp-1', planId: 'scap-1', itemIds: ['scit-1'],
      }],
      createdBy: '李四', createdAt: '2024-04-10 11:20',
    },
  ];
}

const SEED_SPCIA_AUTHS = buildSeedSpciaAuths();
const SEED_SPCCA_AUTHS = buildSeedSpccaAuths();
const SEED_SPCIQ_SCHEMES = buildSeedSpciqSchemes();
const SEED_SPCCQ_SCHEMES = buildSeedSpccqSchemes();

const SEED_SPC_SIGMA_CONFIG = {
  iChart: '标准法(AIAG)',
  xbarChart: '标准法(AIAG)',
  sbarChart: '标准法(AIAG)',
};

function resolveSpciaInspectPlans(stored, seed) {
  const byId = new Map(seed.map((p) => [p.id, JSON.parse(JSON.stringify(p))]));
  (stored || []).forEach((p) => {
    if (!p?.id) return;
    const base = byId.get(p.id) || {};
    byId.set(p.id, {
      ...base,
      ...p,
      name: p.name || base.name,
      code: p.code || base.code,
      planCategory: p.planCategory || base.planCategory,
      items: (Array.isArray(p.items) && p.items.length) ? p.items : (base.items || []),
      enableStatus: p.enableStatus === '禁用' ? '禁用' : (p.enableStatus || base.enableStatus || '启用'),
    });
  });
  return [...byId.values()];
}

function matchSpciaPlanKeyword(plan, kw) {
  if (!kw) return true;
  const text = [plan.name, plan.code, plan.planCategory, plan.remark, plan.createdBy].filter(Boolean).join(' ');
  return text.includes(kw);
}

function formatSpcAuthRow(row, planSource, planLabel) {
  const rulesDisplay = (row.rules || []).join('、');
  const planNames = [...new Set((row.bindings || []).map((b) => planSource.find((p) => p.id === b.planId)?.name).filter(Boolean))];
  return { ...row, rulesDisplay, plansDisplay: planNames.join('、') || '—' };
}

function validateSpciaComboUnique(form, tableData, planSource) {
  const rules = form.rules || [];
  const bindings = (form.bindings || []).filter((b) => b.planId && b.itemIds?.length);
  for (const other of tableData) {
    if (other.id === form.id) continue;
    const otherRules = new Set(other.rules || []);
    for (const b of bindings) {
      const plan = planSource.find((p) => p.id === b.planId);
      for (const itemId of b.itemIds) {
        const otherBinding = (other.bindings || []).find((x) => x.planId === b.planId);
        if (!otherBinding?.itemIds?.includes(itemId)) continue;
        const overlap = rules.filter((r) => otherRules.has(r));
        if (!overlap.length) continue;
        const item = plan?.items?.find((it) => it.id === itemId);
        return `与授权「${other.name}」存在重复：方案「${plan?.name || '—'}」+ 检验项「${item?.name || itemId}」+ 规则「${overlap.join('、')}」，请修改后重试`;
      }
    }
  }
  return null;
}

function isPositiveInt(v) {
  return Number.isInteger(Number(v)) && Number(v) > 0;
}
