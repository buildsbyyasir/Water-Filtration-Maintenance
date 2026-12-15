// @generated from source/canvas/tool-booster-pump.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"inc": "30", "tgt": "50", "elev": "15", "gpm": "8"};
const META = {"h1": "Water Pressure Booster Pump Sizing Calculator", "lead": "Work out how much extra pressure your home needs, and the flow a booster pump must deliver.", "assume": "Measure incoming pressure with a gauge while water is flowing if possible. Target pressure is your choice, commonly 40–60 psi.", "limit": "Preliminary sizing; final selection uses manufacturer pump curves.", "method": ["Boost psi = target − incoming + 0.433 × elevation (ft)", "Head ft = psi × 2.31", "Water hp = GPM × head ÷ 3,960"], "sources": ["Pump manufacturer curves", "Local plumbing code and utility rules"], "related": [{"label": "Low water pressure", "href": "prob-low-water-pressure.dc.html"}, {"label": "Head loss calculator", "href": "tool-head-loss.dc.html"}], "next": [{"label": "Find a licensed plumber", "href": "LocalLookup.dc.html"}, {"label": "Check pressure loss first", "href": "tool-head-loss.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["Incoming 40 psi, target 60 psi, highest fixture 10 ft above the meter: boost = 60 − 40 + 0.433 × 10 = 24.3 psi. Head = 24.3 × 2.31 ≈ 56 ft. At 10 GPM, water horsepower = 10 × 56 ÷ 3,960 ≈ 0.14 hp before pump and motor efficiency."], "items": []}, {"h": "Before you buy a booster", "ps": [], "items": ["Check for a clogged filter, failing pressure-reducing valve or partly closed main valve.", "Ask your utility about pressure in your area and any backflow-prevention rules.", "On a well, adjust the pressure switch range only within the pump and tank ratings."]}], "faq": [{"q": "How much pressure boost do I need?", "a": "The difference between target and incoming pressure, plus about 0.433 psi per foot your highest fixture sits above the meter."}, {"q": "Is water horsepower the motor size?", "a": "No. Divide by pump efficiency, then pick a motor size from the maker’s pump curve."}]};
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

    const fields = [F('inc', 'Incoming pressure (measured)', 'psi'), F('tgt', 'Target pressure at fixtures', 'psi'), F('elev', 'Rise to highest fixture', 'ft'), F('gpm', 'Peak flow needed', 'GPM')];
    const a = n('inc'), t = n('tgt'), e = n('elev'), q = n('gpm');
    if (!(a >= 0 && t > 0 && q > 0 && isFinite(e))) r = { bad: true, error: 'Enter incoming pressure, target pressure, elevation and peak flow.', fields };
    else {
      const boost = t - a + 0.433 * e;
      if (boost <= 0) r = { ok: true, fields, headLabel: 'Boost needed', headValue: 'None', headSub: 'Incoming pressure already meets the target at the highest fixture. Look for restrictions instead (filters, valves, scale).', tiles: [], notes: [{ tone: 'info', title: 'Check first:', text: 'clogged filters and partly closed valves often explain low pressure.' }] };
      else {
        const ft = boost * 2.31;
        r = { ok: true, fields, headLabel: 'Boost needed', headValue: fmt(boost, 1) + ' psi at ' + fmt(q, 1) + ' GPM', headSub: 'Choose a booster whose pump curve adds at least ' + fmt(ft) + ' ft of head at this flow.',
          tiles: [{ label: 'Boost head', value: fmt(ft) + ' ft' }, { label: 'Elevation loss', value: fmt(0.433 * e, 1) + ' psi' }, { label: 'Water horsepower', value: (q * ft / 3960).toFixed(2) + ' hp' }],
          steps: ['Boost = target − incoming + 0.433 × elevation', 'Head (ft) = psi × 2.31', 'Water hp = GPM × head ÷ 3,960'],
          notes: [{ tone: 'warn', title: 'Codes and utilities:', text: 'some utilities restrict booster pumps on service lines and may require backflow protection; well systems may need storage. Check with your utility and a licensed plumber.' }] };
      }
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
