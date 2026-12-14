// @generated from source/canvas/TankDrawdown.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { vol: '44', cin: '40', cout: '60', pre: '38', gpm: '10' }; }
  renderVals() {
    const s = this.state;
    const on = {}; ['vol','cin','cout','pre','gpm'].forEach(k => on[k] = (e) => this.setState({ [k]: e.target.value }));
    const presets = [[30,50],[40,60],[50,70]].map(([a,b]) => { const sel = String(a) === s.cin && String(b) === s.cout; return { label: a + '/' + b, pressed: sel ? 'true' : 'false', border: sel ? '#1F4E5F' : '#E2E8F0', bg: sel ? '#F0F9FF' : '#FFFFFF', pick: () => this.setState({ cin: String(a), cout: String(b), pre: String(a - 2) }) }; });
    const custom = !presets.some(p => p.pressed === 'true');
    presets.push({ label: 'Custom', pressed: custom ? 'true' : 'false', border: custom ? '#1F4E5F' : '#E2E8F0', bg: custom ? '#F0F9FF' : '#FFFFFF', pick: () => this.setState({ cin: '35', cout: '55', pre: '33' }) });
    const V = parseFloat(s.vol), a = parseFloat(s.cin), b = parseFloat(s.cout), p = parseFloat(s.pre), g = parseFloat(s.gpm);
    let msg = '';
    if (!(V > 0 && V <= 500)) msg = 'Enter the tank’s total volume in gallons.';
    else if (!(a > 0 && b > a)) msg = 'Cut-out pressure must be higher than cut-in pressure.';
    else if (!(p > 0 && p < a)) msg = 'Pre-charge must be greater than 0 and below cut-in pressure.';
    else if (b > 100) msg = 'Settings above 100 psi are outside this tool’s range.';
    const r = { ok: !msg, bad: !!msg, msg };
    if (!msg) {
      const A = 14.7, pa = p + A, ia = a + A, oa = b + A;
      const dd = V * pa * (1 / ia - 1 / oa);
      const run = g > 0 ? dd / g : null;
      Object.assign(r, { dd: dd.toFixed(1), pct: Math.round(dd / V * 100) + '%', band: a + '–' + b + ' psi',
        run: run ? (run >= 1 ? run.toFixed(1) + ' min' : Math.round(run * 60) + ' sec') : 'enter GPM', shortRun: run !== null && run < 1,
        f1: 'Drawdown = V × (Pp+14.7) × [1/(Pin+14.7) − 1/(Pout+14.7)]',
        f2: '= ' + V + ' × ' + pa.toFixed(1) + ' × (1/' + ia.toFixed(1) + ' − 1/' + oa.toFixed(1) + ') = ' + dd.toFixed(1) + ' gal' });
    }
    return { s, on, presets, r, noSubmit: (e) => e.preventDefault() };
  }
}

export default Component;
