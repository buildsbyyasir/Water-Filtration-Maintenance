// @generated from source/canvas/SystemBuilder.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { step: 1, src: 'well', tested: '', c: { hard: false, iron: false, sulfur: false, bact: false, sed: false, chlor: false, ars: false, lead: false }, people: '4', baths: '2', maint: 'normal', space: 'room' }; }
  renderVals() {
    const s = this.state;
    const sel = (on) => ({ border: on ? '#1F4E5F' : '#E2E8F0', bg: on ? '#F0F9FF' : '#FFFFFF', pressed: on ? 'true' : 'false' });
    const names = ['Source','Testing','Problems','Household','Result'];
    const steps = names.map((label, i) => { const n = i + 1, cur = n === s.step, done = n < s.step; return { n, label, current: cur ? 'step' : 'false', border: cur ? '#1F4E5F' : '#E2E8F0', bg: cur ? '#1F4E5F' : done ? '#F0F9FF' : '#FFFFFF', fg: cur ? '#FFFFFF' : '#1E293B', go: () => this.setState({ step: n }) }; });
    const sources = [['well','Private well','You are responsible for testing and treatment.'],['city','Public / city water','Your utility treats and tests; check its Consumer Confidence Report.']].map(([k,label,sub]) => Object.assign({ label, sub, pick: () => this.setState({ src: k }) }, sel(s.src === k)));
    const tested = [['yes','Yes — certified lab results within the last year'],['no','No, or only a home test strip']].map(([k,label]) => Object.assign({ label, pick: () => this.setState({ tested: k }) }, sel(s.tested === k)));
    const C = [['hard','Hardness / scale'],['iron','Iron or manganese staining'],['sulfur','Rotten-egg (sulfur) odor'],['bact','Coliform bacteria detected'],['sed','Sediment / sand'],['chlor','Chlorine taste or odor'],['ars','Arsenic or nitrate above reference'],['lead','Lead detected at the tap']];
    const concerns = C.map(([k,label]) => { const on = !!s.c[k]; return { label, on, border: on ? '#1F4E5F' : '#E2E8F0', bg: on ? '#F0F9FF' : '#FFFFFF', toggle: () => this.setState({ c: Object.assign({}, this.state.c, { [k]: !on }) }) }; });
    const c = s.c, well = s.src === 'well';
    const T = [];
    const add = (name, why, treats, not, maint, cert) => T.push({ i: T.length + 1, name, why, treats, not, maint, cert });
    if (c.sed || well) add('Sediment pre-filter', well ? 'Protects downstream equipment from sand and grit common in well water.' : 'You reported sediment.', 'Sand, silt, scale particles', 'Dissolved minerals, bacteria, chemicals', 'Rinse spin-down screen or replace cartridge as pressure drop rises', 'Check micron rating and housing pressure rating');
    if (c.iron || c.sulfur) add('Iron / sulfur oxidation filter', 'Removes dissolved iron, manganese or hydrogen sulfide before they foul a softener or UV lamp.', 'Iron, manganese, hydrogen sulfide (within rated limits)', 'Bacteria, hardness, nitrate, arsenic', 'Backwash cycle; media replacement on the maker’s schedule', 'Manufacturer performance data for your iron/H₂S levels');
    if (c.hard) add('Ion-exchange softener', 'You ticked hardness or scale.', 'Calcium and magnesium hardness', 'Bacteria, most chemicals; adds sodium', 'Salt top-ups; brine-tank cleaning; resin life varies', 'NSF/ANSI 44 for softeners');
    if (c.chlor && !well) add('Whole-house carbon filter', 'Reduces chlorine taste and odor from utility disinfection.', 'Chlorine taste and odor', 'Hardness, nitrate, most dissolved minerals', 'Media or cartridge replacement by gallons treated', 'NSF/ANSI 42 for chlorine, taste and odor');
    if (c.bact) add('UV disinfection', 'Bacteria were detected. Find and fix the source with your health department first; UV is a barrier, not a fix for a damaged well.', 'Bacteria, viruses, protozoa (with clear pre-treated water)', 'Chemicals, iron, hardness; needs low turbidity', 'Annual lamp replacement; sleeve cleaning; power required', 'NSF/ANSI 55 Class A for disinfection claims');
    if (c.ars || c.lead) add('Point-of-use reverse osmosis', 'Your health-based results need a drinking-water barrier at the kitchen tap.', 'Many dissolved contaminants incl. arsenic (form-dependent), nitrate, lead — as certified', 'Whole-house water; bacteria unless certified', 'Pre/post filters 6–12 months; membrane per manual', 'NSF/ANSI 58, with the specific contaminant listed');
    const needTest = s.tested !== 'yes';
    const baths = Math.max(1, Math.min(8, parseInt(s.baths) || 1)), people = Math.max(1, Math.min(20, parseInt(s.people) || 1));
    const gpm = (baths * 2.5 + 2.2).toFixed(1);
    const tips = ['Daily use to plan for: about ' + (people * 82).toLocaleString('en-US') + ' gallons (' + people + ' × 82 gallons, the EPA WaterSense average per person).'];
    if (s.space === 'tight') tips.push('Tight space: measure the floor area, the height and the nearest drain first. Softeners and backwashing filters need all three; cartridge housings need clearance below to change the filter.');
    if (s.maint === 'low' && T.length > 1) tips.push('Fewer chores: every stage below adds its own upkeep, so ask whether your test results really call for all ' + T.length + '.');
    const next = () => this.setState({ step: Math.min(5, s.step + 1) }), back = () => this.setState({ step: Math.max(1, s.step - 1) });
    return { steps, sources, tested, concerns, s, train: T, hasTrain: !needTest && T.length > 0, noTrain: !needTest && T.length === 0, needTest, tips, hasTips: tips.length > 0,
      gpmNote: '(our arithmetic: ' + baths + (baths === 1 ? ' shower' : ' showers') + ' at the 2.5 GPM federal maximum plus one kitchen faucet at 2.2 GPM).',
      testAdvice: well ? 'For a private well, CDC recommends testing at least every year for total coliform bacteria, nitrates, total dissolved solids and pH, plus local risks such as arsenic. Use a state-certified laboratory.' : 'Read your utility’s Consumer Confidence Report first. For lead, test at your own tap — it usually comes from household plumbing.',
      gpm, is1: s.step === 1, is2: s.step === 2, is3: s.step === 3, is4: s.step === 4, is5: s.step === 5,
      atStart: s.step === 1, atEnd: s.step === 5, nextLabel: s.step === 4 ? 'See my result' : 'Continue', next, back,
      setPeople: (e) => this.setState({ people: e.target.value }), setBaths: (e) => this.setState({ baths: e.target.value }), setMaint: (e) => this.setState({ maint: e.target.value }), setSpace: (e) => this.setState({ space: e.target.value }) };
  }
}

export default Component;
