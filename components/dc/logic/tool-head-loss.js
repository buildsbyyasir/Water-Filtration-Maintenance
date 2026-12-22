// @generated from source/canvas/tool-head-loss.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"elev": "20", "len": "100", "fit": "6", "eq": "2", "d": "0.75", "c": "150", "q": "8", "p0": "50"};
const META = {"h1": "Water Pressure & Static Head Loss Calculator", "lead": "Estimate how much pressure you lose lifting water uphill and pushing it through pipe and fittings.", "assume": "Static head uses 0.433 psi per foot of water. Friction uses the Hazen-Williams equation for water at ordinary temperatures. Inside diameters are nominal; actual ID varies by pipe type.", "limit": "Estimate only. Fitting losses vary by type and size; equipment such as filters and meters adds its own pressure drop.", "method": ["Static loss = 0.433 × elevation (ft)", "Hazen-Williams (psi per ft) = 4.52 × Q^1.85 ÷ (C^1.85 × d^4.87)", "Total = static + friction × (length + fittings × equivalent length)"], "sources": ["Hazen-Williams equation — standard hydraulic references", "Pipe manufacturer inside-diameter tables", "Bentley WaterCAD — Hazen-Williams roughness values", "Engineering ToolBox — Hazen-Williams coefficients", "Benjamin Franklin Plumbing — How long will your pipes last", "International Code Council — International Plumbing Code, Table 604.3"], "related": [{"label": "Peak flow calculator", "href": "tool-peak-flow.dc.html"}, {"label": "Low water pressure", "href": "prob-low-water-pressure.dc.html"}, {"label": "Well pump sizing", "href": "tool-well-pump.dc.html"}], "next": [{"label": "Size a well pump", "href": "tool-well-pump.dc.html"}, {"label": "Troubleshoot low pressure", "href": "prob-low-water-pressure.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["Lifting water 20 ft costs 0.433 × 20 ≈ 8.7 psi of static pressure before any friction loss. Long runs, small pipe and many fittings add friction on top."], "items": []}, {"h": "Reducing pressure loss", "ps": [], "items": ["Use larger pipe for long runs.", "Reduce fittings where possible.", "Replace old galvanized pipe that has narrowed with scale.", "Check filters and valves for restrictions."]}, {"h": "Typical C values", "ps": ["Design references list these Hazen-Williams roughness values; lower C means more friction:"], "items": ["PVC and CPVC: 150 (some references use 140).", "Polyethylene: 140.", "Copper: 130–140.", "Galvanized iron: 120.", "Cast iron, 20 years old: about 89–100."]}, {"h": "Why old pipe matters", "ps": ["C falls as pipe ages and scales. Bentley’s WaterCAD reference shows new cast iron at 130 but about 75–90 after 30 years — the same flow loses far more pressure in old, rough pipe."], "items": []}, {"h": "Why C matters so much (our arithmetic)", "ps": ["In the Hazen-Williams formula, head loss scales with C to the power of −1.852. Pipe at C = 100 loses about (150 ÷ 100)^1.852 ≈ 2.1 times as much pressure as smooth pipe at C = 150, at the same flow."], "items": []}, {"h": "Old galvanized pipe", "ps": ["Plumbers commonly quote 20–50 years of life for galvanized steel supply pipe. As it scales inside, both C and the open diameter shrink, so the loss grows faster than C alone suggests."], "items": []}], "faq": [{"q": "How much pressure do I lose per foot of height?", "a": "About 0.433 psi per foot of vertical rise."}, {"q": "What is the C factor?", "a": "A Hazen-Williams roughness value; smoother pipe has a higher C and less friction."}, {"q": "What C factor should I use for PEX?", "a": "Use the value in the pipe maker’s data; many references use about 140–150 for smooth plastic pipe."}, {"q": "Why is pressure low in an old house?", "a": "Scale inside old galvanized pipe raises friction and narrows the bore; both increase head loss."}]};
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

    const fields = [F('elev', 'Elevation gain', 'ft', { help: 'Negative if the outlet is lower.', neg: true }), F('len', 'Pipe length', 'ft'), F('fit', 'Number of fittings', ''), F('eq', 'Equivalent length per fitting', 'ft'),
      Sel('d', 'Pipe inside diameter', [['0.5', '1/2 in'], ['0.75', '3/4 in'], ['1', '1 in'], ['1.25', '1-1/4 in'], ['1.5', '1-1/2 in']]), Sel('c', 'Pipe material (C factor)', [['150', 'PEX / PVC (C 150)'], ['140', 'Copper (C 140)'], ['100', 'Old galvanized steel (C 100)']]),
      F('q', 'Flow rate', 'GPM'), F('p0', 'Starting pressure (optional)', 'psi')];
    const e = n('elev'), L = n('len'), fit = n('fit'), eq = n('eq'), d = n('d'), Cf = n('c'), q = n('q'), p0 = n('p0');
    if (!(L >= 0 && fit >= 0 && eq >= 0 && q > 0 && isFinite(e))) r = { bad: true, error: 'Enter a flow above 0 and non-negative length, fittings and equivalent length.', fields };
    else {
      const stat = 0.433 * e, tl = L + fit * eq;
      const perFt = 4.52 * Math.pow(q, 1.85) / (Math.pow(Cf, 1.85) * Math.pow(d, 4.87));
      const fr = perFt * tl, tot = stat + fr;
      r = { ok: true, fields, headLabel: 'Total pressure loss', headValue: fmt(tot, 1) + ' psi', headSub: isFinite(p0) && p0 > 0 ? 'Estimated pressure at the outlet: ' + (p0 - tot > 0 ? fmt(p0 - tot, 1) + ' psi' : 'none left') + ' (from ' + p0 + ' psi)' : 'Add a starting pressure to see the outlet pressure.',
        tiles: [{ label: 'Static (elevation)', value: fmt(stat, 1) + ' psi' }, { label: 'Friction', value: fmt(fr, 1) + ' psi' }, { label: 'Equivalent length', value: fmt(tl) + ' ft' }, { label: 'Friction per 100 ft', value: fmt(perFt * 100, 2) + ' psi' }],
        steps: ['Static = 0.433 psi/ft × ' + e + ' ft = ' + fmt(stat, 2) + ' psi', 'Equivalent length = ' + L + ' + ' + fit + ' × ' + eq + ' = ' + fmt(tl) + ' ft', 'Hazen-Williams: P = 4.52 Q^1.85 ÷ (C^1.85 d^4.87) = ' + fmt(perFt, 4) + ' psi/ft', 'Friction = ' + fmt(perFt, 4) + ' × ' + fmt(tl) + ' = ' + fmt(fr, 2) + ' psi'],
        notes: p0 > 0 && p0 - tot <= 0 ? [{ tone: 'danger', title: 'This flow is not possible.', text: 'The losses are larger than the starting pressure, so the pipe cannot carry ' + q + ' GPM. Try a larger pipe, a shorter run or a lower flow.' }] : p0 > 0 && p0 - tot < 20 ? [{ tone: 'warn', title: 'Low pressure at the outlet.', text: 'The plumbing code (IPC Table 604.3) lists 20 psi as the minimum flow pressure at pressure-balancing and thermostatic shower valves, and 8 psi at most ordinary fixtures.' }] : [] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
