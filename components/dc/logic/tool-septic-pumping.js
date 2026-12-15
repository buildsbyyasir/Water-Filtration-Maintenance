// @generated from source/canvas/tool-septic-pumping.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"gal": "1000", "occ": "4", "disp": false, "yrs": "3"};
const META = {"h1": "Septic Tank Pumping Frequency Calculator", "lead": "A planning estimate of when to inspect and pump, built around EPA guidance and adjusted for how heavily your tank is used.", "assume": "The occupancy bands are a planning heuristic within EPA’s typical 3–5-year range, not a published standard. Actual timing comes from measured sludge and scum.", "limit": "Planning estimate only. Alternative and aerobic systems often have service contracts with their own schedules.", "method": ["Occupancy ratio = people ÷ (tank gallons ÷ 1,000)", "Bands: ≤2 → 4–5 yrs; ≤3 → 3–4; ≤4 → 2–3; more → 1–2", "Garbage disposal shortens the window by one year"], "sources": ["US EPA SepticSmart — pumping and inspection guidance", "State onsite wastewater programs"], "related": [{"label": "Septic maintenance planner", "href": "tool-septic-planner.dc.html"}, {"label": "Septic warning signs", "href": "prob-septic-warning-signs.dc.html"}], "next": [{"label": "Book a septic inspection", "href": "LocalLookup.dc.html"}, {"label": "Create reminders", "href": "tool-septic-planner.dc.html"}], "diagram": {"title": "Scum, effluent and sludge layers inside the tank", "src": "/_blob/f9f4edcdd006d1c69a8fd65f087b5fce", "alt": "Cross-section of a conventional septic system: house sewer, inlet baffle, scum, effluent and sludge layers, outlet baffle with effluent filter, risers, distribution box and drain-field trenches."}, "guide": [{"h": "Worked example (our arithmetic)", "ps": ["A 1,000-gallon tank with 4 people has an occupancy ratio of 4 ÷ (1,000 ÷ 1,000) = 4, which falls in the 2–3 year planning band. With a garbage disposal, the band shortens to 1–2 years."], "items": []}, {"h": "What really sets the schedule", "ps": [], "items": ["Measured sludge and scum depth at inspection.", "Water use and leaks.", "What goes down the drains.", "System type and local rules."]}], "faq": [{"q": "How often should a 1,000-gallon septic tank be pumped?", "a": "EPA says typically every three to five years; heavy use can need it sooner. Inspection decides."}]};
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

    const fields = [F('gal', 'Tank capacity', 'gal'), F('occ', 'People in household', ''), F('yrs', 'Years since last pumping', 'yrs'), C('disp', 'Garbage disposal in use', { wide: true })];
    const g = n('gal'), o = n('occ'), y = n('yrs');
    if (!(g >= 300 && o >= 1 && y >= 0)) r = { bad: true, error: 'Enter a tank size (300+ gal), at least one person and years since pumping.', fields };
    else {
      const ratio = o / (g / 1000);
      let w = ratio <= 2 ? [4, 5] : ratio <= 3 ? [3, 4] : ratio <= 4 ? [2, 3] : [1, 2];
      if (s.disp) w = [Math.max(1, w[0] - 1), Math.max(1, w[1] - 1)];
      const status = y >= w[1] ? ['danger', 'Overdue for a check.', 'Schedule an inspection and likely pumping.'] : y >= w[0] ? ['warn', 'Due for a check.', 'Book an inspection to measure sludge and scum.'] : ['ok', 'Within the suggested window.', 'Keep EPA’s three-year inspection rhythm.'];
      r = { ok: true, fields, headLabel: 'Suggested review window', headValue: 'every ' + w[0] + '–' + w[1] + ' years', headSub: 'Pump when inspection shows it is needed — that measurement overrides this estimate.',
        tiles: [{ label: 'People per 1,000 gal', value: fmt(ratio, 1) }, { label: 'Since last pumping', value: y + ' years' }, { label: 'Inspection', value: y >= 3 ? 'due now' : 'in ' + (3 - y) + ' yr' }],
        steps: ['Occupancy ratio = ' + o + ' ÷ (' + g + ' ÷ 1,000) = ' + fmt(ratio, 2), 'Window from ratio, shortened by 1 year with a garbage disposal', 'EPA: inspect at least every 3 years; pump typically every 3–5 years'],
        notes: [{ tone: status[0], title: status[1], text: status[2] }, { tone: 'info', title: 'How pros decide:', text: 'EPA says a tank needs pumping if the scum bottom is within 6 inches of the outlet or the sludge top is within 12 inches of it.' }] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
