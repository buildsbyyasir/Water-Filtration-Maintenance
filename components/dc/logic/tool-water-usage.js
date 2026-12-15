// @generated from source/canvas/tool-water-usage.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"ppl": "4", "sh": "1", "shmin": "8", "shgpm": "2.0", "fl": "5", "gpf": "1.6", "fmin": "5", "fgpm": "1.5", "ld": "6", "ldg": "20", "dw": "4", "dwg": "4", "irr": "0"};
const META = {"h1": "Household Water Usage Calculator", "lead": "Estimate how many gallons your household uses each day, month and year — useful for sizing softeners and filters, checking septic loading and planning well storage.", "assume": "Defaults are editable starting points: showerhead 2.0 gpm (federal maximum is 2.5 gpm; WaterSense-labeled models are 2.0 gpm or less), toilet 1.6 gal/flush (federal maximum; WaterSense 1.28 or less), faucet 1.5 gpm, washer 20 gal/load, dishwasher 4 gal/load.", "limit": "Actual use varies with fixtures, habits and leaks. A water meter reading gives the most accurate number.", "method": ["Each use = frequency × duration (or loads) × flow rate", "Weekly uses divided by 7 for a daily figure", "Monthly = daily × 30.4; annual = daily × 365"], "sources": ["US EPA WaterSense — fixture specifications", "US DOE — federal fixture flow standards"], "related": [{"label": "Septic pumping planner", "href": "tool-septic-pumping.dc.html"}, {"label": "Softener sizing calculator", "href": "SoftenerCalc.dc.html"}, {"label": "Well storage calculator", "href": "tool-storage.dc.html"}], "next": [{"label": "Size a softener with this usage", "href": "SoftenerCalc.dc.html"}, {"label": "Check well storage", "href": "tool-storage.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["Two 8-minute showers a day at 2.0 gpm use 2 × 8 × 2.0 = 32 gallons a day, or about 32 × 30.4 ≈ 973 gallons a month."], "items": []}, {"h": "Where the number is used", "ps": [], "items": ["Softener sizing and salt estimates.", "Septic pumping planning.", "Well and storage sizing.", "Spotting leaks when your bill jumps."]}], "faq": [{"q": "How much water does a household use per day?", "a": "It varies widely with people, fixtures and habits — enter your own uses for a realistic number."}]};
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

    const fields = [F('ppl', 'Occupants', ''), F('sh', 'Showers / person / day', ''), F('shmin', 'Shower length', 'min'), F('shgpm', 'Showerhead flow', 'gpm'), F('fl', 'Toilet flushes / person / day', ''), F('gpf', 'Toilet', 'gal/flush'), F('fmin', 'Faucet use / person / day', 'min'), F('fgpm', 'Faucet flow', 'gpm'), F('ld', 'Laundry loads / week', ''), F('ldg', 'Washer', 'gal/load'), F('dw', 'Dishwasher loads / week', ''), F('dwg', 'Dishwasher', 'gal/load'), F('irr', 'Outdoor irrigation', 'gal/week')];
    const keys = ['ppl','sh','shmin','shgpm','fl','gpf','fmin','fgpm','ld','ldg','dw','dwg','irr'];
    if (keys.some(k => !(n(k) >= 0)) || !(n('ppl') >= 1)) r = { bad: true, error: 'All values must be 0 or more, with at least one occupant.', fields };
    else {
      const p = n('ppl');
      const shower = p * n('sh') * n('shmin') * n('shgpm'), toilet = p * n('fl') * n('gpf'), faucet = p * n('fmin') * n('fgpm'), laundry = n('ld') * n('ldg') / 7, dish = n('dw') * n('dwg') / 7, irr = n('irr') / 7;
      const day = shower + toilet + faucet + laundry + dish + irr;
      r = { ok: true, fields, headLabel: 'Estimated household use', headValue: fmt(day) + ' gal / day', headSub: fmt(day * 30.4) + ' gal per month · ' + fmt(day * 365) + ' gal per year · ' + fmt(day / p) + ' gal per person per day',
        tiles: [{ label: 'Showers', value: fmt(shower) + ' gal' }, { label: 'Toilets', value: fmt(toilet) + ' gal' }, { label: 'Faucets', value: fmt(faucet) + ' gal' }, { label: 'Laundry', value: fmt(laundry) + ' gal' }, { label: 'Dishwasher', value: fmt(dish) + ' gal' }, { label: 'Irrigation', value: fmt(irr) + ' gal' }],
        steps: ['Showers = occupants × showers × minutes × gpm', 'Toilets = occupants × flushes × gal/flush', 'Laundry and dishwasher = loads/week × gal/load ÷ 7', 'Daily total = ' + fmt(day) + ' gal'] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
