// @generated from source/canvas/tool-tco.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"ppl": "4", "gpp": "0.5", "bot": "", "pit": "", "pf": "", "pg": "40", "ro": "", "roi": "", "roy": "", "wh": "", "whi": "", "why": ""};
const META = {"h1": "Total Cost of Ownership Comparison Tool", "lead": "Compare what drinking water really costs over five and ten years across four common options, using your own prices.", "assume": "No prices are pre-filled. Enter dated local prices; pitcher filter capacity comes from its label.", "limit": "Costs only. The options differ in what they remove — check certifications for your contaminants.", "method": ["Yearly drinking water = people × gallons per day × 365", "Each option: upfront + recurring × years", "Pitcher filters = ceiling(gallons ÷ gallons per filter)"], "sources": ["Your dated local prices", "Manufacturer filter capacity ratings", "NSF/ANSI certification listings", "US FDA — Bottled water everywhere", "NSF International — Drinking water treatment unit standards"], "related": [{"label": "Lifecycle cost calculator", "href": "tool-lifecycle.dc.html"}, {"label": "Product comparison", "href": "tool-compare.dc.html"}], "next": [{"label": "Compare systems", "href": "hub-products.dc.html"}, {"label": "Build a treatment plan", "href": "SystemBuilder.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["Two people drinking 1 gallon each per day use 2 × 1 × 365 = 730 gallons a year. A pitcher filter rated 40 gallons would need 730 ÷ 40 = 18.25, rounded up to 19 filters a year."], "items": []}, {"h": "What to include", "ps": [], "items": ["Bottled water price per gallon you actually pay.", "Filter or cartridge price and rated gallons.", "Any install cost for under-sink systems."]}, {"h": "Break-even (our arithmetic)", "ps": ["If bottled water costs $X per gallon and a filter costs $Y per gallon including cartridges, the filter saves (X − Y) per gallon. Divide the filter’s purchase price by that saving to get gallons to break even. Enter prices you actually pay — they vary widely by store and size."], "items": []}, {"h": "What each option is checked against", "ps": [], "items": ["Bottled water is regulated by the FDA as a food.", "Public tap water is regulated by EPA standards.", "A filter’s claims are only as good as its NSF/ANSI certification for the contaminants you care about."]}, {"h": "A household example (our arithmetic)", "ps": ["If a household drinks 1 gallon a day, that is 365 gallons a year. Multiply by what you actually pay per gallon of bottled water, then compare with the filter’s purchase price plus a year of cartridges."], "items": []}, {"h": "Costs that are easy to miss", "ps": [], "items": ["Trips to buy and return bottles.", "Storage space and plastic waste.", "Delivery fees and cooler rental.", "Cartridge changes skipped, which make a filter less effective."]}, {"h": "When bottled water still makes sense", "ps": [], "items": ["Short-term while a well is being treated or retested.", "After a boil-water notice or flood, until testing clears the supply.", "When a filter is not certified for the contaminant you are worried about."]}], "faq": [{"q": "Is a water filter cheaper than bottled water?", "a": "Usually over time, but enter your own prices — the tool shows the break-even."}, {"q": "Does bottled water have to meet the same standards as tap water?", "a": "It is regulated by FDA rather than EPA; check the brand’s quality report if you rely on it."}, {"q": "How do I find my break-even?", "a": "Divide the filter’s price by the saving per gallon, using prices you actually pay."}]};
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

    const fields = [F('ppl', 'People drinking', ''), F('gpp', 'Drinking water per person per day', 'gal'), F('bot', 'Bottled water cost', '$/gal'), F('pit', 'Pitcher price', '$'), F('pf', 'Pitcher filter price', '$'), F('pg', 'Gallons per pitcher filter', 'gal'), F('ro', 'Under-sink RO price', '$'), F('roi', 'RO installation', '$'), F('roy', 'RO yearly filters', '$'), F('wh', 'Whole-house system price', '$'), F('whi', 'Whole-house installation', '$'), F('why', 'Whole-house yearly upkeep', '$')];
    const v = (k) => (isFinite(n(k)) ? n(k) : 0);
    const gy = v('ppl') * v('gpp') * 365;
    if (!(gy > 0)) r = { bad: true, error: 'Enter how many people drink and how much per day.', fields };
    else {
      const o = [['Bottled delivery', (y) => v('bot') * gy * y, v('bot') > 0], ['Filter pitcher', (y) => v('pit') + (v('pg') > 0 ? Math.ceil(gy * y / v('pg')) * v('pf') : 0), v('pit') + v('pf') > 0], ['Under-sink RO', (y) => v('ro') + v('roi') + v('roy') * y, v('ro') > 0], ['Whole-house', (y) => v('wh') + v('whi') + v('why') * y, v('wh') > 0]].filter(x => x[2]);
      if (o.length < 2) r = { bad: true, wait: true, error: 'Enter prices for at least two options. Use your local, dated prices — we do not insert market prices.', fields };
      else { const even = (f) => { for (let m = 1; m <= 120; m++) if (f(m / 12) <= v('bot') * gy * m / 12) return m === 1 ? 'within 1 month' : 'after about ' + m + ' months'; return 'not within 10 years'; };
        const best = o.reduce((a, b) => (b[1](10) < a[1](10) ? b : a));
        r = { ok: true, fields, headLabel: 'Lowest 10-year cost for drinking water', headValue: best[0] + ' · ' + money(best[1](10)), headSub: fmt(gy) + ' gallons of drinking water per year',
          tiles: o.map(([l, f]) => ({ label: l + ' — 5 yr / 10 yr', value: money(f(5)) + ' / ' + money(f(10)) })).concat(v('bot') > 0 ? o.filter(x => x[0] !== 'Bottled delivery').map(([l, f]) => ({ label: l + ' — cheaper than bottled', value: even(f) })) : []),
          steps: ['Drinking water per year = people × gal/day × 365 = ' + fmt(gy), 'Bottled = $/gal × gallons × years', 'Pitcher = pitcher + filters needed × filter price', 'RO / whole-house = price + install + yearly × years', 'Break-even = first month the option’s running total is at or below bottled water'],
          chart: { kind: 'line', title: 'Cumulative cost over 10 years', unit: '$', labels: [1,2,3,4,5,6,7,8,9,10].map(y => 'Year ' + y), series: o.map(([l, f], i) => ({ name: l, values: [1,2,3,4,5,6,7,8,9,10].map(y => f(y)), color: ['#DC2626', '#E8A33D', '#1F4E5F', '#2E9E6A'][['Bottled delivery','Filter pitcher','Under-sink RO','Whole-house'].indexOf(l)] })), note: 'Each line is your own prices × years. Hover a point for its value.' },
          notes: [{ tone: 'info', title: 'Not like-for-like:', text: 'whole-house systems treat every tap, while the others cover drinking water only, and each removes different contaminants.' }] }; }
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
