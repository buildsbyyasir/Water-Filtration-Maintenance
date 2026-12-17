// @generated from source/canvas/tool-lifecycle.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"buy": "", "inst": "", "cart": "", "per": "2", "maint": "", "gpd": "3", "war": "1"};
const META = {"h1": "Filter & System Lifecycle Cost Calculator", "lead": "See the real cost of a filter or treatment system over 1, 5 and 10 years — the cheapest purchase is not always the cheapest to own.", "assume": "No prices are pre-filled; use current prices with their date. Electricity, salt and wastewater can be added as yearly maintenance.", "limit": "Estimate excludes inflation, repairs and price changes.", "method": ["Upfront = purchase + installation", "Yearly = cartridge set × changes per year + other maintenance", "TCO = upfront + yearly × years; cost per gallon = TCO ÷ gallons treated"], "sources": ["Manufacturer replacement schedules", "Dated retailer price checks"], "related": [{"label": "TCO comparison tool", "href": "tool-tco.dc.html"}, {"label": "Side-by-side comparison", "href": "tool-compare.dc.html"}], "next": [{"label": "Compare products", "href": "tool-compare.dc.html"}, {"label": "Check current prices", "href": "hub-products.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["A $200 system with $50 installation and two $60 cartridge sets a year costs 250 + (120 × 5) = $850 over five years. Divide by the gallons you treat to get cost per gallon."], "items": []}, {"h": "Costs people forget", "ps": [], "items": ["Membranes, UV lamps and specialty media.", "Water and salt used by softeners and RO.", "Electricity for UV or tankless RO.", "Professional service visits."]}, {"h": "Per-gallon cost (our arithmetic)", "ps": ["Divide total ownership cost by gallons treated. $850 over five years for a drinking-water filter making 2 gallons a day: 2 × 365 × 5 = 3,650 gallons, so $850 ÷ 3,650 ≈ $0.23 per gallon. A whole-house system treating far more water usually has a much lower per-gallon cost."], "items": []}, {"h": "Use real replacement prices", "ps": [], "items": ["Look up the current cartridge price from the maker or a retailer, and note the date.", "Use the rated capacity in gallons, not just the months on the box.", "If you have heavy sediment or iron, expect shorter life than rated."]}], "faq": [{"q": "Why look at lifecycle cost instead of price?", "a": "Cheap systems with expensive cartridges can cost more over time."}, {"q": "How do I compare filters with different cartridge lives?", "a": "Convert everything to cost per year or per gallon over the same number of years."}]};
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

    const fields = [F('buy', 'Purchase price', '$'), F('inst', 'Installation', '$'), F('cart', 'Replacement cartridge set', '$'), F('per', 'Cartridge changes per year', ''), F('maint', 'Other yearly maintenance', '$'), F('gpd', 'Gallons treated per day', 'gal'), F('war', 'Warranty', 'years')];
    const v = (k) => (isFinite(n(k)) ? n(k) : 0);
    const up = v('buy') + v('inst'), yr = v('cart') * v('per') + v('maint'), g = v('gpd');
    if (!(up + yr > 0 && g > 0)) r = { bad: true, error: 'Enter at least a purchase price or yearly cost, and gallons treated per day.', fields };
    else { const t = (y) => up + yr * y; r = { ok: true, fields, headLabel: '10-year total cost of ownership', headValue: money(t(10)), headSub: fmt(t(10) / (g * 3650) * 100, 2) + '¢ per gallon over 10 years (' + fmt(g * 3650) + ' gal)',
      tiles: [{ label: '1-year TCO', value: money(t(1)) }, { label: '5-year TCO', value: money(t(5)) }, { label: '10-year TCO', value: money(t(10)) }, { label: 'Yearly running cost', value: money(yr) }],
      steps: ['Upfront = purchase + installation = ' + money(up), 'Yearly = cartridges × changes + maintenance = ' + money(yr), 'TCO(n) = upfront + yearly × n', 'Cost per gallon = TCO ÷ (gal/day × 365 × years)'],
      chart: { kind: 'stacked', title: '10-year cumulative cost: upfront vs running costs', unit: '$', labels: [0,1,2,3,4,5,6,7,8,9,10].map(y => 'Year ' + y), series: [{ name: 'Upfront (purchase + install)', values: [0,1,2,3,4,5,6,7,8,9,10].map(() => up), color: '#1F4E5F' }, { name: 'Cartridges', values: [0,1,2,3,4,5,6,7,8,9,10].map(y => v('cart') * v('per') * y), color: '#4A8A9E' }, { name: 'Other maintenance', values: [0,1,2,3,4,5,6,7,8,9,10].map(y => v('maint') * y), color: '#2E9E6A' }] },
      notes: v('war') < 10 ? [{ tone: 'info', title: 'Beyond warranty:', text: 'repairs after year ' + v('war') + ' are not modeled. Energy, salt and water costs can be added as yearly maintenance.' }] : [] }; }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
