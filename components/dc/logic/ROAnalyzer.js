// @generated from source/canvas/ROAnalyzer.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { feed: '280', prod: '14', pv: '16', cv: '48', use: '3', spec: '96' }; }
  renderVals() {
    const s = this.state;
    const on = {}; ['feed','prod','pv','cv','use','spec'].forEach(k => on[k] = (e) => this.setState({ [k]: e.target.value }));
    const f = parseFloat(s.feed), p = parseFloat(s.prod), pv = parseFloat(s.pv), cv = parseFloat(s.cv), use = parseFloat(s.use), spec = parseFloat(s.spec);
    let msg = '';
    if (!(f > 0)) msg = 'Feed TDS must be greater than 0.';
    else if (!(spec >= 0 && spec <= 100) && s.spec !== '') msg = 'Rated rejection is a percentage, from 0 to 100.';
    else if (!(p >= 0)) msg = 'Enter the product water TDS.';
    else if (p >= f) msg = 'Product TDS is equal to or higher than feed TDS — re-check readings, meter calibration and which tap you sampled.';
    else if (!(pv > 0 && cv >= 0)) msg = 'Enter the product and drain volumes collected over the same time.';
    const r = { ok: !msg, bad: !!msg, msg };
    if (!msg) {
      const rej = (f - p) / f * 100, rec = pv / (pv + cv);
      const target = spec > 0 ? spec : 90;
      const low = rej < target;
      Object.assign(r, { rej: rej.toFixed(1), rec: (rec * 100).toFixed(0) + '%', ratio: (cv / pv).toFixed(1) + ' : 1', waste: use > 0 ? (use * cv / pv).toFixed(1) : '—',
        cBg: low ? '#FFFBEB' : '#ECFDF5', cBorder: low ? '#FDE68A' : '#A7F3D0', cFg: low ? '#92400E' : '#065F46',
        cTitle: low ? (spec > 0 ? 'Below the rated rejection.' : 'Below the 90% preliminary review threshold.') : (spec > 0 ? 'At or above the rated rejection.' : 'Above the 90% preliminary review threshold.'),
        cBody: low ? 'This is a prompt to review, not a diagnosis of membrane failure. Re-test after flushing, check feed pressure and pre-filters, and compare with the manual before replacing the membrane.' : 'Keep logging readings — a gradual decline over time is more informative than a single test.' });
    }
    return { s, on, r, noSubmit: (e) => e.preventDefault() };
  }
}

export default Component;
