// @generated from source/canvas/tool-iron-filter.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"gpm": "5", "svc": "5", "bw": "12", "well": "10", "fe": "3", "h2s": "1", "ph": "7.2"};
const META = {"h1": "Well Water Iron, Manganese & Sulfur Filter Sizing Calculator", "lead": "Pick a tank diameter for an oxidizing iron/sulfur filter and confirm your well can backwash it.", "assume": "Service and backwash rates are starting inputs — replace them with the values on your chosen media’s data sheet. Tank sizes are common nominal diameters.", "limit": "Preliminary sizing. Media choice depends on iron, manganese, H₂S, pH, oxygen and iron bacteria — have a professional confirm.", "method": ["Bed area = π (d/12)² ÷ 4", "Service capacity = area × service rate ≥ peak flow", "Backwash flow = area × backwash rate ≤ well output"], "sources": ["Media manufacturer data sheets", "State cooperative extension iron removal guides", "Clack Corporation — Birm data sheet", "Penn State Extension — Iron and manganese in private water systems", "Virginia Cooperative Extension 442-656 — Iron and manganese in household water", "Connecticut DPH — Iron and manganese in private well water"], "related": [{"label": "Iron & sulfur removal systems", "href": "tr-iron-sulfur-removal.dc.html"}, {"label": "Peak flow calculator", "href": "tool-peak-flow.dc.html"}], "next": [{"label": "Build a treatment plan", "href": "SystemBuilder.dc.html"}, {"label": "Get installer quotes", "href": "LocalLookup.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["A 10-inch tank has a bed area of π × (10 ÷ 12)² ÷ 4 ≈ 0.55 ft². If the media maker lists a service rate of 5 gpm/ft², the tank serves about 0.55 × 5 ≈ 2.7 gpm — check that against your peak flow. Use the media’s published rates, not this example."], "items": []}, {"h": "Why backwash flow matters", "ps": ["Backwashing filters need a strong flow to lift and clean the bed. If your well cannot supply the required backwash rate, the filter will foul — a common reason iron filters fail."], "items": []}, {"h": "Published figures for one common media (Birm)", "ps": ["Clack’s data sheet for Birm lists a service flow of 3.5 – 5 gpm per square foot, a backwash rate of 10 – 12 gpm per square foot, a bed depth of 30 – 36 inches and freeboard of at least 50% of bed depth. One distributor’s sizing table for a 10 × 54 inch tank with 1.5 ft³ of Birm shows a recommended service flow of about 1.9 gpm and a backwash flow of 4.5 gpm at 40 °F. Notice that backwash flow is more than twice the service flow — size from the backwash number your well can actually deliver."], "items": []}, {"h": "Which method fits your test result", "ps": ["Extension guides give rough ranges for combined iron and manganese:"], "items": ["Water softener: dissolved iron under 5 mg/L, pH above 6.7 and hardness 3 – 20 gpg (Penn State).", "Phosphate feed: up to 3 mg/L combined; it keeps iron dissolved rather than removing it (Virginia Extension).", "Oxidizing filter: up to about 15 mg/L combined (Virginia Extension; Connecticut DPH).", "Oxidation followed by filtration: the most effective option above 10 mg/L combined (Penn State)."]}], "faq": [{"q": "What size iron filter do I need?", "a": "One whose bed area meets your peak flow at the media’s service rate, with backwash flow your well can supply."}, {"q": "Do I need a lab test first?", "a": "Yes — iron, manganese, hydrogen sulfide and pH all change which media works."}, {"q": "How much backwash flow does an iron filter need?", "a": "It depends on the media and tank size. For Birm, Clack lists 10 – 12 gpm per square foot of bed area — often more than twice the service flow."}]};
class Component extends DCLogic {
  constructor(p) { super(p); this.state = Object.assign({}, DEF); }
  renderVals() {
    const s = this.state;
    const n = (k) => { const v = parseFloat(s[k]); return isFinite(v) ? v : NaN; };
    const F = (id, label, unit, extra) => Object.assign({ label, unit, value: s[id], onChange: (e) => this.setState({ [id]: e.target.value }) }, extra || {});
    const C = (id, label, extra) => Object.assign({ type: 'check', label, checked: !!s[id], onChange: () => this.setState({ [id]: !this.state[id] }) }, extra || {});
    const Sel = (id, label, opts, extra) => Object.assign({ type: 'select', label, value: s[id], options: opts.map(([v, l]) => ({ v, l })), onChange: (e) => this.setState({ [id]: e.target.value }) }, extra || {});
    const fmt = (x, d) => Number(x).toLocaleString('en-US', { maximumFractionDigits: d == null ? 0 : d });
    const money = (x) => '$' + Number(x).toLocaleString('en-US', { maximumFractionDigits: 0 });
    let r = { ok: false, bad: false };

    const fields = [F('gpm', 'Peak flow', 'GPM'), F('svc', 'Media service rate (data sheet)', 'GPM/ft²'), F('bw', 'Media backwash rate (data sheet)', 'GPM/ft²'), F('well', 'Well pump output', 'GPM'), F('fe', 'Iron + manganese', 'mg/L', { help: 'From your lab report.' }), F('h2s', 'Hydrogen sulfide', 'mg/L'), F('ph', 'pH', '')];
    const q = n('gpm'), sv = n('svc'), bw = n('bw'), w = n('well');
    if (!(q > 0 && sv > 0 && bw > 0)) r = { bad: true, error: 'Enter peak flow and the service and backwash rates from your media’s data sheet.', fields };
    else {
      const sizes = [8, 9, 10, 12, 13, 14, 16];
      const area = (d) => Math.PI * Math.pow(d / 12, 2) / 4;
      const d = sizes.find(x => area(x) * sv >= q);
      if (!d) r = { bad: true, error: 'Peak flow is beyond a 16-inch tank at this service rate — a twin-tank or commercial design is needed.', fields };
      else {
        const A = area(d), bwq = A * bw;
        const notes = [];
        if (isFinite(w) && w < bwq) notes.push({ tone: 'danger', title: 'Backwash flow too high for your well.', text: 'The tank needs ' + bwq.toFixed(1) + ' GPM to backwash but the pump supplies ' + w + ' GPM. Consider a different media, a smaller tank with lower peak flow, or a backwash-storage design.' });
        if (!isFinite(w)) notes.push({ tone: 'warn', title: 'Add your well pump output.', text: 'Without it, this page cannot tell whether the well can backwash this tank.' });
        const fe = n('fe'), h2 = n('h2s'), ph = n('ph');
        if (fe > 15) notes.push({ tone: 'danger', title: 'Iron and manganese ' + s.fe + ' mg/L —', text: 'above the roughly 15 mg/L that Virginia Extension and Connecticut DPH give for oxidizing filters. Ask about oxidation followed by filtration.' });
        else if (fe > 10) notes.push({ tone: 'warn', title: 'Iron and manganese ' + s.fe + ' mg/L —', text: 'Penn State Extension calls oxidation followed by filtration the most effective option above 10 mg/L combined. Compare it with a single oxidizing filter.' });
        else if (fe > 0) notes.push({ tone: 'ok', title: 'Iron and manganese ' + s.fe + ' mg/L —', text: 'within the range extension guides give for an oxidizing filter (up to about 15 mg/L combined).' });
        if (h2 > 0) notes.push({ tone: 'info', title: 'Hydrogen sulfide ' + s.h2s + ' mg/L —', text: 'check that the media’s data sheet lists a limit above this figure; not every iron media is rated for sulfur.' });
        notes.push({ tone: 'info', title: 'Check pH:', text: isFinite(ph) ? 'your pH is ' + s.ph + '. Confirm it is inside the working range on the media’s data sheet.' : 'each media has a working pH range. Add your test result and compare it with the data sheet.' });
        r = { ok: true, fields, headLabel: 'Minimum tank diameter', headValue: d + '-inch tank', headSub: 'Bed area ' + A.toFixed(2) + ' ft² · service capacity ' + (A * sv).toFixed(1) + ' GPM · backwash ' + bwq.toFixed(1) + ' GPM',
          tiles: [{ label: 'Bed area', value: A.toFixed(2) + ' ft²' }, { label: 'Service capacity', value: (A * sv).toFixed(1) + ' GPM' }, { label: 'Backwash flow needed', value: bwq.toFixed(1) + ' GPM' }], notes,
          steps: ['Area = π × (d ÷ 12)² ÷ 4', 'Smallest tank where area × service rate ≥ peak flow', 'Backwash flow = area × backwash rate; compare with well output'] };
      }
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
