// @generated from source/canvas/LocalLookup.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { zip: '17101', phase: 'result', cat: 'lab', verifiedOnly: true }; }
  renderVals() {
    const s = this.state;
    const ok = /^\d{5}$/.test(s.zip);
    const msgs = { idle: ['Data is shown only where an official or verified source exists.', '#64748B'], invalid: ['Enter a 5-digit US ZIP code, for instance 17101.', '#B91C1C'], loading: ['Looking up…', '#64748B'], result: ['Showing verified sources only. Missing data is labeled, never estimated.', '#475569'] };
    const m = msgs[s.phase];
    return {
      zip: s.zip, msg: m[0], msgColor: m[1], zBorder: s.phase === 'invalid' ? '#B91C1C' : '#CBD5E1', invalidAttr: s.phase === 'invalid' ? 'true' : 'false',
      loading: s.phase === 'loading', result: s.phase === 'result', cat: s.cat, verifiedOnly: s.verifiedOnly,
      isLab: s.cat === 'lab', isEmpty: s.cat !== 'lab',
      setZip: (e) => this.setState({ zip: e.target.value.replace(/\D/g, '').slice(0, 5) }),
      submit: (e) => { e.preventDefault(); if (!ok) { this.setState({ phase: 'invalid' }); return; } this.setState({ phase: 'loading' }); setTimeout(() => this.setState({ phase: 'result' }), 900); },
      setCat: (e) => this.setState({ cat: e.target.value }), toggleVerified: () => this.setState({ verifiedOnly: !this.state.verifiedOnly })
    };
  }
}

export default Component;
