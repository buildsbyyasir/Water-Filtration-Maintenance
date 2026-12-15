// @generated from source/canvas/tool-well-testing.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"never": true, "ag": false, "sep": true, "mine": false, "old": false, "flood": false, "geo": false, "infant": false, "work": false};
const META = {"h1": "Private Well Water Testing Planner", "lead": "Separate what official guidance recommends for every private well from extra tests suggested by your surroundings and history.", "assume": "Green items come from CDC’s annual testing recommendation. Blue items are context-based considerations to discuss with a state-certified lab or your health department.", "limit": "Planner only — not a diagnosis. Your state or county may recommend additional tests.", "method": ["Always: total coliform, nitrate, TDS and pH yearly (CDC)", "Each ticked condition adds related tests with the reason shown", "Labels show which items are official guidance and which are context"], "sources": ["CDC — Private Ground Water Wells: testing", "US EPA — Private Drinking Water Wells", "State health department well programs"], "related": [{"label": "Water quality report analyzer", "href": "ReportAnalyzer.dc.html"}, {"label": "Risk assessment", "href": "tool-risk.dc.html"}], "next": [{"label": "Find a state-certified lab", "href": "LocalLookup.dc.html"}, {"label": "Analyze results later", "href": "ReportAnalyzer.dc.html"}], "inTitle": "1. About your well", "outTitle": "2. Your testing plan", "guide": [{"h": "The baseline every year", "ps": ["CDC recommends testing private wells every year for total coliform bacteria, nitrate, total dissolved solids and pH. The planner adds tests based on your answers and shows the reason for each."], "items": []}, {"h": "Make results count", "ps": [], "items": ["Use a state-certified lab.", "Follow the lab’s bottle and timing instructions.", "Keep results to compare year to year.", "Check your state page for local programs and free tests."]}], "faq": [{"q": "What should I test my well water for?", "a": "At least yearly coliform bacteria, nitrate, TDS and pH, plus local concerns like arsenic, uranium or radon."}]};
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

    const fields = [C('never', 'Not tested in the last 12 months', { wide: true }), C('ag', 'Farming, livestock or orchards nearby', { wide: true }), C('sep', 'Septic system on the property or nearby', { wide: true }), C('mine', 'Mining, gas drilling or industry nearby', { wide: true }), C('old', 'Home or plumbing built before 1986', { wide: true }), C('flood', 'Recent flooding or well-cap damage', { wide: true }), C('geo', 'Local reports of arsenic, radon or uranium', { wide: true }), C('infant', 'Infant or pregnant person in the home', { wide: true }), C('work', 'Recent well or pump work', { wide: true })];
    const off = [['Total coliform bacteria', 'CDC annual recommendation'], ['Nitrate', 'CDC annual recommendation'], ['Total dissolved solids', 'CDC annual recommendation'], ['pH', 'CDC annual recommendation']];
    const ctx = [];
    if (s.ag) ctx.push(['Nitrate (more often) and pesticides used locally', 'Agricultural land use']);
    if (s.sep) ctx.push(['Nitrate and coliform after heavy rain', 'Nearby septic system']);
    if (s.mine) ctx.push(['Metals, chloride, VOCs relevant to the activity', 'Mining or industry']);
    if (s.old) ctx.push(['Lead and copper at the tap', 'Pre-1986 plumbing materials']);
    if (s.flood || s.work) ctx.push(['Coliform / E. coli now, not just annually', 'Flooding or well work']);
    if (s.geo) ctx.push(['Arsenic, radon, uranium as advised locally', 'Local geology reports']);
    if (s.infant) ctx.push(['Nitrate — confirm before preparing formula', 'Infants are particularly sensitive']);
    const notes = off.map(([t, w]) => ({ tone: 'ok', title: t + ' —', text: 'Official guidance: ' + w + '.' })).concat(ctx.map(([t, w]) => ({ tone: 'info', title: t + ' —', text: 'Context-based consideration: ' + w + '.' })));
    r = { ok: true, fields, headLabel: 'Tests to discuss with a certified lab', headValue: (off.length + ctx.length) + ' items', headSub: s.never ? 'You have not tested in the last year — start with the four annual tests.' : 'Keep the four annual tests, plus the context items below.',
      tiles: [{ label: 'Official (CDC) items', value: String(off.length) }, { label: 'Context-based items', value: String(ctx.length) }], notes };

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
