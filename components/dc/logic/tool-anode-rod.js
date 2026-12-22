// @generated from source/canvas/tool-anode-rod.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"age": "6", "smell": true, "soft": true, "last": "never", "war": "6"};
const META = {"h1": "Water Heater Anode Rod Advisor", "lead": "A quick guide to when the anode rod matters — sulfur odor, softened water and tank life.", "assume": "Inspection intervals and approved anode types come from your water heater manual.", "limit": "Advice only; gas and electrical work must follow the manufacturer and local code.", "method": ["Answers map to inspection and replacement guidance", "Warranty compared with age for the cost decision"], "sources": ["Water heater manufacturer manuals", "State extension guidance on hydrogen sulfide in hot water"], "related": [{"label": "Rotten egg smell", "href": "prob-rotten-egg-odor.dc.html"}, {"label": "Water odor", "href": "prob-water-odor.dc.html"}], "next": [{"label": "Find a licensed plumber", "href": "LocalLookup.dc.html"}, {"label": "Diagnose the smell", "href": "prob-rotten-egg-odor.dc.html"}], "inTitle": "1. Your water heater", "outTitle": "2. What to do", "guide": [{"h": "What the anode rod does", "ps": ["A storage water heater has a sacrificial anode — usually magnesium or aluminum — that corrodes so the steel tank does not. When the anode is mostly gone, the tank starts to corrode from the inside."], "items": []}, {"h": "Signs it is time to check", "ps": [], "items": ["Rotten-egg smell from hot water only.", "Rusty or discolored hot water.", "The heater is past its warranty period and has never had the anode checked.", "Hard or softened water — both can change how fast anodes wear."]}, {"h": "Safety first", "ps": ["Checking an anode means turning off power or gas, closing the cold supply, relieving pressure and loosening a tight hex plug. If you are not comfortable with that, a plumber can inspect it during a flush."], "items": []}, {"h": "Anode types compared", "ps": [], "items": ["Magnesium: protects the tank most actively but wears fastest; HomeServe and Thumbtack describe it as the better fit for soft water.", "Aluminum: lasts longer and suits hard water, per HomeServe and Angi; Bob Vila notes magnesium corrodes much faster in very soft or low-pH water.", "Aluminum/zinc: HomeServe says these are mostly aluminum with a little zinc; Family Handyman recommends them for smelly hot water.", "Powered (titanium): a non-sacrificial anode that uses a small electric current and does not wear away, per HomeServe."]}, {"h": "How often to check", "ps": [], "items": ["Family Handyman says replacing the anode before it fails, about every five years, can double a water heater’s life.", "Angi says magnesium anodes in hard water may need checking as often as every few years.", "Softened water can wear anodes faster; Hunker notes it can also feed the rotten-egg odor with a magnesium anode.", "Family Handyman notes a few newer plastic-lined tanks have no anode to replace — check your manual."]}, {"h": "Where to find it", "ps": ["The anode usually sits under a hex plug on top of the heater, sometimes under the sheet-metal top or built into the hot-water outlet nipple, per Family Handyman. Your manual shows the location and which replacement types the maker approves."], "items": []}], "faq": [{"q": "How often should I check a water heater anode rod?", "a": "Many manufacturers suggest every few years; check your manual and inspect sooner with softened water."}, {"q": "Can I remove the anode to stop the smell?", "a": "No — that can void the warranty and shorten tank life. Ask about an aluminum/zinc or powered anode instead."}, {"q": "Magnesium or aluminum anode rod — which is better?", "a": "Magnesium protects more actively and suits soft water; aluminum lasts longer and suits hard water. Follow your heater maker’s approved types."}, {"q": "What is a powered anode rod?", "a": "A titanium anode that uses a small electric current instead of corroding, so it does not wear away."}]};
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

    const fields = [F('age', 'Water heater age', 'years'), F('war', 'Tank warranty', 'years'), Sel('last', 'Anode last inspected', [['never', 'Never / not sure'], ['recent', 'Within the manual’s interval'], ['old', 'Longer ago than the manual suggests']]), C('smell', 'Rotten-egg smell in hot water only'), C('soft', 'Water is softened')];
    const age = n('age');
    if (!(age >= 0)) r = { bad: true, error: 'Enter the water heater’s age.', fields };
    else {
      const notes = [];
      if (s.smell) notes.push({ tone: 'warn', title: 'Hot-only sulfur odor:', text: 'often a reaction between a magnesium anode and sulfate. Manufacturers may approve an aluminum/zinc or powered anode — check before changing, as it can affect the warranty.' });
      if (s.soft) notes.push({ tone: 'info', title: 'Softened water:', text: 'can consume anodes faster. Follow the manufacturer’s inspection interval for softened water if one is given.' });
      if (s.last !== 'recent') notes.push({ tone: 'warn', title: 'Inspection due:', text: 'a depleted anode leaves the steel tank unprotected.' });
      notes.push({ tone: 'info', title: 'Safety:', text: 'turn off power or gas and cold supply, relieve pressure and let water cool before any anode work; anodes are often seized — a plumber may be best.' });
      r = { ok: true, fields, headLabel: 'Recommendation', headValue: s.smell ? 'Inspect anode — odor fix possible' : (s.last !== 'recent' ? 'Inspect the anode' : 'Keep to the manual’s schedule'), headSub: !isFinite(n('war')) ? 'Add the warranty length from your manual to compare it with the heater’s age.' : age > n('war') ? 'Beyond warranty: weigh anode replacement against the heater’s remaining life.' : 'Within warranty: confirm any anode change is permitted.',
        tiles: [{ label: 'Heater age', value: age + ' yrs' }, { label: 'Warranty', value: isFinite(n('war')) ? n('war') + ' yrs' : 'not entered' }], notes };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
