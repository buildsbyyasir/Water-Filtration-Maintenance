// @generated from source/canvas/tool-peak-flow.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"sh": "2", "shf": "2.0", "bf": "1", "bff": "1.5", "kf": "1", "kff": "1.8", "to": "1", "tof": "3.0", "wm": "1", "wmf": "3.0", "dw": "0", "dwf": "1.5", "ho": "0", "hof": "5.0"};
const META = {"h1": "Peak Flow Rate & Pipe Sizing Calculator", "lead": "Estimate the most water your home uses at one moment — the number that decides whether a filter, softener or UV system will cause a pressure drop.", "assume": "Flow per fixture is editable. Defaults: shower 2.0 gpm, bathroom faucet 1.5 gpm, kitchen faucet 1.8 gpm, toilet refill 3.0 gpm, washer 3.0 gpm, dishwasher 1.5 gpm, hose 5.0 gpm — typical starting values, not code values.", "limit": "Preliminary estimate for equipment selection. It is not plumbing-code pipe sizing (which uses fixture units and local code) and not a hydraulic design.", "method": ["You choose which fixtures could realistically run together", "Peak GPM = sum of their flow rates", "Pipe velocity uses V = 0.4085 Q ÷ d², with typical copper inside diameters"], "sources": ["Your adopted plumbing code — water distribution sizing", "Equipment manufacturer service-flow ratings", "The Driller — Booster systems for low-yield wells", "US DOE — Faucet and showerhead standards", "Pentair WellMate — In-line pressure tank data sheet"], "related": [{"label": "Pressure & head loss calculator", "href": "tool-head-loss.dc.html"}, {"label": "Whole-house filter buying guide", "href": "BuyingGuide.dc.html"}], "next": [{"label": "Compare equipment that meets this flow", "href": "hub-products.dc.html"}, {"label": "Check pressure loss", "href": "tool-head-loss.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["If a shower (2.5 gpm), kitchen faucet (1.5 gpm) and washing machine (3 gpm) can run together, peak flow = 2.5 + 1.5 + 3 = 7 gpm. Use the flow ratings on your own fixtures."], "items": []}, {"h": "Where peak flow is used", "ps": [], "items": ["Sizing whole-house filters, softeners and UV units.", "Choosing pipe size.", "Checking whether a well pump can keep up."]}, {"h": "A rule of thumb from the trade", "ps": ["The Driller describes a common rule for single-family homes: system capacity in gpm about equal to the number of fixtures served. Use it as a cross-check against your fixture-by-fixture total."], "items": []}, {"h": "Rated flows to enter", "ps": [], "items": ["Showerhead: up to 2.5 gpm (2.0 gpm WaterSense).", "Kitchen faucet: up to 2.2 gpm.", "Bathroom faucet: up to 2.2 gpm (1.5 gpm WaterSense).", "Washer and outdoor taps: check the appliance manual or measure with a bucket."]}, {"h": "Matching the pump and tank", "ps": ["Pentair’s WellMate sheet sizes a pressure tank from pump flow: pump gpm × minimum run time ÷ drawdown multiplier. Our arithmetic: at 10 gpm and a one-minute run, you need about 10 gallons of drawdown."], "items": []}, {"h": "Matching a filter", "ps": [], "items": ["Check the rated service flow on the filter’s data sheet.", "Pick a unit rated at or above your peak flow.", "An undersized filter shows up as a pressure drop when two showers run."]}], "faq": [{"q": "Should I add every fixture in the house?", "a": "No — only the ones that realistically run at the same time."}, {"q": "What is a normal peak flow for a house?", "a": "It depends on fixtures that run together; one trade rule sets it near one gpm per fixture."}, {"q": "Why does peak flow matter for a water filter?", "a": "A filter rated below your peak flow will cut pressure when several fixtures run."}]};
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

    const pairs = [['sh','shf','Showers'],['bf','bff','Bathroom faucets'],['kf','kff','Kitchen faucets'],['to','tof','Toilets refilling'],['wm','wmf','Washing machine'],['dw','dwf','Dishwasher'],['ho','hof','Outdoor hose']];
    const fields = [];
    pairs.forEach(([a, b, l]) => { fields.push(F(a, l + ' running at once', '')); fields.push(F(b, 'Flow each', 'gpm')); });
    if (pairs.some(([a, b]) => !(n(a) >= 0 && n(b) >= 0))) r = { bad: true, error: 'Counts and flow rates must be 0 or more.', fields };
    else {
      const q = pairs.reduce((t, [a, b]) => t + n(a) * n(b), 0);
      const v = (d) => 0.4085 * q / (d * d);
      const notes = [];
      if (v(0.785) > 8) notes.push({ tone: 'warn', title: 'High velocity in 3/4-inch pipe.', text: 'Velocities above about 5–8 ft/s are commonly cited as a cause of noise and erosion; a larger main or lower simultaneous demand may be needed.' });
      r = { ok: true, fields, headLabel: 'Estimated peak demand', headValue: fmt(q, 1) + ' GPM', headSub: 'Choose whole-house equipment with a rated service flow of at least this figure.',
        tiles: [{ label: 'Velocity, 3/4" copper (ID 0.785")', value: fmt(v(0.785), 1) + ' ft/s' }, { label: 'Velocity, 1" copper (ID 1.025")', value: fmt(v(1.025), 1) + ' ft/s' }, { label: 'Fixtures counted', value: fmt(pairs.reduce((t, [a]) => t + n(a), 0)) }],
        steps: ['Peak GPM = Σ (fixtures running at once × flow each) = ' + fmt(q, 1), 'Velocity (ft/s) = 0.4085 × GPM ÷ ID² (inches)'], notes };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
