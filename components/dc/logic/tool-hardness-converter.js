// @generated from source/canvas/tool-hardness-converter.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"v": "15", "u": "gpg"};
const META = {"h1": "Water Hardness & Unit Converter", "lead": "Instant two-way conversion between gpg, mg/L, ppm, mmol/L and °dH — with the WQA and USGS classification for your result.", "assume": "Values are expressed as calcium carbonate (CaCO₃) equivalents, which is how most labs and test strips report total hardness.", "limit": "Classification depends on the scale used; WQA and USGS draw the lines differently.", "method": ["mg/L and ppm are treated as equal for drinking water", "WQA scale: soft < 1 gpg; slightly hard 1–3.5; moderately hard 3.5–7; hard 7–10.5; very hard > 10.5", "USGS scale: soft 0–60 mg/L; moderately hard 61–120; hard 121–180; very hard > 180"], "sources": ["Water Quality Association — hardness classification", "USGS — Hardness of Water", "Engineering ToolBox (from USGS) — Soft or hard water conversions", "GE Appliances — Water softener: the effect of iron", "University of Nebraska–Lincoln Extension G1274 — Hardness classification (WQA table)", "Vermont Department of Health — Hardness in drinking water"], "related": [{"label": "Hard water deposits", "href": "prob-hard-water-deposits.dc.html"}, {"label": "Softener sizing calculator", "href": "SoftenerCalc.dc.html"}], "next": [{"label": "Size a softener", "href": "SoftenerCalc.dc.html"}, {"label": "Analyze a full water test", "href": "ReportAnalyzer.dc.html"}], "guide": [{"h": "Quick conversions", "ps": [], "items": ["1 grain per gallon (gpg) ≈ 17.1 mg/L as calcium carbonate.", "mg/L and ppm are treated as equal for drinking water.", "Example (our arithmetic): 171 mg/L ÷ 17.1 = 10 gpg."]}, {"h": "Which scale to use", "ps": ["Softener makers size equipment in grains per gallon. Lab reports and utility reports usually use mg/L. The USGS and WQA scales on this page label the same numbers slightly differently, so compare like with like."], "items": []}, {"h": "More conversions", "ps": [], "items": ["1 mg/L as CaCO₃ ≈ 0.058 grains per gallon.", "1 mg/L ≈ 0.1 French degrees (°f) and ≈ 0.07 Clark (English) degrees.", "1 mmol/L of hardness = 100 mg/L as CaCO₃ (our arithmetic from the molar mass of calcium carbonate).", "Iron adjustment for softener settings: softener makers such as GE, Rheem and Morton say to add about 5 gpg for every 1 ppm of clear-water iron."]}, {"h": "Classification tables differ", "ps": ["USGS calls 61 – 120 mg/L moderately hard and over 180 mg/L very hard; the Water Quality Association table used by some extension services adds a “slightly hard” band from about 17 to 60 mg/L; Vermont’s health department calls water hard from 151 mg/L. Always compare a number with the same table."], "items": []}], "faq": [{"q": "How do I convert mg/L to grains per gallon?", "a": "Divide mg/L by about 17.1."}, {"q": "What hardness needs a softener?", "a": "Many owners consider treatment above about 7 gpg (120 mg/L), where scale problems become common."}, {"q": "How do I account for iron when setting a softener?", "a": "Softener makers commonly say to add about 5 gpg to the hardness setting for each 1 ppm of clear-water iron; check your manual."}]};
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

    const fields = [F('v', 'Hardness value', ''), Sel('u', 'Unit', [['gpg', 'grains per gallon (gpg)'], ['mgl', 'mg/L as CaCO₃'], ['ppm', 'ppm as CaCO₃'], ['mmol', 'mmol/L'], ['dh', 'German degrees (°dH)']])];
    const v = n('v');
    if (!(v >= 0)) r = { bad: true, error: 'Enter a hardness value of 0 or more.', fields };
    else {
      const mg = { gpg: v * 17.1, mgl: v, ppm: v, mmol: v * 100.09, dh: v * 17.848 }[s.u];
      const gpg = mg / 17.1;
      const wqa = gpg < 1 ? 'Soft' : gpg <= 3.5 ? 'Slightly hard' : gpg <= 7 ? 'Moderately hard' : gpg <= 10.5 ? 'Hard' : 'Very hard';
      const usgs = mg <= 60 ? 'Soft' : mg <= 120 ? 'Moderately hard' : mg <= 180 ? 'Hard' : 'Very hard';
      r = { ok: true, fields, headLabel: 'Hardness', headValue: fmt(gpg, 1) + ' gpg = ' + fmt(mg, 0) + ' mg/L', headSub: 'WQA class: ' + wqa + ' · USGS class: ' + usgs,
        tiles: [{ label: 'gpg', value: fmt(gpg, 2) }, { label: 'mg/L or ppm as CaCO₃', value: fmt(mg, 1) }, { label: 'mmol/L', value: fmt(mg / 100.09, 2) }, { label: '°dH', value: fmt(mg / 17.848, 2) }],
        steps: ['1 gpg = 17.1 mg/L as CaCO₃', '1 mmol/L = 100.09 mg/L as CaCO₃', '1 °dH = 17.848 mg/L as CaCO₃'],
        notes: [{ tone: 'info', title: 'Not a health measure:', text: 'there is no federal drinking-water limit for hardness. It affects scale, soap use and appliances.' }] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
