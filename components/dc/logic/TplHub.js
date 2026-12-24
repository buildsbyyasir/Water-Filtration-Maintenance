// @generated from source/canvas/TplHub.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const STATES = ['Alabama','Alaska','Arizona','Arkansas','California','Colorado','Connecticut','Delaware','District of Columbia','Florida','Georgia','Hawaii','Idaho','Illinois','Indiana','Iowa','Kansas','Kentucky','Louisiana','Maine','Maryland','Massachusetts','Michigan','Minnesota','Mississippi','Missouri','Montana','Nebraska','Nevada','New Hampshire','New Jersey','New Mexico','New York','North Carolina','North Dakota','Ohio','Oklahoma','Oregon','Pennsylvania','Rhode Island','South Carolina','South Dakota','Tennessee','Texas','Utah','Vermont','Virginia','Washington','West Virginia','Wisconsin','Wyoming'];
function icon(t) {
  const s = ((t.title || '') + ' ' + (t.unit || '')).toLowerCase();
  const k = /septic|drain field/.test(s) ? 'septic' : /pressure|tank|drawdown|storage|cistern/.test(s) ? 'tank' : /cost|price|tco|\$|budget|bottled/.test(s) ? 'dollar'
    : /test|lab|report|analy|risk/.test(s) ? 'flask' : /\.ics|planner|schedule|reminder|interval/.test(s) ? 'calendar' : /pump|flow|gpm|booster|yield/.test(s) ? 'pump'
    : /hard|salt|softener|grain/.test(s) ? 'drop' : /size|sizing|ft²|area/.test(s) ? 'ruler' : /filter|ro |uv|iron/.test(s) ? 'filter' : /head|psi|gauge/.test(s) ? 'gauge' : 'calculator';
  return '/icons/' + k + '.svg';
}
class Component extends DCLogic {
  renderVals() {
    const FIG = [
      [/shower/, 'i', 'shower-filter', 'Inline shower filter installed between the shower arm and the showerhead'],
      [/refrigerator|fridge/, 'i', 'refrigerator-filter-change', 'Replacing the water filter cartridge inside a refrigerator'],
      [/countertop/, 'i', 'countertop-water-filter', 'Countertop water filter beside a kitchen sink, connected to the faucet'],
      [/faucet/, 'i', 'faucet-mount-filter', 'Faucet-mounted water filter on a kitchen tap'],
      [/gravity|backcountry|camping/, 'i', 'gravity-water-filter', 'Stainless steel gravity water filter on a kitchen counter'],
      [/deioniz/, 'd', 'deionization-two-bed', 'Two-bed deionization: cation resin, then anion resin'],
      [/reverse osmosis|\bro\b|membrane/, 'i', 'under-sink-ro-system', 'Under-sink reverse osmosis system with filters, membrane, storage tank and faucet'],
      [/\buv\b|ultraviolet/, 'i', 'uv-system', 'Point-of-entry UV disinfection system on a home water line'],
      [/tankless/, 'i', 'tankless-water-heater', 'Wall-mounted tankless water heater with service valves'],
      [/water heater|expansion tank|anode/, 'i', 'water-heater-expansion-tank', 'Tank water heater with a thermal expansion tank on the cold supply'],
      [/softener|soft water|softening|brine|regenerat|salt/, 'i', 'water-softener-and-brine-tank', 'Whole-house water softener resin tank and brine tank'],
      [/\btds\b|dissolved solids|conductiv/, 'i', 'tds-meter', 'Handheld TDS meter reading a glass of tap water'],
      [/hard water|hardness|limescale|scale|calcium/, 'i', 'scale-on-faucet', 'Hard-water scale built up on a chrome faucet'],
      [/iron|rust|manganese|yellow water|brown water|stain|tannin/, 'i', 'rust-stained-sink', 'Orange-brown iron staining in a sink basin'],
      [/sump/, 'i', 'sump-pump-pit', 'Sump pump in a basement pit with check valve and discharge line'],
      [/pressure tank|pressure switch|drawdown|pre-charge|precharge/, 'i', 'well-pressure-tank-switch', 'Well pressure tank with tank tee, pressure switch and gauge'],
      [/well pump|submersible|jet pump|pump replacement/, 'i', 'submersible-well-pump', 'Stainless steel submersible well pump and motor'],
      [/low water pressure|pressure/, 'i', 'well-pressure-gauge', 'Water pressure gauge on a home supply line'],
      [/coliform|bacteria|e\. coli|shock chlor|wellhead|well cap|sanitary/, 'i', 'wellhead-sanitary-cap', 'Steel well casing with a bolted sanitary well cap'],
      [/aquifer|groundwater|watershed|surface water/, 'd', 'aquifer-types-cross-section', 'Cross-section of confined and unconfined aquifers'],
      [/\brain(?!age)|cistern|harvest/, 'i', 'rainwater-tank-first-flush', 'Rainwater tank with first-flush diverter'],
      [/\brv\b|camper|motorhome/, 'i', 'rv-hose-water-filter', 'Inline hose water filter connected to an RV inlet'],
      [/boil|advisory|emergency water|disaster/, 'i', 'boiling-water-pot', 'Pot of water at a rolling boil on a stove'],
      [/drain field|leach|absorption field|soil treatment/, 'i', 'drain-field-lawn', 'Septic drain field area in a residential lawn'],
      [/distribution box|d-box/, 'i', 'distribution-box', 'Concrete septic distribution box with outlet pipes'],
      [/riser|septic lid/, 'i', 'septic-risers-lids', 'Septic tank risers and lids at ground level'],
      [/sewer|cleanout|main line/, 'i', 'sewer-cleanout', 'Sewer cleanout pipe with a threaded cap outside a home'],
      [/french drain|yard drain|grading|downspout/, 'i', 'french-drain-trench', 'French drain trench with gravel and perforated pipe'],
      [/sink|p-trap|clog|toilet|drain/, 'i', 'sink-p-trap', 'Under-sink P-trap removed into a bucket for cleaning'],
      [/septic|cesspool|aerobic|effluent/, 'd', 'conventional-septic-system-cross-section', 'Conventional septic system: house sewer, septic tank and drain field'],
      [/sediment|cartridge|whole-house|whole house|housing|spin-down/, 'i', 'whole-house-filter-housings', 'Two 20-inch whole-house filter housings with bypass valves'],
      [/carbon|chlorine|chloramine|taste|odor|voc|pfas|trihalomethane|pesticide|solvent|benzene/, 'i', 'activated-carbon-media', 'Granular activated carbon filter media'],
      [/test|lab|sample|analy|report|arsenic|nitrate|lead|uranium|radon|radium|contaminant|fluoride|copper|chromium|mercury|selenium|barium|cadmium/, 'i', 'well-water-sample-bottle', 'Sterile sample bottle being filled at a cold-water tap for lab testing'],
      [/well/, 'd', 'private-well-anatomy', 'Private drilled well: casing, grout, screen, pump, pitless adapter and pressure tank'],
      [/filter|filtration|purif|pitcher|treatment/, 'd', 'point-of-use-filter-types', 'Point-of-use filter types: pitcher, faucet, countertop, under-sink and RO'],
      [/./, 'i', 'home-water-systems-hero', 'Home water systems: filtration, softening, well equipment and plumbing']
    ];
    const pickFig = (o, title) => { if (o.diagram) return o; const hay = ((o.h1 || '') + ' ' + (o.lead || '') + ' ' + (o.eyebrow || '')).toLowerCase(); const hit = FIG.find(r => r[0].test(hay)); return Object.assign({}, o, { diagram: { title, src: hit[1] === 'd' ? '/diagrams/' + hit[2] + '.svg' : '/images/' + hit[2] + '.webp', alt: hit[3], caption: hit[3] + '.' } }); };
    const s = pickFig(this.props.hub || { eyebrow: 'Category hub', h1: 'Hub title', lead: 'Hub introduction.', ctas: [], clusters: [], tools: [] }, 'At a glance');
    return { h: {
      eyebrow: s.eyebrow, h1: s.h1, lead: s.lead,
      hasCtas: (s.ctas || []).length > 0,
      ctas: (s.ctas || []).map((c, i) => ({ label: c.label, href: c.href, cls: i === 0 ? 'wf-btn' : 'wf-btn wf-btn-o' })),
      hasEmergency: !!s.emergency, emText: s.emergency ? s.emergency.text : '', emHref: s.emergency ? s.emergency.href : '#',
      hasTools: (s.tools || []).length > 0, toolsTitle: s.toolsTitle || 'Featured calculators & tools',
      tools: (s.tools || []).map(t => ({ title: t.title, body: t.body, href: t.href, icon: icon(t) })),
      hasImg: !!s.img, imgSrc: s.img ? s.img.src : '', imgAlt: s.img ? s.img.alt : '', imgCap: s.img ? s.img.caption || '' : '',
      hasDiagram: !!s.diagram, dgTitle: s.diagram ? s.diagram.title : '', dgSrc: s.diagram ? s.diagram.src : '', dgAlt: s.diagram ? s.diagram.alt : '', dgCaption: s.diagram ? s.diagram.caption : '',
      clusters: (s.clusters || []).map(c => ({ h: c.h, note: c.note || '', hasNote: !!c.note, links: c.links })),
      guide: (s.guide || []).map(g => {
        const nt = { ok: ['#F0FDF4', '#16A34A', '#14532D'], info: ['#F0F9FF', '#0EA5E9', '#0C4A6E'], warn: ['#FFFBEB', '#F59E0B', '#78350F'] }[g.note ? g.note.tone : 'info'] || ['#F0F9FF', '#0EA5E9', '#0C4A6E'];
        return { h: g.h, ps: (g.ps || []).map(t => ({ parts: String(t).split(/[⟦⟧]/).map((v, i) => ({ t: v, key: i % 2 === 1, plain: i % 2 === 0 })).filter(v => v.t) })), items: g.items || [], hasItems: (g.items || []).length > 0,
          hasNote: !!g.note, nTitle: g.note ? g.note.title : '', nText: g.note ? g.note.text : '', nBg: nt[0], nBorder: nt[1], nFg: nt[2],
          hasImg: !!g.img, imgSrc: g.img ? g.img.src : '', imgAlt: g.img ? g.img.alt : '', imgCap: g.img ? g.img.cap : '',
          hasTable: !!g.rows, head: g.head || [], rows: (g.rows || []).map(r => ({ cells: r })) };
      }),
      faq: s.faq || [], hasFaq: (s.faq || []).length > 0,
      states: STATES.map(n => ({ l: n, v: 'state-' + n.toLowerCase().replace(/ /g, '-') + '.dc.html' })),
      stateTitle: s.stateTitle || '50-State Rules & Resources Directory', stateText: s.stateText || 'Choose a state for its well, septic and drinking-water agencies, permit offices and certified-lab lists.',
      proTitle: s.proTitle || 'Find a qualified local professional', proText: s.proText || 'Look up licensed well, septic and water-treatment contractors and certified labs near your ZIP code.', sourcesLine: s.sourcesLine || ''
    } };
  }
}

export default Component;
