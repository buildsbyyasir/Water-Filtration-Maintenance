// @generated from source/canvas/tool-drain-field.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"flow": "450", "rate": "", "w": "2", "perc": ""};
const META = {"h1": "Septic Drain Field Sizing Calculator", "lead": "See how daily flow and your soil’s permitted loading rate translate into drain field area and trench length.", "assume": "No loading rate is assumed — codes publish their own tables linking percolation results to application rates.", "limit": "Not a build-ready design. Site conditions, separation to groundwater and setbacks often change the result.", "method": ["Absorption area = daily flow ÷ application rate", "Trench length = area ÷ trench width"], "sources": ["Your state onsite wastewater code — soil loading tables", "US EPA Onsite Wastewater Treatment Systems Manual"], "related": [{"label": "Septic tank size", "href": "tool-septic-size.dc.html"}, {"label": "Septic warning signs", "href": "prob-septic-warning-signs.dc.html"}], "next": [{"label": "Septic rules in your state", "href": "StatePage.dc.html"}, {"label": "Find a licensed designer", "href": "LocalLookup.dc.html"}]};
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

    const fields = [F('flow', 'Daily design flow', 'gal/day'), F('rate', 'Application (loading) rate from your code', 'gal/day/ft²', { help: 'Look this up for your soil’s percolation result.' }), F('w', 'Trench width', 'ft'), F('perc', 'Percolation test result (for your records)', 'min/inch')];
    const q = n('flow'), a = n('rate'), w = n('w');
    if (!(q > 0 && w > 0)) r = { bad: true, error: 'Enter a daily design flow and trench width.', fields };
    else if (!(a > 0)) r = { bad: true, error: 'Enter the application rate from your state or local code for your soil’s percolation result. We do not guess loading rates.', fields };
    else { const area = q / a; r = { ok: true, fields, headLabel: 'Preliminary absorption area', headValue: fmt(area) + ' ft²', headSub: 'About ' + fmt(area / w) + ' ft of ' + w + '-ft-wide trench, before any code adjustments.',
      tiles: [{ label: 'Trench length', value: fmt(area / w) + ' ft' }, { label: 'Loading rate used', value: a + ' gal/day/ft²' }],
      steps: ['Area = ' + q + ' gal/day ÷ ' + a + ' gal/day/ft² = ' + fmt(area) + ' ft²', 'Trench length = area ÷ width = ' + fmt(area / w) + ' ft'],
      notes: [{ tone: 'danger', title: 'Educational estimate only.', text: 'Local codes, site evaluation, setbacks and a licensed designer control the final drain field.' }] }; }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
