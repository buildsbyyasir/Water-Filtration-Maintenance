// @generated from source/canvas/SoftenerCalc.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(props) { super(props); this.state = { people: '4', gpd: '75', hard: '15', unit: 'gpg', fe: '0.5', mn: '0', fac: '4', days: '7', dose: '10' }; }
  renderVals() {
    const s = this.state;
    const set = (k) => (e) => this.setState({ [k]: e.target.value });
    const on = {}; ['people','gpd','hard','unit','fe','mn','fac','days','dose'].forEach(k => on[k] = set(k));
    const num = (x) => { const n = parseFloat(x); return isFinite(n) ? n : NaN; };
    const people = num(s.people), gpd = num(s.gpd), fe = num(s.fe) || 0, mn = num(s.mn) || 0, fac = num(s.fac) || 0, days = num(s.days), dose = num(s.dose);
    let hard = num(s.hard); if (s.unit !== 'gpg') hard = hard / 17.1;
    const err = { peopleMsg: 'Whole number, 1–20.', peopleColor: '#64748B', peopleBorder: '#CBD5E1', hardMsg: '1 gpg = 17.1 mg/L (ppm) as CaCO₃. Use a lab or reliable test-kit result.', hardColor: '#64748B', hardBorder: '#CBD5E1' };
    let bad = '';
    if (!(people >= 1 && people <= 20 && Number.isInteger(people))) { bad = 'Enter the number of people as a whole number from 1 to 20.'; err.peopleMsg = 'Enter a whole number from 1 to 20.'; err.peopleColor = '#B91C1C'; err.peopleBorder = '#B91C1C'; }
    if (!(hard > 0 && hard <= 120)) { bad = bad || 'Enter a measured hardness greater than 0 (up to 120 gpg).'; err.hardMsg = 'Enter a hardness value greater than 0.'; err.hardColor = '#B91C1C'; err.hardBorder = '#B91C1C'; }
    if (!(gpd >= 20 && gpd <= 200)) bad = bad || 'Gallons per person per day should be between 20 and 200.';
    if (fe < 0 || mn < 0 || fac < 0) bad = bad || 'Iron, manganese and the compensation factor cannot be below zero.';
    if (!(days >= 2 && days <= 14)) bad = bad || 'Days between regenerations should be between 2 and 14.';
    const perFt3 = dose === 6 ? 20000 : dose === 15 ? 30000 : 25000;
    const fmt = (n) => Math.round(n).toLocaleString('en-US');
    let r = { ok: !bad, bad: !!bad, badMsg: bad, nominal: 'suitable' };
    if (!bad) {
      const comp = hard + fac * (fe + mn);
      const gal = people * gpd;
      const daily = gal * comp;
      const cap = daily * days;
      const resinMin = cap / perFt3;
      const sizes = [0.75, 1, 1.5, 2, 2.5, 3, 4, 5];
      const pick = sizes.find(z => z >= resinMin) || null;
      r = Object.assign(r, {
        comp: comp.toFixed(1), gal: fmt(gal), daily: fmt(daily), cap: fmt(cap), resinMin: resinMin.toFixed(2),
        resinPick: pick ? String(pick) : '> 5', nominal: pick ? fmt(pick * 32000) + '-grain' : 'commercial-size', dose: String(dose),
        ironWarn: (fe + mn) > 1,
        s1: 'Hardness ' + hard.toFixed(1) + ' gpg + ' + fac + ' × (' + fe + ' + ' + mn + ') = ' + comp.toFixed(1) + ' gpg',
        s2: people + ' people × ' + gpd + ' gal = ' + fmt(gal) + ' gal/day',
        s3: fmt(gal) + ' gal × ' + comp.toFixed(1) + ' gpg = ' + fmt(daily) + ' grains/day',
        s4: fmt(daily) + ' × ' + days + ' days = ' + fmt(cap) + ' grains',
        s5: fmt(cap) + ' ÷ ' + fmt(perFt3) + ' gr/ft³ = ' + resinMin.toFixed(2) + ' ft³ → ' + (pick || '> 5') + ' ft³'
      });
    }
    return { v: s, on, err, r, noSubmit: (e) => e.preventDefault(), reset: () => this.setState({ people: '4', gpd: '75', hard: '15', unit: 'gpg', fe: '0.5', mn: '0', fac: '4', days: '7', dose: '10' }) };
  }
}

export default Component;
