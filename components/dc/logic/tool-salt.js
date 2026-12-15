// @generated from source/canvas/tool-salt.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"cap": "32000", "hard": "15", "people": "4", "gpd": "75", "dose": "10", "price": ""};
const META = {"h1": "Water Softener Salt Consumption Calculator", "lead": "Estimate how much salt your softener uses each month and year, how many 40-lb bags to buy, and what it costs.", "assume": "Nominal capacity ÷ 32,000 grains per ft³ gives resin volume (a common marketing convention). Resin capacity at 6/10/15 lb/ft³ is taken as about 20,000/25,000/30,000 grains per ft³ — typical published values that vary by resin.", "limit": "Estimate only. Demand-initiated valves, reserve settings and iron or manganese change real salt use. Compare with your valve’s settings.", "method": ["Resin ft³ = nominal capacity ÷ 32,000", "Capacity per regeneration = ft³ × capacity per ft³ at the chosen dose", "Days between regenerations = capacity ÷ (people × gal/day × hardness), limited to 1–14", "Salt per regeneration = ft³ × dose; monthly = salt per regeneration × 30.4 ÷ days"], "sources": ["Water Quality Association — softener technical resources", "Resin manufacturer capacity data sheets", "Softener valve manuals"], "related": [{"label": "Softener sizing calculator", "href": "SoftenerCalc.dc.html"}, {"label": "Water softener problems", "href": "prob-water-softener-problems.dc.html"}, {"label": "Hardness converter", "href": "tool-hardness-converter.dc.html"}], "next": [{"label": "Compare efficient softeners", "href": "hub-products.dc.html"}, {"label": "Add a salt reminder", "href": "Dashboard.dc.html"}], "diagram": {"title": "Where salt is used: the brine draw step", "src": "/_blob/5b0d75bada4664799919a23586db11ee", "alt": "Five-panel diagram of a water softener regeneration cycle: service, backwash, brine draw, rinse and brine refill."}, "guide": [{"h": "Worked example (our arithmetic)", "ps": ["A 32,000-grain softener holds about 32,000 ÷ 32,000 = 1 ft³ of resin. At a salt dose of 8 lb per ft³, each regeneration uses about 8 lb of salt. Lower doses save salt but give less capacity per regeneration."], "items": []}, {"h": "Cutting salt use", "ps": [], "items": ["Use a demand-initiated (metered) valve.", "Set hardness to a recent test, adding iron compensation only if your dealer recommends it.", "Fix leaks and running toilets.", "Bypass outdoor taps."]}], "faq": [{"q": "How much salt does a water softener use per month?", "a": "It depends on hardness, water use and the salt dose setting — this calculator estimates it from your numbers."}]};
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

    const per = { '6': 20000, '10': 25000, '15': 30000 }[s.dose];
    const cap = n('cap'), hard = n('hard'), ppl = n('people'), gpd = n('gpd'), price = n('price');
    const fields = [F('cap', 'Softener nominal capacity', 'grains', { help: 'As marketed, e.g. 32,000 or 48,000.' }), F('hard', 'Water hardness', 'gpg'), F('people', 'People in household', ''), F('gpd', 'Gallons / person / day', 'gal'),
      Sel('dose', 'Salt dose setting', [['6', '6 lb/ft³ (efficient)'], ['10', '10 lb/ft³'], ['15', '15 lb/ft³ (high)']]), F('price', 'Price per 40-lb bag (optional)', '$', { help: 'Enter your local price to see cost.' })];
    if (!(cap >= 8000 && hard > 0 && ppl >= 1 && gpd > 0)) { r = { bad: true, error: 'Enter a capacity of at least 8,000 grains, a hardness above 0 and at least one person.', fields }; }
    else {
      const ft3 = cap / 32000, capDose = ft3 * per, daily = ppl * gpd * hard;
      const days = Math.max(1, Math.min(14, Math.floor(capDose / daily)));
      const perRegen = ft3 * Number(s.dose), month = perRegen * 30.4 / days, year = month * 12, bags = Math.ceil(year / 40);
      const notes = [];
      if (capDose / daily > 14) notes.push({ tone: 'info', title: 'Note:', text: 'At this usage the resin could last more than two weeks; many valves regenerate at least every 7–14 days regardless. Check your valve settings.' });
      r = { ok: true, fields, headLabel: 'Estimated salt use', headValue: fmt(month, 0) + ' lb / month', headSub: fmt(year, 0) + ' lb per year · about ' + bags + ' × 40-lb bags',
        tiles: [{ label: 'Regenerates every', value: days + ' days' }, { label: 'Salt per regeneration', value: fmt(perRegen, 1) + ' lb' }, { label: 'Daily hardness load', value: fmt(daily) + ' gr' }, { label: 'Annual salt cost', value: price > 0 ? money(bags * price) : 'enter price' }],
        steps: ['Resin ≈ ' + fmt(cap) + ' ÷ 32,000 = ' + fmt(ft3, 2) + ' ft³', 'Capacity at ' + s.dose + ' lb/ft³ ≈ ' + fmt(capDose) + ' gr', 'Daily load = ' + ppl + ' × ' + gpd + ' × ' + hard + ' = ' + fmt(daily) + ' gr', 'Days between regenerations = ' + days, 'Salt / month = ' + fmt(perRegen, 1) + ' lb × 30.4 ÷ ' + days + ' = ' + fmt(month, 0) + ' lb'], notes };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
