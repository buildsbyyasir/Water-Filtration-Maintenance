// @generated from source/canvas/tool-drain-field.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"flow": "450", "rate": "", "w": "2", "perc": ""};
const META = {"h1": "Septic Drain Field Sizing Calculator", "lead": "See how daily flow and your soil’s permitted loading rate translate into drain field area and trench length.", "assume": "No loading rate is assumed — codes publish their own tables linking percolation results to application rates.", "limit": "Not a build-ready design. Site conditions, separation to groundwater and setbacks often change the result.", "method": ["Absorption area = daily flow ÷ application rate", "Trench length = area ÷ trench width"], "sources": ["Your state onsite wastewater code — soil loading tables", "US EPA Onsite Wastewater Treatment Systems Manual", "Washington WAC 246-272A-0234 — Hydraulic loading rates", "E.J. Tyler, University of Wisconsin — Hydraulic wastewater loading rates to soil", "Marin County EHS — Performance evaluation guideline", "National Association of Wastewater Technicians — Inspection standards (2025)", "HomeServe — Drain field repair costs"], "related": [{"label": "Septic tank size", "href": "tool-septic-size.dc.html"}, {"label": "Septic warning signs", "href": "prob-septic-warning-signs.dc.html"}], "next": [{"label": "Septic rules in your state", "href": "StatePage.dc.html"}, {"label": "Find a licensed designer", "href": "LocalLookup.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["If design flow is 450 gallons per day and the soil’s application rate is 0.6 gal/day/ft², absorption area = 450 ÷ 0.6 = 750 ft². With 3-ft-wide trenches, trench length = 750 ÷ 3 = 250 ft. These inputs are examples — your state code and soil evaluation set the real values."], "items": []}, {"h": "What decides the real size", "ps": [], "items": ["A licensed soil evaluator’s perc test or soil profile.", "Your state or county design flow per bedroom.", "Required reserve area and setbacks.", "Whether an alternative system is needed."]}, {"h": "One state’s loading rates", "ps": ["Washington’s rule (WAC 246-272A) has allowed maximum loading rates of 1.0 gal/ft²/day for medium sand, 0.8 for fine sand and 0.6 for very fine sand in some installations. Finer soils such as loams and clays are rated lower. Use your own state’s table — rates differ between codes."], "items": []}, {"h": "Where the design flow comes from", "ps": ["Many designs start from about 150 gallons per day per bedroom, as used in University of Wisconsin research on loading rates. Your state may use a different number."], "items": []}, {"h": "How a working field is tested", "ps": ["Point-of-sale inspectors often run a hydraulic load test. Marin County’s guideline adds about 150 gallons over 20–30 minutes to a gravity system and watches the levels; NAWT says the test fits fields in continuous use for at least 30 days."], "items": []}, {"h": "When the size is not the problem", "ps": [], "items": ["Leaks and running toilets can overload a correctly sized field.", "HomeGuide lists repair or rejuvenation at $1,000–$5,000, checked Dec 17, 2026.", "HomeServe notes clogged lines can sometimes be cleared by jetting."]}], "faq": [{"q": "Can I size my own drain field?", "a": "This gives a planning estimate only; permits require a design approved by your health department."}, {"q": "Why is my soil’s application rate important?", "a": "Slow-draining soil needs more area to absorb the same daily flow."}, {"q": "Why does clay need a bigger drain field?", "a": "Effluent soaks into clay slowly, so codes assign it a lower loading rate and require more area."}, {"q": "What is a hydraulic load test?", "a": "Adding a measured volume of water and watching whether the field accepts it without backing up or surfacing."}]};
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
    else if (!(a > 0)) r = { bad: true, wait: !(a < 0), error: 'Enter the application rate from your state or local code for your soil’s percolation result. We do not guess loading rates.', fields };
    else { const area = q / a; r = { ok: true, fields, headLabel: 'Preliminary absorption area', headValue: fmt(area) + ' ft²', headSub: 'About ' + fmt(area / w) + ' ft of ' + w + '-ft-wide trench, before any code adjustments.',
      tiles: [{ label: 'Trench length', value: fmt(area / w) + ' ft' }, { label: 'Loading rate used', value: a + ' gal/day/ft²' }],
      steps: ['Area = ' + q + ' gal/day ÷ ' + a + ' gal/day/ft² = ' + fmt(area) + ' ft²', 'Trench length = area ÷ width = ' + fmt(area / w) + ' ft'],
      notes: [{ tone: 'danger', title: 'Educational estimate only.', text: 'Local codes, site evaluation, setbacks and a licensed designer control the final drain field.' }] }; }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
