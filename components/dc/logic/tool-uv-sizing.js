// @generated from source/canvas/tool-uv-sizing.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"gpm": "10", "uvt": "", "fe": "0.1", "mn": "0.02", "hard": "5", "ntu": "0.5", "tan": false};
const META = {"h1": "Well Water UV Sterilizer Sizing & Flow Rate Calculator", "lead": "Check that a UV system can treat your peak flow and that your water is clear enough for UV to work.", "assume": "Pretreatment guidelines shown (iron 0.3 mg/L, manganese 0.05 mg/L, hardness 7 gpg, turbidity 1 NTU) are commonly published by UV manufacturers — your model’s manual may differ.", "limit": "UV inactivates microbes only. Fix the bacterial source first and retest after installation.", "method": ["Rated flow at Class A dose ≥ peak flow", "Water quality compared with typical pretreatment limits", "UVT below the rating basis requires manufacturer derating"], "sources": ["NSF/ANSI 55 — Ultraviolet microbiological water treatment systems", "UV manufacturer installation manuals (VIQUA and others: water quality limits, lamp life)", "CDC — private well disinfection guidance"], "related": [{"label": "UV disinfection explained", "href": "tr-uv-disinfection.dc.html"}, {"label": "Peak flow calculator", "href": "tool-peak-flow.dc.html"}], "next": [{"label": "Compare UV systems", "href": "hub-products.dc.html"}, {"label": "Get installer quotes", "href": "LocalLookup.dc.html"}], "diagram": {"title": "Inside a whole-house UV system: prefilter, sleeve, lamp and sensor", "src": "/_blob/14d2583f94dc101f66258806ca577bf8", "alt": "Whole-house UV system: sediment prefilter, stainless reactor chamber with quartz sleeve and UV lamp, UV intensity sensor and controller with lamp-life alarms."}, "guide": [{"h": "Sizing in two checks", "ps": [], "items": ["Choose a unit rated at or above your peak flow at the Class A dose.", "Make sure water meets the maker’s pretreatment limits (iron, manganese, hardness, turbidity, UVT)."]}, {"h": "Why pretreatment matters", "ps": ["UV light must reach every microbe. Particles, iron and scale on the quartz sleeve shield microbes and cut the dose, so the system can pass unsafe water while appearing to run normally."], "items": []}, {"h": "Typical pretreatment limits from maker manuals", "ps": ["Several residential UV manuals (VIQUA and others) list the same water limits for their rated dose. Test for each before you size:"], "items": ["Iron: below 0.3 mg/L.", "Manganese: below 0.05 mg/L.", "Hardness: below 7 grains per gallon (120 mg/L); above that, the manuals say to soften.", "Turbidity: below 1 NTU.", "Tannins: below 0.1 mg/L.", "UV transmittance (UVT): above 75% for most models; some makers require 85%."]}, {"h": "Upkeep that keeps the dose", "ps": [], "items": ["Replace the lamp every year — manuals rate lamps for about 9,000 hours, and output fades before the lamp goes dark.", "Clean the quartz sleeve when you change the lamp, more often on hard water.", "Change the sediment prefilter on schedule.", "Disinfect the plumbing after installing UV, and test for bacteria afterward."]}], "faq": [{"q": "What size UV system do I need?", "a": "One rated for your peak flow at an NSF/ANSI 55 Class A dose, with water pretreated to the maker’s limits."}, {"q": "Does UV work with hard water?", "a": "Most manuals say hardness should be under 7 grains per gallon; above that, soften the water first so scale does not coat the sleeve."}, {"q": "How often should a UV lamp be replaced?", "a": "Every year, per most maker manuals, even if it still lights."}]};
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

    const fields = [F('gpm', 'Peak flow', 'GPM'), F('uvt', 'UV transmittance (if tested)', '%'), F('fe', 'Iron', 'mg/L'), F('mn', 'Manganese', 'mg/L'), F('hard', 'Hardness', 'gpg'), F('ntu', 'Turbidity', 'NTU'), C('tan', 'Tannins present', { wide: true })];
    const q = n('gpm'), u = n('uvt');
    if (u > 100) r = { bad: true, error: 'UV transmittance is a percentage, from 0 to 100.', fields };
    else if (!(q > 0)) r = { bad: true, error: 'Enter your peak flow in GPM (see the peak flow calculator).', fields };
    else {
      const chk = [['Iron', n('fe'), 0.3, 'mg/L'], ['Manganese', n('mn'), 0.05, 'mg/L'], ['Hardness', n('hard'), 7, 'gpg'], ['Turbidity', n('ntu'), 1, 'NTU']];
      const fails = chk.filter(([, v, lim]) => isFinite(v) && v > lim);
      const notes = fails.map(([l, v, lim, un]) => ({ tone: 'warn', title: l + ' ' + v + ' ' + un + ' —', text: 'above a commonly published UV pretreatment guideline (' + lim + ' ' + un + '). Treat it first or confirm with the UV manufacturer.' }));
      if (s.tan) notes.push({ tone: 'warn', title: 'Tannins —', text: 'absorb UV light strongly; most manufacturers require removal or a lower-flow rating.' });
      if (isFinite(u) && u < 75) notes.push({ tone: 'danger', title: 'UVT ' + u + '% —', text: 'below the 75% that most residential UV manuals set as the minimum. Treat the water first; a UV unit alone cannot be relied on.' });
      else if (isFinite(u) && u < 95) notes.push({ tone: 'info', title: 'UVT ' + u + '% —', text: 'many flow ratings assume about 95% UVT. Use the manufacturer’s derating table for lower UVT.' });
      const blank = chk.filter(([, v]) => !isFinite(v)).map(([l]) => l.toLowerCase());
      if (blank.length) notes.push({ tone: 'warn', title: 'Still to test:', text: blank.join(', ') + '. UV cannot be sized safely until these are known.' });
      else if (!fails.length && !s.tan && !(u < 75)) notes.push({ tone: 'ok', title: 'Pretreatment check passed', text: 'for the values entered. Add 5-micron (or as specified) pre-filtration.' });
      r = { ok: true, fields, headLabel: 'Choose a UV system rated for at least', headValue: fmt(q, 1) + ' GPM at NSF/ANSI 55 Class A', headSub: 'Class A = 40 mJ/cm² dose at the rated flow. Rated flow must be at or above your peak, at your UVT.',
        tiles: [{ label: 'Pretreatment issues', value: String(fails.length + (s.tan ? 1 : 0) + (u < 75 ? 1 : 0)) }, { label: 'UVT basis', value: isFinite(u) ? u + '%' : 'not tested' }], notes,
        steps: ['Required rating ≥ peak flow (' + fmt(q, 1) + ' GPM)', 'Compare each pretreatment value with the guideline', 'Apply UVT derating from the manufacturer if UVT is below its rating basis'] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
