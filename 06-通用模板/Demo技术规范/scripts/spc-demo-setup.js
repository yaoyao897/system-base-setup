    // ── SPC资料 · 规则设置 ──
    const spcrTableData = usePersistedRef('spcRules', SEED_SPC_RULES);
    const spcrColumns = SPCR_COLUMNS;
    const spcrFormVisible = ref(false);
    const spcrFormRef = ref(null);
    const spcrEditing = ref(null);
    const spcrForm = reactive({ n: null, m: null });
    const spcrRuleCurrentNames = computed(() => spcrTableData.value.map((r) => r.currentName));

    function onSpcrEdit(row) {
      spcrEditing.value = row;
      spcrForm.n = row.n;
      spcrForm.m = row.m;
      spcrFormVisible.value = true;
    }

    function resetSpcrForm() {
      spcrEditing.value = null;
      spcrForm.n = null;
      spcrForm.m = null;
    }

    function onSpcrFormSave() {
      const row = spcrEditing.value;
      if (!row) return;
      const def = SPC_RULE_DEFS.find((d) => d.id === row.id);
      if (!def) return;
      if (def.ruleType === 'outer') {
        if (!isPositiveInt(spcrForm.m)) { ElMessage.warning('m 须为正整数'); return; }
      } else if (def.ruleType === 'mnA' || def.ruleType === 'mnC') {
        if (!isPositiveInt(spcrForm.n) || !isPositiveInt(spcrForm.m)) { ElMessage.warning('n、m 须为正整数'); return; }
      } else {
        if (!isPositiveInt(spcrForm.n)) { ElMessage.warning('n 须为正整数'); return; }
      }
      const n = def.ruleType === 'outer' ? null : Number(spcrForm.n);
      const m = def.ruleType === 'outer' ? Number(spcrForm.m) : (def.ruleType === 'mnA' || def.ruleType === 'mnC' ? Number(spcrForm.m) : null);
      const { currentName, currentRule } = computeSpcRuleDisplay(def, n, m);
      const idx = spcrTableData.value.findIndex((r) => r.id === row.id);
      if (idx >= 0) {
        spcrTableData.value[idx] = { ...spcrTableData.value[idx], n, m, currentName, currentRule };
      }
      spcrFormVisible.value = false;
      ElMessage.success('保存成功');
    }

    // ── SPC资料 · 检验-判异授权 ──
    const spciaQueryExpanded = ref(false);
    const spciaFormVisible = ref(false);
    const spciaFormMode = ref('add');
    const spciaFormRef = ref(null);
    const spciaForm = reactive(emptySpciaForm());
    const spciaSelectedIds = ref([]);
    const spciaPage = ref(1);
    const spciaPageSize = ref(20);
    const spciaTableData = usePersistedRef('spcInspectAuths', SEED_SPCIA_AUTHS);
    const spciaQuery = reactive({ code: '', name: '', rules: '', plans: '', enableStatus: '', createdBy: '' });
    const spciaColumns = SPCIA_COLUMNS;
    const spciaItemColumns = SPCIA_ITEM_COLUMNS;
    const spciaPlanColumns = SPCIA_PLAN_COLUMNS;
    const spciaActivePlanId = ref('');
    const spciaPlanKeyword = ref('');
    const spciaItemPlanKeyword = ref('');
    const spciaItemCodeKeyword = ref('');
    const spciaItemNameKeyword = ref('');
    const spciaItemCategoryFilter = ref([]);

    const spciaInspectPlans = computed(() => resolveSpciaInspectPlans(iqplTableData.value, SEED_IQ_PLANS));

    const spciaFilteredPlans = computed(() => {
      const kw = spciaPlanKeyword.value.trim();
      let list = spciaInspectPlans.value.filter((p) => {
        if (p.enableStatus === '禁用') return false;
        return matchSpciaPlanKeyword(p, kw);
      });
      if (!list.length) {
        list = SEED_IQ_PLANS.filter((p) => p.enableStatus !== '禁用' && matchSpciaPlanKeyword(p, kw));
      }
      return list;
    });

    const spciaSortedPlans = computed(() => {
      const list = [...spciaFilteredPlans.value];
      list.sort((a, b) => (spciaPlanSelectedCount.value[b.id] || 0) - (spciaPlanSelectedCount.value[a.id] || 0));
      return list;
    });

    const spciaDisplayPlans = computed(() => spciaSortedPlans.value.map((p) => ({
      ...p,
      selectedCount: spciaPlanSelectedCount.value[p.id] || 0,
    })));

    const spciaPlanSelectedCount = computed(() => {
      const map = {};
      (spciaForm.bindings || []).forEach((b) => {
        if (b.planId && b.itemIds?.length) map[b.planId] = (map[b.planId] || 0) + b.itemIds.length;
      });
      return map;
    });

    const spciaActivePlanName = computed(() => {
      const plan = spciaInspectPlans.value.find((p) => p.id === spciaActivePlanId.value);
      return plan?.name || '—';
    });

    const spciaActivePlanItems = computed(() => {
      const plan = spciaInspectPlans.value.find((p) => p.id === spciaActivePlanId.value);
      if (!plan) return [];
      const planKw = spciaItemPlanKeyword.value.trim();
      const codeKw = spciaItemCodeKeyword.value.trim();
      const nameKw = spciaItemNameKeyword.value.trim();
      const cats = spciaItemCategoryFilter.value;
      const binding = (spciaForm.bindings || []).find((b) => b.planId === spciaActivePlanId.value);
      const selected = new Set(binding?.itemIds || []);
      let items = [...(plan.items || [])];
      items = items.filter((it) => {
        if (planKw && !plan.name.includes(planKw)) return false;
        if (codeKw && !it.code.includes(codeKw)) return false;
        if (nameKw && !it.name.includes(nameKw)) return false;
        if (cats.length && !cats.includes(it.inspectCategory)) return false;
        return true;
      });
      items.sort((a, b) => (selected.has(b.id) ? 1 : 0) - (selected.has(a.id) ? 1 : 0));
      return items.map((it) => ({
        ...it,
        planName: plan.name,
        unitDisplay: it.unit || '—',
      }));
    });

    const spciaActiveItemIds = computed(() => {
      if (!spciaActivePlanId.value) return [];
      return spciaBindingForPlan(spciaActivePlanId.value).itemIds || [];
    });

    function onSpciaActiveItemIdsChange(ids) {
      if (!spciaActivePlanId.value) return;
      spciaBindingForPlan(spciaActivePlanId.value).itemIds = ids;
    }

    const spciaFiltered = computed(() => {
      const list = spciaTableData.value.map((r) => formatSpcAuthRow(r, iqplTableData.value)).filter((r) => {
        if (spciaQuery.code && !r.code.includes(spciaQuery.code)) return false;
        if (spciaQuery.name && !r.name.includes(spciaQuery.name)) return false;
        if (spciaQuery.rules && !r.rulesDisplay.includes(spciaQuery.rules)) return false;
        if (spciaQuery.plans && !r.plansDisplay.includes(spciaQuery.plans)) return false;
        if (spciaQuery.enableStatus && r.enableStatus !== spciaQuery.enableStatus) return false;
        if (spciaQuery.createdBy && !r.createdBy.includes(spciaQuery.createdBy)) return false;
        return true;
      });
      return [...list].sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
    });

    const spciaPagedData = computed(() => {
      const s = (spciaPage.value - 1) * spciaPageSize.value;
      return spciaFiltered.value.slice(s, s + spciaPageSize.value);
    });

    const spciaPageSelectedCount = computed(() => {
      const pageIds = new Set(spciaPagedData.value.map((r) => r.id));
      return spciaSelectedIds.value.filter((id) => pageIds.has(id)).length;
    });

    function resetSpciaForm() {
      Object.assign(spciaForm, emptySpciaForm());
      spciaActivePlanId.value = '';
      spciaPlanKeyword.value = '';
      spciaItemPlanKeyword.value = '';
      spciaItemCodeKeyword.value = '';
      spciaItemNameKeyword.value = '';
      spciaItemCategoryFilter.value = [];
    }

    function onSpciaAdd() {
      spciaFormMode.value = 'add';
      resetSpciaForm();
      spciaFormVisible.value = true;
      nextTick(() => {
        const first = spciaSortedPlans.value[0];
        if (first) onSpciaSelectPlan(first);
      });
    }

    function onSpciaEdit(row) {
      spciaFormMode.value = 'edit';
      resetSpciaForm();
      Object.assign(spciaForm, JSON.parse(JSON.stringify(row)));
      spciaFormVisible.value = true;
      nextTick(() => {
        const first = (row.bindings || []).find((b) => b.itemIds?.length) || row.bindings?.[0];
        const planId = first?.planId || spciaSortedPlans.value[0]?.id;
        if (planId) {
          const plan = spciaInspectPlans.value.find((p) => p.id === planId);
          if (plan) onSpciaSelectPlan(plan);
        }
      });
    }

    function onSpciaSelectPlan(plan) {
      spciaActivePlanId.value = plan.id;
      if (!(spciaForm.bindings || []).some((b) => b.planId === plan.id)) {
        spciaForm.bindings.push({ planId: plan.id, itemIds: [] });
      }
    }

    function spciaPlanRowClassName({ row }) {
      return row.id === spciaActivePlanId.value ? 'demo-spcia-plan-row--active' : '';
    }

    function spciaBindingForPlan(planId) {
      let b = (spciaForm.bindings || []).find((x) => x.planId === planId);
      if (!b) { b = { planId, itemIds: [] }; spciaForm.bindings.push(b); }
      return b;
    }

    function spciaPlanCheckState(planId) {
      const plan = spciaInspectPlans.value.find((p) => p.id === planId);
      const binding = (spciaForm.bindings || []).find((b) => b.planId === planId);
      const total = plan?.items?.length || 0;
      const sel = binding?.itemIds?.length || 0;
      return { checked: total > 0 && sel >= total, indeterminate: sel > 0 && sel < total };
    }

    function onSpciaPlanCheckToggle(plan, checked) {
      onSpciaSelectPlan(plan);
      const binding = spciaBindingForPlan(plan.id);
      binding.itemIds = checked ? (plan.items || []).map((it) => it.id) : [];
    }

    function onSpciaFormSave() {
      if (!spciaForm.code?.trim()) { ElMessage.warning('请输入授权编码'); return; }
      if (!spciaForm.name?.trim()) { ElMessage.warning('请输入授权名称'); return; }
      if (!spciaForm.rules?.length) { ElMessage.warning('请至少选择 1 项授权规则'); return; }
      const validBindings = (spciaForm.bindings || []).filter((b) => b.planId && b.itemIds?.length);
      if (!validBindings.length) { ElMessage.warning('请至少配置 1 组检验方案+检验项'); return; }
      const dupCode = spciaTableData.value.some((r) => r.code === spciaForm.code && r.id !== spciaForm.id);
      const dupName = spciaTableData.value.some((r) => r.name === spciaForm.name && r.id !== spciaForm.id);
      if (dupCode || dupName) { ElMessage.warning('授权编码或授权名称已存在'); return; }
      const comboDup = validateSpciaComboUnique(spciaForm, spciaTableData.value, spciaInspectPlans.value);
      if (comboDup) { ElMessage.warning(comboDup); return; }
      const payload = { ...spciaForm, bindings: validBindings };
      if (spciaFormMode.value === 'add') {
        payload.id = `spcia-${Date.now()}`;
        payload.createdBy = '当前用户';
        payload.createdAt = formatDemoDateTime(new Date());
        payload.inUse = false;
        spciaTableData.value.unshift(payload);
      } else {
        const idx = spciaTableData.value.findIndex((r) => r.id === spciaForm.id);
        if (idx >= 0) spciaTableData.value[idx] = { ...spciaTableData.value[idx], ...payload };
      }
      spciaFormVisible.value = false;
      ElMessage.success('保存成功');
    }

    function onSpciaQuery() { spciaPage.value = 1; }
    function onSpciaResetQuery() {
      Object.assign(spciaQuery, { code: '', name: '', rules: '', plans: '', enableStatus: '', createdBy: '' });
      onSpciaQuery();
    }
    function onSpciaBatchDelete() {
      if (!spciaSelectedIds.value.length) { ElMessage.warning('请先勾选要删除的数据'); return; }
      const blocked = spciaTableData.value.filter((r) => spciaSelectedIds.value.includes(r.id) && r.inUse);
      if (blocked.length) { ElMessage.error('此数据正在使用，不可删除'); return; }
      spciaTableData.value = spciaTableData.value.filter((r) => !spciaSelectedIds.value.includes(r.id));
      spciaSelectedIds.value = [];
      ElMessage.success('删除成功');
    }
    function onSpciaExport() { ElMessage.success('导出任务已提交（示例）'); }

    // ── SPC资料 · 中控-判异授权 ──
    const spccaQueryExpanded = ref(false);
    const spccaFormVisible = ref(false);
    const spccaFormMode = ref('add');
    const spccaFormRef = ref(null);
    const spccaForm = reactive(emptySpciaForm());
    const spccaSelectedIds = ref([]);
    const spccaPage = ref(1);
    const spccaPageSize = ref(20);
    const spccaTableData = usePersistedRef('spcCtrlAuths', SEED_SPCCA_AUTHS);
    const spccaQuery = reactive({ code: '', name: '', rules: '', plans: '', enableStatus: '', createdBy: '' });
    const spccaColumns = SPCCA_COLUMNS;
    const spccaActivePlanId = ref('');
    const spccaPlanKeyword = ref('');
    const spccaItemKeyword = ref('');
    const spccaCapturePlans = computed(() => SEED_SPC_CAPTURE_PLANS);

    const spccaFilteredPlans = computed(() => {
      const kw = spccaPlanKeyword.value.trim();
      return spccaCapturePlans.value.filter((p) => !kw || p.name.includes(kw) || p.code.includes(kw));
    });

    const spccaPlanSelectedCount = computed(() => {
      const map = {};
      (spccaForm.bindings || []).forEach((b) => {
        if (b.planId && b.itemIds?.length) map[b.planId] = (map[b.planId] || 0) + b.itemIds.length;
      });
      return map;
    });

    const spccaActivePlanItems = computed(() => {
      const plan = spccaCapturePlans.value.find((p) => p.id === spccaActivePlanId.value);
      if (!plan) return [];
      const kw = spccaItemKeyword.value.trim();
      return (plan.items || []).filter((it) => !kw || it.code.includes(kw) || it.name.includes(kw));
    });

    const spccaFiltered = computed(() => {
      const list = spccaTableData.value.map((r) => formatSpcAuthRow(r, spccaCapturePlans.value)).filter((r) => {
        if (spccaQuery.code && !r.code.includes(spccaQuery.code)) return false;
        if (spccaQuery.name && !r.name.includes(spccaQuery.name)) return false;
        if (spccaQuery.rules && !r.rulesDisplay.includes(spccaQuery.rules)) return false;
        if (spccaQuery.plans && !r.plansDisplay.includes(spccaQuery.plans)) return false;
        if (spccaQuery.enableStatus && r.enableStatus !== spccaQuery.enableStatus) return false;
        if (spccaQuery.createdBy && !r.createdBy.includes(spccaQuery.createdBy)) return false;
        return true;
      });
      return [...list].sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
    });

    const spccaPagedData = computed(() => {
      const s = (spccaPage.value - 1) * spccaPageSize.value;
      return spccaFiltered.value.slice(s, s + spccaPageSize.value);
    });

    const spccaPageSelectedCount = computed(() => {
      const pageIds = new Set(spccaPagedData.value.map((r) => r.id));
      return spccaSelectedIds.value.filter((id) => pageIds.has(id)).length;
    });

    function resetSpccaForm() {
      Object.assign(spccaForm, emptySpciaForm());
      spccaActivePlanId.value = '';
      spccaPlanKeyword.value = '';
      spccaItemKeyword.value = '';
    }

    function onSpccaAdd() { spccaFormMode.value = 'add'; resetSpccaForm(); spccaFormVisible.value = true; }
    function onSpccaEdit(row) {
      spccaFormMode.value = 'edit';
      resetSpccaForm();
      Object.assign(spccaForm, JSON.parse(JSON.stringify(row)));
      spccaFormVisible.value = true;
    }
    function onSpccaSelectPlan(plan) {
      spccaActivePlanId.value = plan.id;
      if (!(spccaForm.bindings || []).some((b) => b.planId === plan.id)) {
        spccaForm.bindings.push({ planId: plan.id, itemIds: [] });
      }
    }
    function spccaBindingForPlan(planId) {
      let b = (spccaForm.bindings || []).find((x) => x.planId === planId);
      if (!b) { b = { planId, itemIds: [] }; spccaForm.bindings.push(b); }
      return b;
    }
    function onSpccaFormSave() {
      if (!spccaForm.code?.trim()) { ElMessage.warning('请输入授权编码'); return; }
      if (!spccaForm.name?.trim()) { ElMessage.warning('请输入授权名称'); return; }
      if (!spccaForm.rules?.length) { ElMessage.warning('请至少选择 1 项授权规则'); return; }
      const validBindings = (spccaForm.bindings || []).filter((b) => b.planId && b.itemIds?.length);
      if (!validBindings.length) { ElMessage.warning('请至少配置 1 组采集方案+采集项'); return; }
      const dupCode = spccaTableData.value.some((r) => r.code === spccaForm.code && r.id !== spccaForm.id);
      const dupName = spccaTableData.value.some((r) => r.name === spccaForm.name && r.id !== spccaForm.id);
      if (dupCode || dupName) { ElMessage.warning('授权编码或授权名称已存在'); return; }
      const payload = { ...spccaForm, bindings: validBindings };
      if (spccaFormMode.value === 'add') {
        payload.id = `spcca-${Date.now()}`;
        payload.createdBy = '当前用户';
        payload.createdAt = formatDemoDateTime(new Date());
        payload.inUse = false;
        spccaTableData.value.unshift(payload);
      } else {
        const idx = spccaTableData.value.findIndex((r) => r.id === spccaForm.id);
        if (idx >= 0) spccaTableData.value[idx] = { ...spccaTableData.value[idx], ...payload };
      }
      spccaFormVisible.value = false;
      ElMessage.success('保存成功');
    }
    function onSpccaQuery() { spccaPage.value = 1; }
    function onSpccaResetQuery() {
      Object.assign(spccaQuery, { code: '', name: '', rules: '', plans: '', enableStatus: '', createdBy: '' });
      onSpccaQuery();
    }
    function onSpccaBatchDelete() {
      if (!spccaSelectedIds.value.length) { ElMessage.warning('请先勾选要删除的数据'); return; }
      const blocked = spccaTableData.value.filter((r) => spccaSelectedIds.value.includes(r.id) && r.inUse);
      if (blocked.length) { ElMessage.error('此数据正在使用，不可删除'); return; }
      spccaTableData.value = spccaTableData.value.filter((r) => !spccaSelectedIds.value.includes(r.id));
      spccaSelectedIds.value = [];
      ElMessage.success('删除成功');
    }
    function onSpccaExport() { ElMessage.success('导出任务已提交（示例）'); }

    // ── SPC资料 · 检验-SPC查询方案 ──
    const spciqQueryExpanded = ref(false);
    const spciqFormVisible = ref(false);
    const spciqFormMode = ref('add');
    const spciqFormRef = ref(null);
    const spciqForm = reactive(emptySpciqForm());
    const spciqSelectedIds = ref([]);
    const spciqPage = ref(1);
    const spciqPageSize = ref(20);
    const spciqTableData = usePersistedRef('spcInspectQuerySchemes', SEED_SPCIQ_SCHEMES);
    const spciqQuery = reactive({ code: '', name: '', createdBy: '' });
    const spciqColumns = SPCIQ_COLUMNS;
    const spciqMaterialOptions = computed(() => tableData.value.filter((m) => m.enableStatus === '启用'));
    const spciqSamplePointOptions = computed(() => iqspTableData.value.filter((s) => s.enableStatus === '启用'));
    const spciqEnabledPlans = computed(() => iqplTableData.value.filter((p) => p.enableStatus === '启用'));

    const spciqFiltered = computed(() => {
      const list = spciqTableData.value.filter((r) => {
        if (spciqQuery.code && !r.code.includes(spciqQuery.code)) return false;
        if (spciqQuery.name && !r.name.includes(spciqQuery.name)) return false;
        if (spciqQuery.createdBy && !r.createdBy.includes(spciqQuery.createdBy)) return false;
        return true;
      });
      return [...list].sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
    });

    const spciqPagedData = computed(() => {
      const s = (spciqPage.value - 1) * spciqPageSize.value;
      return spciqFiltered.value.slice(s, s + spciqPageSize.value);
    });

    const spciqPageSelectedCount = computed(() => {
      const pageIds = new Set(spciqPagedData.value.map((r) => r.id));
      return spciqSelectedIds.value.filter((id) => pageIds.has(id)).length;
    });

    function spciqPlanItems(planId) {
      const plan = iqplTableData.value.find((p) => p.id === planId);
      return plan?.items || [];
    }

    function resetSpciqForm() { Object.assign(spciqForm, emptySpciqForm()); }

    function onSpciqAdd() { spciqFormMode.value = 'add'; resetSpciqForm(); spciqFormVisible.value = true; }
    function onSpciqEdit(row) {
      spciqFormMode.value = 'edit';
      resetSpciqForm();
      Object.assign(spciqForm, JSON.parse(JSON.stringify(row)));
      spciqFormVisible.value = true;
    }
    function onSpciqCopy(row) {
      spciqFormMode.value = 'copy';
      resetSpciqForm();
      const copy = JSON.parse(JSON.stringify(row));
      copy.code = '';
      copy.id = '';
      Object.assign(spciqForm, copy);
      spciqFormVisible.value = true;
    }
    function onSpciqToolbarCopy() {
      if (spciqSelectedIds.value.length !== 1) { ElMessage.warning('请勾选一行进行复制'); return; }
      const row = spciqTableData.value.find((r) => r.id === spciqSelectedIds.value[0]);
      if (row) onSpciqCopy(row);
    }
    function onSpciqAddCondition() { spciqForm.conditions.push(emptySpccqCondition()); }
    function onSpciqRemoveCondition(idx) {
      if (spciqForm.conditions.length <= 1) { ElMessage.warning('至少保留一行条件配置'); return; }
      spciqForm.conditions.splice(idx, 1);
    }
    function onSpciqFormSave() {
      if (!spciqForm.code?.trim()) { ElMessage.warning('请输入方案编码'); return; }
      if (!spciqForm.name?.trim()) { ElMessage.warning('请输入方案名称'); return; }
      for (const c of spciqForm.conditions) {
        if (!c.nodeName?.trim()) { ElMessage.warning('请填写节点名称'); return; }
        if (!c.inspectDocType) { ElMessage.warning('请选择报检单类型'); return; }
      }
      const mats = spciqForm.conditions.map((c) => c.materialId).filter(Boolean);
      if (new Set(mats).size !== mats.length) { ElMessage.warning('条件配置列表内物料须唯一'); return; }
      const dup = spciqTableData.value.some((r) => r.code === spciqForm.code && r.id !== spciqForm.id);
      if (dup) { ElMessage.warning('方案编码已存在'); return; }
      const payload = JSON.parse(JSON.stringify(spciqForm));
      if (spciqFormMode.value === 'add' || spciqFormMode.value === 'copy') {
        payload.id = `spciq-${Date.now()}`;
        payload.createdBy = '当前用户';
        payload.createdAt = formatDemoDateTime(new Date());
        spciqTableData.value.unshift(payload);
      } else {
        const idx = spciqTableData.value.findIndex((r) => r.id === spciqForm.id);
        if (idx >= 0) spciqTableData.value[idx] = payload;
      }
      spciqFormVisible.value = false;
      ElMessage.success('保存成功');
    }
    function onSpciqQuery() { spciqPage.value = 1; }
    function onSpciqResetQuery() { Object.assign(spciqQuery, { code: '', name: '', createdBy: '' }); onSpciqQuery(); }
    function onSpciqBatchDelete() {
      if (!spciqSelectedIds.value.length) { ElMessage.warning('请先勾选要删除的数据'); return; }
      spciqTableData.value = spciqTableData.value.filter((r) => !spciqSelectedIds.value.includes(r.id));
      spciqSelectedIds.value = [];
      ElMessage.success('删除成功');
    }
    function onSpciqExport() { ElMessage.success('导出任务已提交（示例）'); }
    function onSpciqImport() { ElMessage.info('不存在导入模板，请联系管理员配置'); }

    // ── SPC资料 · 中控-SPC查询方案 ──
    const spccqQueryExpanded = ref(false);
    const spccqFormVisible = ref(false);
    const spccqFormMode = ref('add');
    const spccqFormRef = ref(null);
    const spccqForm = reactive(emptySpciqForm());
    const spccqSelectedIds = ref([]);
    const spccqPage = ref(1);
    const spccqPageSize = ref(20);
    const spccqTableData = usePersistedRef('spcCtrlQuerySchemes', SEED_SPCCQ_SCHEMES);
    const spccqQuery = reactive({ code: '', name: '', createdBy: '' });
    const spccqColumns = SPCCQ_COLUMNS;

    const spccqFiltered = computed(() => {
      const list = spccqTableData.value.filter((r) => {
        if (spccqQuery.code && !r.code.includes(spccqQuery.code)) return false;
        if (spccqQuery.name && !r.name.includes(spccqQuery.name)) return false;
        if (spccqQuery.createdBy && !r.createdBy.includes(spccqQuery.createdBy)) return false;
        return true;
      });
      return [...list].sort((a, b) => (a.createdAt < b.createdAt ? 1 : -1));
    });

    const spccqPagedData = computed(() => {
      const s = (spccqPage.value - 1) * spccqPageSize.value;
      return spccqFiltered.value.slice(s, s + spccqPageSize.value);
    });

    const spccqPageSelectedCount = computed(() => {
      const pageIds = new Set(spccqPagedData.value.map((r) => r.id));
      return spccqSelectedIds.value.filter((id) => pageIds.has(id)).length;
    });

    function spccqPlanItems(planId) {
      const plan = SEED_SPC_CAPTURE_PLANS.find((p) => p.id === planId);
      return plan?.items || [];
    }

    function resetSpccqForm() { Object.assign(spccqForm, emptySpciqForm()); }

    function onSpccqAdd() { spccqFormMode.value = 'add'; resetSpccqForm(); spccqFormVisible.value = true; }
    function onSpccqEdit(row) {
      spccqFormMode.value = 'edit';
      resetSpccqForm();
      Object.assign(spccqForm, JSON.parse(JSON.stringify(row)));
      spccqFormVisible.value = true;
    }
    function onSpccqCopy(row) {
      spccqFormMode.value = 'copy';
      resetSpccqForm();
      const copy = JSON.parse(JSON.stringify(row));
      copy.code = '';
      copy.id = '';
      Object.assign(spccqForm, copy);
      spccqFormVisible.value = true;
    }
    function onSpccqToolbarCopy() {
      if (spccqSelectedIds.value.length !== 1) { ElMessage.warning('请勾选一行进行复制'); return; }
      const row = spccqTableData.value.find((r) => r.id === spccqSelectedIds.value[0]);
      if (row) onSpccqCopy(row);
    }
    function onSpccqAddCondition() { spccqForm.conditions.push(emptySpccqCondition()); }
    function onSpccqRemoveCondition(idx) {
      if (spccqForm.conditions.length <= 1) { ElMessage.warning('至少保留一行条件配置'); return; }
      spccqForm.conditions.splice(idx, 1);
    }
    function onSpccqFormSave() {
      if (!spccqForm.code?.trim()) { ElMessage.warning('请输入方案编码'); return; }
      if (!spccqForm.name?.trim()) { ElMessage.warning('请输入方案名称'); return; }
      for (const c of spccqForm.conditions) {
        if (!c.nodeName?.trim()) { ElMessage.warning('请填写节点名称'); return; }
        if (!c.inspectDocType) { ElMessage.warning('请选择报检单类型'); return; }
      }
      const mats = spccqForm.conditions.map((c) => c.materialId).filter(Boolean);
      if (new Set(mats).size !== mats.length) { ElMessage.warning('条件配置列表内物料须唯一'); return; }
      const dup = spccqTableData.value.some((r) => r.code === spccqForm.code && r.id !== spccqForm.id);
      if (dup) { ElMessage.warning('方案编码已存在'); return; }
      const payload = JSON.parse(JSON.stringify(spccqForm));
      if (spccqFormMode.value === 'add' || spccqFormMode.value === 'copy') {
        payload.id = `spccq-${Date.now()}`;
        payload.createdBy = '当前用户';
        payload.createdAt = formatDemoDateTime(new Date());
        spccqTableData.value.unshift(payload);
      } else {
        const idx = spccqTableData.value.findIndex((r) => r.id === spccqForm.id);
        if (idx >= 0) spccqTableData.value[idx] = payload;
      }
      spccqFormVisible.value = false;
      ElMessage.success('保存成功');
    }
    function onSpccqQuery() { spccqPage.value = 1; }
    function onSpccqResetQuery() { Object.assign(spccqQuery, { code: '', name: '', createdBy: '' }); onSpccqQuery(); }
    function onSpccqBatchDelete() {
      if (!spccqSelectedIds.value.length) { ElMessage.warning('请先勾选要删除的数据'); return; }
      spccqTableData.value = spccqTableData.value.filter((r) => !spccqSelectedIds.value.includes(r.id));
      spccqSelectedIds.value = [];
      ElMessage.success('删除成功');
    }
    function onSpccqExport() { ElMessage.success('导出任务已提交（示例）'); }
    function onSpccqImport() { ElMessage.info('不存在导入模板，请联系管理员配置'); }

    // ── SPC资料 · σ计算方法 ──
    const spcsConfig = usePersistedRef('spcSigmaConfig', SEED_SPC_SIGMA_CONFIG);
    const spcsDraft = reactive({ iChart: '', xbarChart: '', sbarChart: '' });
    const spcsSaved = reactive({ iChart: '', xbarChart: '', sbarChart: '' });

    function loadSpcsDraft() {
      spcsDraft.iChart = spcsConfig.value.iChart;
      spcsDraft.xbarChart = spcsConfig.value.xbarChart;
      spcsDraft.sbarChart = spcsConfig.value.sbarChart;
      spcsSaved.iChart = spcsConfig.value.iChart;
      spcsSaved.xbarChart = spcsConfig.value.xbarChart;
      spcsSaved.sbarChart = spcsConfig.value.sbarChart;
    }
    loadSpcsDraft();

    function onSpcsSave() {
      spcsConfig.value = { iChart: spcsDraft.iChart, xbarChart: spcsDraft.xbarChart, sbarChart: spcsDraft.sbarChart };
      loadSpcsDraft();
      ElMessage.success('配置已保存');
    }
    function onSpcsCancel() { loadSpcsDraft(); }
    function onSpcsPreviewDoc() { ElMessage.info('《SPC各类指标计算公式》预览（示例）'); }
    function onSpcsDownloadDoc() { ElMessage.success('《SPC各类指标计算公式》下载（示例）'); }

    watch(currentMenu, (m) => { if (m === 'spcsigma') loadSpcsDraft(); });
