// @generated from source/canvas/tool-compare.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"need": "8", "n1": "Product A", "p1": "", "y1": "", "g1": "", "n2": "Product B", "p2": "", "y2": "", "g2": "", "n3": "Product C", "p3": "", "y3": "", "g3": "", "n4": "", "p4": "", "y4": "", "g4": ""};
const META = {"h1": "Side-by-Side Product Comparison Tool", "lead": "Compare up to four products on the numbers that matter over time — not just the sticker price.", "assume": "Nothing is pre-filled with product data. Enter specs from manufacturer documentation and certifier listings.", "limit": "Comparison of the values you enter. Certifications, micron ratings and warranty terms should be compared in the buying guide table.", "method": ["5-year TCO = price + yearly consumables × 5", "Flow compared with your peak demand"], "sources": ["Manufacturer performance data sheets", "NSF/ANSI certification listings", "NSF International — Drinking water treatment unit standards"], "related": [{"label": "Whole-house filter buying guide", "href": "BuyingGuide.dc.html"}, {"label": "Lifecycle cost calculator", "href": "tool-lifecycle.dc.html"}], "next": [{"label": "Read the buying guides", "href": "hub-products.dc.html"}, {"label": "Get installation quotes", "href": "LocalLookup.dc.html"}], "guide": [{"h": "How to compare fairly", "ps": [], "items": ["Compare certified claims for the exact model, not the brand.", "Use the same years of ownership for every option.", "Price a full year of cartridges or media, not just the first one.", "Check that rated flow meets your peak flow."]}, {"h": "What the tool does not judge", "ps": ["It does not test or rank products. It adds up the numbers you enter so you can see total cost and flow side by side."], "items": []}, {"h": "Certifications worth checking", "ps": ["Look up the exact model on the certifier’s listing. The common NSF/ANSI standards are:"], "items": ["42: taste, odor, chlorine and particulates.", "53: health-related contaminants such as lead and some VOCs.", "58: reverse osmosis systems.", "401: listed emerging contaminants.", "55: UV disinfection (Class A for microbially unsafe water)."]}, {"h": "Worked example (our arithmetic)", "ps": ["System A costs $300 with $80 a year in cartridges: 300 + 80 × 5 = $700 over five years. System B costs $150 with $150 a year: 150 + 150 × 5 = $900. The cheaper unit up front costs $200 more over five years."], "items": []}, {"h": "Questions to ask before buying", "ps": [], "items": ["Which contaminants is this exact model certified to reduce, and to what standard?", "What is the rated capacity in gallons and the service flow in gpm?", "What does a replacement cartridge cost today?", "Are cartridges still sold for older models?"]}, {"h": "Flow rate for whole-house units", "ps": ["A whole-house filter must pass your peak flow. Use our peak flow calculator, then compare it with each unit’s rated service flow; a unit rated too low will drop pressure when several fixtures run."], "items": []}, {"h": "Keep your own comparison sheet", "ps": ["Write each model, its certified contaminants, rated capacity, service flow and today’s cartridge price in one row. Comparing rows side by side shows trade-offs the box front does not."], "items": []}], "faq": [{"q": "What is a 5-year total cost of ownership?", "a": "Purchase price plus five years of cartridges and other recurring costs."}, {"q": "Why does flow rate matter?", "a": "A unit rated below your peak flow can drop pressure when several fixtures run at once."}, {"q": "Is a certified filter the same as a tested filter?", "a": "No. “Tested to” a standard is a claim; “certified to” means the certifier lists that exact model for those contaminants."}, {"q": "Why compare service flow?", "a": "An undersized whole-house filter cuts pressure at peak use."}]};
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

    const fields = [F('need', 'Your peak flow requirement', 'GPM', { wide: true, help: 'From the peak flow calculator.' })];
    [1, 2, 3, 4].forEach(i => { fields.push({ type: 'text', label: 'Product ' + i + ' name', value: s['n' + i], onChange: (e) => this.setState({ ['n' + i]: e.target.value }) }); fields.push(F('p' + i, 'Price', '$')); fields.push(F('y' + i, 'Yearly consumables', '$')); fields.push(F('g' + i, 'Rated flow', 'GPM')); });
    const prods = [1, 2, 3, 4].filter(i => (s['n' + i] || '').trim() && isFinite(n('p' + i))).map(i => ({ name: s['n' + i], tco: n('p' + i) + (isFinite(n('y' + i)) ? n('y' + i) : 0) * 5, gpm: n('g' + i) }));
    if (prods.length < 2) r = { bad: true, wait: true, error: 'Enter a name and price for at least two products, from manufacturer specifications.', fields };
    else {
      const best = prods.reduce((a, b) => (b.tco < a.tco ? b : a)); const need = n('need');
      r = { ok: true, fields, headLabel: 'Lowest 5-year cost of ownership', headValue: best.name + ' · ' + money(best.tco), headSub: 'Cost is one factor. Check certification scope for your contaminants and that flow meets demand.',
        tiles: prods.map(p => ({ label: p.name + (isFinite(p.gpm) && isFinite(need) && p.gpm < need ? ' — below your GPM' : ''), value: money(p.tco) + (isFinite(p.gpm) ? ' · ' + p.gpm + ' GPM' : '') })),
        steps: ['5-year TCO = price + yearly consumables × 5'],
        notes: [{ tone: 'info', title: 'Enter verified data:', text: 'use the manufacturer’s performance data sheet and the certifier’s listing for each product, and note the date.' }] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
