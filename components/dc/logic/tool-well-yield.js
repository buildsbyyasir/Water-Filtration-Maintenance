// @generated from source/canvas/tool-well-yield.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"swl": "40", "pwl": "95", "q": "6", "hrs": "2", "rec": "55", "mins": "60"};
const META = {"h1": "Well Water Yield & Drawdown Recovery Calculator", "lead": "Turn the numbers from a well pumping test into drawdown, specific capacity and recovery — and understand what they say about your well.", "assume": "Levels are depths below a fixed reference point (usually the top of casing). Use measurements from the same test.", "limit": "Educational calculation; it does not certify a well’s yield.", "method": ["Drawdown = pumping water level − static water level", "Specific capacity = pumping rate ÷ drawdown", "Recovery % = water level regained ÷ drawdown × 100"], "sources": ["National Ground Water Association — well yield testing", "State well construction and yield-test procedures", "New York State Department of Health — Individual water supply wells fact sheet #2: water storage", "National Ground Water Association — Annual well inspection recommendations"], "related": [{"label": "Well storage & cistern calculator", "href": "tool-storage.dc.html"}, {"label": "Well pump sizing", "href": "tool-well-pump.dc.html"}, {"label": "Low-yield well solutions", "href": "well-low-yield-cistern.dc.html"}], "next": [{"label": "Size storage for a low-yield well", "href": "tool-storage.dc.html"}, {"label": "Find a licensed well professional", "href": "LocalLookup.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["Static level 50 ft and pumping level 90 ft give 40 ft of drawdown. Pumping 8 gpm, specific capacity = 8 ÷ 40 = 0.2 gpm per foot. If the level recovers 30 ft in your test window, recovery = 30 ÷ 40 = 75%."], "items": []}, {"h": "Reading the result", "ps": [], "items": ["Low specific capacity or slow recovery suggests storage may help.", "Compare with your well log’s original yield test.", "A contractor’s yield test is the reliable measurement."]}, {"h": "What yield a household needs", "ps": ["New York State’s Department of Health fact sheet uses about 110 gallons per bedroom per day for a household with moderate use, and says a well that reliably yields 5 gpm should meet peak and daily needs for most homes. Lower-yield wells can still work with added storage."], "items": []}, {"h": "Water stored in the casing", "ps": ["The same fact sheet says a typical 6-inch well holds about 1.5 gallons per foot of casing. Our arithmetic: 60 ft of water above the pump × 1.5 = about 90 gallons on hand before the well itself must supply more."], "items": []}, {"h": "How yield is checked at a yearly service", "ps": ["NGWA’s annual inspection list starts with a flow test to find system output, with the water level checked before and during pumping. Ask your contractor for those numbers so you can compare them year to year."], "items": []}, {"h": "Signs yield may be dropping", "ps": [], "items": ["Pressure falls during long showers or irrigation.", "Air or sputtering at taps after heavy use.", "The pump runs longer to refill the tank.", "Cloudy or sandy water after long pumping."]}], "faq": [{"q": "What is a good well recovery rate?", "a": "It depends on your household demand; compare recovery with peak use or add storage."}, {"q": "Is a 2 gpm well enough for a house?", "a": "Over a day it supplies a lot (2 × 1,440 = 2,880 gallons by our arithmetic), but peak demand may need storage. New York’s guidance treats 5 gpm as enough for most homes without it."}, {"q": "Can well yield change over time?", "a": "Yes. Drought, nearby wells and screen clogging can change it; a yearly flow test shows the trend."}]};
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

    const fields = [F('swl', 'Static water level (before pumping)', 'ft'), F('pwl', 'Pumping water level (end of test)', 'ft'), F('q', 'Pumping rate during test', 'GPM'), F('hrs', 'Test length', 'hours'), F('rec', 'Water level after recovery period', 'ft'), F('mins', 'Recovery period', 'minutes')];
    const a = n('swl'), b = n('pwl'), q = n('q'), h = n('hrs'), c = n('rec'), m = n('mins');
    if (!(a >= 0 && b > a && q > 0 && h > 0)) r = { bad: true, error: 'Pumping level must be deeper than the static level, with a pumping rate and test length above 0.', fields };
    else {
      const dd = b - a, sc = q / dd, vol = q * 60 * h;
      const recOk = isFinite(c) && c >= a && c <= b && m > 0;
      const pct = recOk ? (b - c) / dd * 100 : null;
      r = { ok: true, fields, headLabel: 'Specific capacity', headValue: sc.toFixed(2) + ' GPM per ft of drawdown', headSub: 'Drawdown ' + fmt(dd) + ' ft after pumping ' + fmt(vol) + ' gal' + (recOk ? ' · ' + fmt(pct) + '% recovered in ' + m + ' min' : ''),
        tiles: [{ label: 'Drawdown', value: fmt(dd) + ' ft' }, { label: 'Water pumped', value: fmt(vol) + ' gal' }, { label: 'Recovery', value: recOk ? fmt(pct) + '%' : isFinite(c) ? 'check level' : 'enter level' }],
        steps: ['Drawdown = pumping level − static level = ' + fmt(dd) + ' ft', 'Specific capacity = ' + q + ' ÷ ' + fmt(dd) + ' = ' + sc.toFixed(2) + ' GPM/ft', 'Recovery % = (pumping level − level after recovery) ÷ drawdown'],
        notes: (isFinite(c) && !recOk ? [{ tone: 'warn', title: 'Check the recovery reading.', text: 'The level after recovery should sit between the static level (' + a + ' ft) and the pumping level (' + b + ' ft), with a recovery time above 0.' }] : []).concat([{ tone: 'warn', title: 'Not a certified yield test.', text: 'Sustainable yield needs a longer, properly measured pumping test by a licensed well professional, following your state’s procedure — often required for home sales or permits.' }]) };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
