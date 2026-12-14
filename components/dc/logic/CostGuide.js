// @generated from source/canvas/CostGuide.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { eq: '0', labor: '0', plumb: '0', permit: '0', test: '0', other: '0' }; }
  renderVals() {
    const L = [['eq','Equipment (softener + valve)'],['labor','Installation labor'],['plumb','Plumbing / bypass / drain'],['permit','Permit &amp; inspection'],['test','Water testing'],['other','Removal &amp; disposal / other']];
    const s = this.state;
    const lines = L.map(([k,label]) => ({ label: label.replace('&amp;','&'), v: s[k], set: (e) => this.setState({ [k]: e.target.value }) }));
    const tot = L.reduce((a, [k]) => a + (parseFloat(s[k]) || 0), 0);
    return { lines, total: '$' + Math.round(tot).toLocaleString('en-US'), warn: tot > 0 && !(parseFloat(s.test) > 0) };
  }
}

export default Component;
