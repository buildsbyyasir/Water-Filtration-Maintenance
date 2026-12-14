// @generated from source/canvas/StatePage.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { g: [true, true, false, true, true] }; }
  renderVals() {
    const L = ['At least 3 meaningful verified local data points','At least 1 genuinely state-specific fact','Official source link for every rule','Useful homeowner information beyond agency links','No name-swapped template paragraphs'];
    const g = this.state.g;
    const pass = g.every(Boolean);
    return {
      gate: L.map((label, i) => ({ label, on: g[i], toggle: () => { const n = this.state.g.slice(); n[i] = !n[i]; this.setState({ g: n }); } })),
      robots: pass ? 'index, follow' : 'noindex, follow', stBg: pass ? '#ECFDF5' : '#FFFBEB', stFg: pass ? '#065F46' : '#92400E'
    };
  }
}

export default Component;
