// @generated from source/canvas/TplCalc.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const PAL = ['#1F4E5F', '#4A8A9E', '#9CC3CF', '#2E9E6A', '#E8A33D', '#94A3B8'];
function nice(max) {
  if (!(max > 0)) return 1;
  const p = Math.pow(10, Math.floor(Math.log10(max)));
  const f = max / p;
  return (f <= 1 ? 1 : f <= 2 ? 2 : f <= 2.5 ? 2.5 : f <= 5 ? 5 : 10) * p;
}
function short(v, unit) {
  const a = Math.abs(v);
  const s = a >= 1e6 ? (v / 1e6).toFixed(1).replace(/\.0$/, '') + 'M' : a >= 10000 ? Math.round(v / 1000) + 'k' : Math.round(v).toLocaleString('en-US');
  return unit === '$' ? '$' + s : s + (unit ? ' ' + unit : '');
}
function chart(ch) {
  if (!ch || !ch.labels || !ch.labels.length || !ch.series || !ch.series.length) return null;
  const X0 = 80, X1 = 940, Y0 = 320, Y1 = 30, n = ch.labels.length, unit = ch.unit || '';
  const series = ch.series.map((s, i) => ({ name: s.name, values: s.values.map(v => (isFinite(v) ? v : 0)), color: s.color || PAL[i % PAL.length] }));
  const stacked = ch.kind !== 'line' && ch.kind !== 'grouped';
  let max = 0;
  for (let i = 0; i < n; i++) {
    if (stacked) max = Math.max(max, series.reduce((a, s) => a + Math.max(0, s.values[i]), 0));
    else series.forEach(s => { max = Math.max(max, s.values[i]); });
  }
  const top = nice(max * 1.08);
  const yy = (v) => Y0 - (v / top) * (Y0 - Y1);
  const grid = [0, 0.25, 0.5, 0.75, 1].map(f => ({ y: yy(top * f), ty: yy(top * f) + 4, label: short(top * f, unit) }));
  const step = (X1 - X0) / n;
  const xl = ch.labels.map((l, i) => ({ x: X0 + step * (i + 0.5), label: l }));
  const bars = [], tops = [], lines = [];
  if (ch.kind === 'line') {
    series.forEach(s => {
      const dots = s.values.map((v, i) => ({ x: X0 + step * (i + 0.5), y: yy(v), tip: s.name + ' · ' + ch.labels[i] + ': ' + short(v, unit) }));
      lines.push({ color: s.color, points: dots.map(d => d.x.toFixed(1) + ',' + d.y.toFixed(1)).join(' '), dots });
      const last = dots[dots.length - 1];
      tops.push({ x: last.x, y: last.y - 12, label: short(s.values[s.values.length - 1], unit) });
    });
  } else if (ch.kind === 'grouped') {
    const bw = Math.min(46, (step * 0.78) / series.length);
    for (let i = 0; i < n; i++) series.forEach((s, j) => {
      const v = Math.max(0, s.values[i]), x = X0 + step * (i + 0.5) - (bw * series.length) / 2 + j * bw, y = yy(v);
      bars.push({ x, y, w: bw - 4, h: Y0 - y, fill: s.color, tip: s.name + ' · ' + ch.labels[i] + ': ' + short(v, unit), showVal: false });
      tops.push({ x: x + (bw - 4) / 2, y: y - 7, label: short(v, unit) });
    });
  } else {
    const bw = Math.min(70, step * 0.62);
    for (let i = 0; i < n; i++) {
      let acc = 0;
      const x = X0 + step * (i + 0.5) - bw / 2;
      series.forEach(s => {
        const v = Math.max(0, s.values[i]);
        if (!v) return;
        const y = yy(acc + v), h = yy(acc) - y;
        bars.push({ x, y, w: bw, h, fill: s.color, tip: s.name + ' · ' + ch.labels[i] + ': ' + short(v, unit), showVal: h > 22 && bw > 44, tx: x + bw / 2, ty: y + h / 2 + 4.5, val: short(v, unit) });
        acc += v;
      });
      tops.push({ x: x + bw / 2, y: yy(acc) - 8, label: short(acc, unit) });
    }
  }
  return { title: ch.title || 'Chart', grid, xl, bars, lines, tops, note: ch.note || '', legend: series.map(s => ({ name: s.name, color: s.color })) };
}
class Component extends DCLogic {
  renderVals() {
    const FIG = [
      [/cistern|well storage/, 'i', 'water-storage-tank-sizes-small-medium-large', 'Three polyethylene water storage tanks in different sizes'],
      [/drain field|drain-field|leach/, 'i', 'septic-system-layout-aerial-tank-distribution-box-trenches', 'Septic tank, distribution box and drain field trenches seen from above'],
      [/anode/, 'i', 'water-heater-anode-rod', 'Cutaway water heater with its anode rod being lifted out'],
      [/peak flow|flow rate/, 'i', 'triple-whole-house-filter-housings-bypass-gauges', 'Three whole-house filter housings with a bypass and pressure gauges'],
      [/household water|water usage|water use/, 'i', 'home-water-utility-room-softener-filter-water-heater', 'Home utility room with filter, softener, expansion tank and water heater'],
      [/shower/, 'i', 'shower-filter', 'Inline shower filter installed between the shower arm and the showerhead'],
      [/refrigerator|fridge/, 'i', 'refrigerator-filter-change', 'Replacing the water filter cartridge inside a refrigerator'],
      [/countertop/, 'i', 'countertop-water-filter', 'Countertop water filter beside a kitchen sink, connected to the faucet'],
      [/faucet/, 'i', 'faucet-mount-filter', 'Faucet-mounted water filter on a kitchen tap'],
      [/gravity|backcountry|camping/, 'i', 'gravity-water-filter', 'Stainless steel gravity water filter on a kitchen counter'],
      [/deioniz/, 'd', 'deionization-two-bed', 'Two-bed deionization: cation resin, then anion resin'],
      [/reverse osmosis|\bro\b|membrane/, 'i', 'under-sink-ro-system', 'Under-sink reverse osmosis system with filters, membrane, storage tank and faucet'],
      [/\buv\b|ultraviolet/, 'i', 'uv-system', 'Point-of-entry UV disinfection system on a home water line'],
      [/tankless/, 'i', 'tankless-water-heater', 'Wall-mounted tankless water heater with service valves'],
      [/water heater|expansion tank|anode/, 'i', 'water-heater-expansion-tank', 'Tank water heater with a thermal expansion tank on the cold supply'],
      [/softener|soft water|softening|brine|regenerat|salt/, 'i', 'water-softener-and-brine-tank', 'Whole-house water softener resin tank and brine tank'],
      [/\btds\b|dissolved solids|conductiv/, 'i', 'tds-meter', 'Handheld TDS meter reading a glass of tap water'],
      [/hard water|hardness|limescale|scale|calcium/, 'i', 'scale-on-faucet', 'Hard-water scale built up on a chrome faucet'],
      [/iron|rust|manganese|yellow water|brown water|stain|tannin/, 'i', 'rust-stained-sink', 'Orange-brown iron staining in a sink basin'],
      [/sump/, 'i', 'sump-pump-pit', 'Sump pump in a basement pit with check valve and discharge line'],
      [/pressure tank|pressure switch|drawdown|pre-charge|precharge/, 'i', 'well-pressure-tank-switch', 'Well pressure tank with tank tee, pressure switch and gauge'],
      [/well pump|submersible|jet pump|pump replacement/, 'i', 'submersible-well-pump', 'Stainless steel submersible well pump and motor'],
      [/low water pressure|pressure/, 'i', 'well-pressure-gauge', 'Water pressure gauge on a home supply line'],
      [/coliform|bacteria|e\. coli|shock chlor|wellhead|well cap|sanitary/, 'i', 'wellhead-sanitary-cap', 'Steel well casing with a bolted sanitary well cap'],
      [/aquifer|groundwater|watershed|surface water/, 'd', 'aquifer-types-cross-section', 'Cross-section of confined and unconfined aquifers'],
      [/\brain(?!age)|cistern|harvest/, 'i', 'rainwater-tank-first-flush', 'Rainwater tank with first-flush diverter'],
      [/\brv\b|camper|motorhome/, 'i', 'rv-hose-water-filter', 'Inline hose water filter connected to an RV inlet'],
      [/boil|advisory|emergency water|disaster/, 'i', 'boiling-water-pot', 'Pot of water at a rolling boil on a stove'],
      [/drain field|leach|absorption field|soil treatment/, 'i', 'drain-field-lawn', 'Septic drain field area in a residential lawn'],
      [/distribution box|d-box/, 'i', 'distribution-box', 'Concrete septic distribution box with outlet pipes'],
      [/riser|septic lid/, 'i', 'septic-risers-lids', 'Septic tank risers and lids at ground level'],
      [/sewer|cleanout|main line/, 'i', 'sewer-cleanout', 'Sewer cleanout pipe with a threaded cap outside a home'],
      [/french drain|yard drain|grading|downspout/, 'i', 'french-drain-trench', 'French drain trench with gravel and perforated pipe'],
      [/sink|p-trap|clog|toilet|drain/, 'i', 'sink-p-trap', 'Under-sink P-trap removed into a bucket for cleaning'],
      [/septic|cesspool|aerobic|effluent/, 'd', 'conventional-septic-system-cross-section', 'Conventional septic system: house sewer, septic tank and drain field'],
      [/sediment|cartridge|whole-house|whole house|housing|spin-down/, 'i', 'whole-house-filter-housings', 'Two 20-inch whole-house filter housings with bypass valves'],
      [/carbon|chlorine|chloramine|taste|odor|voc|pfas|trihalomethane|pesticide|solvent|benzene/, 'i', 'activated-carbon-media', 'Granular activated carbon filter media'],
      [/test|lab|sample|analy|report|arsenic|nitrate|lead|uranium|radon|radium|contaminant|fluoride|copper|chromium|mercury|selenium|barium|cadmium/, 'i', 'well-water-sample-bottle', 'Sterile sample bottle being filled at a cold-water tap for lab testing'],
      [/well/, 'd', 'private-well-anatomy', 'Private drilled well: casing, grout, screen, pump, pitless adapter and pressure tank'],
      [/filter|filtration|purif|pitcher|treatment/, 'd', 'point-of-use-filter-types', 'Point-of-use filter types: pitcher, faucet, countertop, under-sink and RO'],
      [/./, 'i', 'home-water-systems-hero', 'Home water systems: filtration, softening, well equipment and plumbing']
    ];
    const pickFig = (o, title) => { if (o.diagram) return o; const hay = ((o.h1 || '') + ' ' + (o.lead || '') + ' ' + (o.eyebrow || '')).toLowerCase(); const hit = FIG.find(r => r[0].test(hay)); return Object.assign({}, o, { diagram: { title, src: hit[1] === 'd' ? '/diagrams/' + hit[2] + '.svg' : '/images/' + hit[2] + '.webp', alt: hit[3], caption: hit[3] + '.' } }); };
    let s = pickFig(this.props.calc || { h1: 'Calculator', lead: 'Tool pages pass inputs, results and methodology into this template.', fields: [], ok: false, bad: false, method: [], sources: [], related: [], next: [] }, 'How it works');
    const toneMap = { warn: ['#FFFBEB','#E8A33D','#92400E'], danger: ['#FEF2F2','#DC2626','#991B1B'], ok: ['#ECFDF5','#16A34A','#065F46'], info: ['#F0F9FF','#0284C7','#0C4A6E'] };
    // One rule for every tool: a quantity below zero is never a valid entry unless the field allows it.
    const isNeg = f => (f.type || 'number') === 'number' && !f.neg && parseFloat(f.value) < 0;
    const negs = (s.fields || []).filter(isNeg);
    if (negs.length) s = Object.assign({}, s, { ok: false, bad: true, wait: false, error: negs[0].label + ' cannot be below zero.' });
    const fields = (s.fields || []).map(f => {
      if (isNeg(f)) f = Object.assign({}, f, { error: 'Enter 0 or more.' });
      const type = f.type || 'number';
      return { label: f.label, unit: f.unit || '', value: f.value, onChange: f.onChange, options: f.options || [], checked: !!f.checked,
        isNum: type === 'number', isText: type === 'text', isDate: type === 'date', isSelect: type === 'select', isCheck: type === 'check',
        span: f.wide ? '1 / -1' : 'auto', invalid: f.error ? 'true' : 'false',
        help: f.error || f.help || '', hasHelp: !!(f.error || f.help), helpColor: f.error ? '#B91C1C' : '#64748B' };
    });
    const ch = s.ok ? chart(s.chart) : null;
    const tb = s.table && s.table.rows && s.table.rows.length ? { title: s.table.title, sub: s.table.sub || '', head: s.table.head, rows: s.table.rows.map(r => ({ cells: r })) } : null;
    return { c: {
      h1: s.h1, lead: s.lead, badge: s.badge || 'Formula v1.0 · Sources cited below · Updated December 2026',
      inTitle: s.inTitle || '1. Enter your details', outTitle: s.outTitle || '2. Your result', fields,
      calcLabel: s.calcLabel || 'Calculate', hasAssume: !!s.assume, assume: s.assume || '',
      ok: !!s.ok, bad: !!s.bad, error: s.error || '', badRole: s.wait ? 'status' : 'alert', badTitle: s.wait ? 'Your result will show here.' : 'Check your inputs.', badStyle: s.wait ? 'background: #F0F9FF; border-color: #BAE6FD; color: #0C4A6E' : '', headLabel: s.headLabel || '', headValue: s.headValue || '', headSub: s.headSub || '',
      tiles: s.tiles || [], hasTiles: (s.tiles || []).length > 0, steps: s.steps || [], hasSteps: (s.steps || []).length > 0,
      notes: (s.notes || []).map(n => { const t = toneMap[n.tone] || toneMap.warn; return { title: n.title || '', text: n.text, bg: t[0], border: t[1], fg: t[2] }; }),
      limit: s.limit || 'Planning estimate only.',
      next: (s.next || []).map((l, i) => ({ label: l.label, href: l.href, cls: i === 0 ? 'wf-btn wf-btn-block' : 'wf-btn wf-btn-o wf-btn-block' })),
      hasChart: !!ch, ch: ch || {},
      hasDiagram: !!s.diagram, dgTitle: s.diagram ? s.diagram.title : '', dgSrc: s.diagram ? s.diagram.src : '', dgAlt: s.diagram ? s.diagram.alt : '', dgCap: s.diagram ? s.diagram.caption || '' : '',
      hasTable: !!tb, tb: tb || {},
      guide: (s.guide || []).map(g => {
        const nt = { ok: ['#F0FDF4', '#16A34A', '#14532D'], info: ['#F0F9FF', '#0EA5E9', '#0C4A6E'], warn: ['#FFFBEB', '#F59E0B', '#78350F'] }[g.note ? g.note.tone : 'info'] || ['#F0F9FF', '#0EA5E9', '#0C4A6E'];
        return { h: g.h, ps: (g.ps || []).map(t => ({ parts: String(t).split(/[⟦⟧]/).map((v, i) => ({ t: v, key: i % 2 === 1, plain: i % 2 === 0 })).filter(v => v.t) })), items: g.items || [], hasItems: (g.items || []).length > 0,
          hasNote: !!g.note, nTitle: g.note ? g.note.title : '', nText: g.note ? g.note.text : '', nBg: nt[0], nBorder: nt[1], nFg: nt[2],
          hasImg: !!g.img, imgSrc: g.img ? g.img.src : '', imgAlt: g.img ? g.img.alt : '', imgCap: g.img ? g.img.cap : '',
          hasTable: !!g.rows, head: g.head || [], rows: (g.rows || []).map(r => ({ cells: r })) };
      }),
      faq: s.faq || [], hasFaq: (s.faq || []).length > 0,
      method: s.method || [], sources: s.sources || [], related: s.related || [], noSubmit: (e) => e.preventDefault(),
      reset: s.reset || (() => {}), reviewed: s.reviewed || '',
      useSteps: (s.fields || []).map(f => f.type === 'select' ? 'Choose “' + f.label + '”.' : f.type === 'check' ? 'Tick “' + f.label + '” if it applies.' : f.type === 'date' ? 'Pick the date for “' + f.label + '”.' : 'Fill in “' + f.label + '”' + (f.unit ? ' in ' + f.unit : '') + '.').concat(['Read the result and the “How this was calculated” steps under it. They update as you type.', 'Use Copy results, Print or Download PDF to keep the numbers, and Reset to start again.']),
      examples: (s.examples || []).map(e => Object.assign({}, e, { hasSteps: (e.steps || []).length > 0 })), hasExamples: (s.examples || []).length > 0
    } };
  }
}

export default Component;
