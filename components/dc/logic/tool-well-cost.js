// @generated from source/canvas/tool-well-cost.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"depth": "200", "drill": "", "casft": "60", "cas": "", "pump": "", "tank": "", "trft": "100", "tr": "", "permit": "", "test": ""};
const META = {"h1": "Well Drilling & Installation Cost Estimator", "lead": "Turn written quotes into an itemized total so you can compare contractors line by line.", "assume": "No prices are pre-filled. Drilling and casing rates, geology and permit fees vary widely by region and date; your quotes are the data.", "limit": "Planning tool only. Actual cost depends on depth reached, geology, yield, local rules and site access.", "method": ["Each per-foot item = quantity × your rate", "Fixed items as entered", "Total = sum of items"], "sources": ["Your written contractor quotes", "State well construction and permit programs", "Angi — How much does well drilling cost", "HomeGuide — Well drilling cost", "HomeAdvisor — Cost to drill a well (casing)"], "related": [{"label": "Well pump sizing", "href": "tool-well-pump.dc.html"}, {"label": "Private well hub", "href": "HubWell.dc.html"}], "next": [{"label": "Get local well drilling quotes", "href": "LocalLookup.dc.html"}, {"label": "Well rules in your state", "href": "StatePage.dc.html"}], "guide": [{"h": "How to use the estimate", "ps": [], "items": ["Get per-foot rates and fixed prices from written quotes.", "Enter the depth range the driller expects.", "Add pump, tank, permit and water test lines.", "Compare quotes on the same items."]}, {"h": "Why totals vary", "ps": ["Depth, geology, casing length and pump size drive most of the cost. A dry or low-yield hole can change the plan, so ask each driller how they handle it."], "items": []}, {"h": "Published per-foot figures to sanity-check quotes (checked Dec 17, 2026)", "ps": [], "items": ["Angi: residential wells about $25 – $65 per foot; average total about $5,500, ranging from about $1,800 to $24,500.", "HomeGuide: $15 – $25 per foot for drilling alone, $25 – $61 per foot for a complete installation; average total $3,750 – $15,300.", "HomeAdvisor: casing alone for a 100-ft well about $3,550 with 4-inch PVC or $6,120 with 6-inch steel."]}, {"h": "Questions to ask every driller", "ps": [], "items": ["Is the per-foot price for drilling only, or does it include casing, grout and the well cap?", "What do you charge if you hit rock, and at what depth do you expect it?", "What happens and what do I pay if the hole is dry or low-yield?", "Who pulls the permit and files the well log with the state?", "Is a water test included at the end?"]}], "faq": [{"q": "Does this calculator know well prices in my area?", "a": "No — it adds up the rates you enter. Use local written quotes or our sourced well drilling cost guide."}, {"q": "How much does it cost per foot to drill a well?", "a": "Angi lists about $25 to $65 per foot for residential wells (checked Dec 17, 2026); HomeGuide lists $15 to $25 per foot for drilling alone."}]};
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

    const fields = [F('depth', 'Estimated well depth', 'ft'), F('drill', 'Drilling rate', '$/ft'), F('casft', 'Casing length', 'ft'), F('cas', 'Casing rate', '$/ft'), F('pump', 'Pump, wire & installation', '$'), F('tank', 'Pressure tank & fittings', '$'), F('trft', 'Trench length to house', 'ft'), F('tr', 'Trenching & line rate', '$/ft'), F('permit', 'Permits & inspection', '$'), F('test', 'Water testing', '$')];
    const v = (k) => (isFinite(n(k)) ? n(k) : 0);
    const items = [['Drilling', v('depth') * v('drill')], ['Casing', v('casft') * v('cas')], ['Pump & install', v('pump')], ['Pressure tank', v('tank')], ['Trenching', v('trft') * v('tr')], ['Permits', v('permit')], ['Testing', v('test')]];
    const tot = items.reduce((t, [, x]) => t + x, 0);
    if (!(tot > 0)) r = { bad: true, error: 'Enter prices from your written quotes or local contractors. We do not insert generic national prices.', fields };
    else r = { ok: true, fields, headLabel: 'Itemized estimate', headValue: money(tot), headSub: 'Based only on the rates you entered. Ask each contractor what is excluded.',
      tiles: items.map(([l, x]) => ({ label: l, value: money(x) })), steps: ['Drilling = depth × $/ft; casing = casing ft × $/ft; trenching = ft × $/ft', 'Total = sum of all line items'],
      notes: items.some(([, x]) => x === 0) ? [{ tone: 'info', title: 'Some lines are $0.', text: 'Check whether those items are included elsewhere in the quote or excluded.' }] : [] };
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
