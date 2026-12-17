// @generated from source/canvas/tool-septic-size.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"beds": "3", "flow": "150", "days": "2", "mult": "1.0", "min": ""};
const META = {"h1": "Septic Tank Size Calculator", "lead": "A preliminary capacity estimate to help you understand quotes and code requirements — never a substitute for a permitted design.", "assume": "Design flow per bedroom (150 gal/day here) and detention time (2 days here) are placeholders: many state codes set their own values and minimum tank sizes. Enter your code’s numbers.", "limit": "Planning estimate only. Your local authority and a licensed designer decide the final size.", "method": ["Design flow = bedrooms × flow per bedroom", "Volume = design flow × detention days × multiplier", "Result = larger of the volume and the code minimum"], "sources": ["Your state onsite wastewater code", "US EPA Onsite Wastewater Treatment Systems Manual", "County health department", "Minnesota Rules 7080.1930 — Septic tank capacity", "Ohio State University Extension AEX-740 — Septic system care and maintenance (pumping frequency table)", "Ohio State University Extension — AEX-740 septic tank pumping"], "related": [{"label": "Drain field planning tool", "href": "tool-drain-field.dc.html"}, {"label": "Septic hub", "href": "hub-septic.dc.html"}], "next": [{"label": "Septic rules in your state", "href": "StatePage.dc.html"}, {"label": "Find a licensed septic designer", "href": "LocalLookup.dc.html"}], "diagram": {"title": "Conventional septic system cross-section", "src": "/_blob/f9f4edcdd006d1c69a8fd65f087b5fce", "alt": "Cross-section of a conventional septic system: house sewer, inlet baffle, scum, effluent and sludge layers, outlet baffle with effluent filter, risers, distribution box and drain-field trenches."}, "guide": [{"h": "How sizing works", "ps": ["Codes start from bedrooms because they predict how many people a home can hold. The calculator multiplies bedrooms by a flow per bedroom, then applies detention time and compares the result with the code minimum."], "items": []}, {"h": "Check with your health department", "ps": [], "items": ["Minimum tank sizes vary by state and county.", "Some areas require two-compartment tanks or effluent filters.", "Additions that add bedrooms can require a larger tank."]}, {"h": "One state’s table: Minnesota", "ps": ["Minnesota’s septic rule (7080.1930) sets minimum liquid capacities by bedrooms:"], "items": ["3 bedrooms or fewer: 1,000 gallons.", "4 or 5 bedrooms: 1,500 gallons.", "6 or 7 bedrooms: 2,000 gallons.", "8 or 9 bedrooms: 2,500 gallons; above nine, add 250 gallons per extra bedroom.", "A garbage disposal, or a pump sending sewage from the house to the tank, raises the minimum by at least 50%."]}, {"h": "Why the tank size also sets the pumping schedule", "ps": ["Ohio State University Extension publishes estimated pumping intervals by tank size and household. A 1,000-gallon tank serving two people may go about 5.9 years between pumpings, but the same tank serving six people about 1.5 years. Larger tanks stretch the interval — one more reason to size up when the code allows."], "items": []}, {"h": "Tank size and how often you pump", "ps": ["Ohio State University Extension (AEX-740) estimates that a 1,000-gallon tank needs pumping about every 5.9 years for 2 people, 2.6 years for 4 and 1.5 years for 6. A larger tank stretches the interval for the same household."], "items": []}, {"h": "Before you add a bedroom", "ps": [], "items": ["Ask the health department whether the addition triggers a tank or drain field review.", "Have the existing tank inspected and measured.", "Get the as-built drawing so the designer knows what is in the ground."]}], "faq": [{"q": "What size septic tank do I need for 3 bedrooms?", "a": "Many states set about 1,000 gallons as the minimum for three bedrooms, but your local code decides."}, {"q": "Does a garbage disposal change septic tank size?", "a": "Often. Minnesota, for example, requires at least 50% more capacity when a garbage disposal is installed."}, {"q": "Does a bigger septic tank mean less pumping?", "a": "Yes, for the same household. Ohio State’s table shows how tank size and people change the interval."}]};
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

    const fields = [F('beds', 'Bedrooms', ''), F('flow', 'Design flow per bedroom', 'gal/day', { help: 'Use your state code’s value.' }), F('days', 'Detention time', 'days'), F('mult', 'Code multiplier (e.g. garbage disposal)', '×'), F('min', 'Code minimum tank size (if known)', 'gal')];
    const b = n('beds'), f = n('flow'), d = n('days'), m = n('mult'), mn = isFinite(n('min')) ? n('min') : 0;
    if (!(b >= 1 && f > 0 && d > 0 && m >= 1)) r = { bad: true, error: 'Enter bedrooms (1+), a design flow, a detention time and a multiplier of at least 1.', fields };
    else {
      const flow = b * f, vol = Math.max(flow * d * m, mn), sizes = [750, 1000, 1250, 1500, 2000, 2500, 3000];
      const pick = sizes.find(z => z >= vol) || 'over 3,000';
      r = { ok: true, fields, headLabel: 'Preliminary tank capacity', headValue: fmt(vol) + ' gal', headSub: 'Next common tank size: ' + fmt(pick) + ' gal. Confirm with your local health department or licensed designer.',
        tiles: [{ label: 'Design flow', value: fmt(flow) + ' gal/day' }, { label: 'Detention time', value: d + ' days' }, { label: 'Code minimum entered', value: mn ? fmt(mn) + ' gal' : 'not entered' }],
        steps: ['Design flow = ' + b + ' bedrooms × ' + f + ' gal/day = ' + fmt(flow), 'Volume = design flow × ' + d + ' days × ' + m + ' = ' + fmt(flow * d * m) + ' gal', 'Result = larger of volume and code minimum'],
        notes: [{ tone: 'danger', title: 'Not a permit-ready design.', text: 'Tank size, compartments and drain field are set by state and local code and a site evaluation.' }] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
