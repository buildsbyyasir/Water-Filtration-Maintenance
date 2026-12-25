// @generated from source/canvas/TplTopic.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  renderVals() {
    const src = this.props.page || { h1: 'Template preview', lead: 'Pages pass their content into this template.', blocks: [{ t: 'h2', text: 'Section heading' }, { t: 'p', text: 'Body text goes here.' }], sources: ['Source name'], tools: [], guides: [], faq: [] };
    const chipStyle = { urgent: ['#FEF2F2','#991B1B'], advisory: ['#FFFBEB','#92400E'], info: ['#EEF2F6','#334155'], ok: ['#ECFDF5','#065F46'] };
    const tone = { info: ['#F0F9FF','#BAE6FD','#0C4A6E'], warn: ['#FFFBEB','#FDE68A','#78350F'], danger: ['#FEF2F2','#FECACA','#7F1D1D'], ok: ['#ECFDF5','#A7F3D0','#065F46'] };
    const who = { 'Homeowner': ['#ECFDF5','#065F46'], 'Manual-guided': ['#FFFBEB','#92400E'], 'Licensed pro': ['#FEF2F2','#991B1B'] };
    const toc = [];
    let n = 0;
    // Key points: the direct answer is marked, and one important figure per paragraph is set in color.
    const UNIT = '(?:mg/L|µg/L|ppm|ppb|ppt|NTU|gpg|grains per gallon|psi|gpm|gallons?(?: per (?:minute|day|hour|person))?|GPD|°F|percent|feet|ft|inch(?:es)?|minutes?|hours?|days?|weeks?|months?|years?|microns?|pCi/L|pounds?|lb|amps?|volts?|watts?)';
    const NUM = new RegExp('(?:(?:about|at least|under|over|above|below|every|up to|within|less than|more than) )?\\$?[<>≤≥~]?(?:(?:\\d+[ -])?\\d+/\\d+|\\d{1,3}(?:,\\d{3})+|\\d+)(?:\\.\\d+)?(?:(?:\\s?[–-]\\s?|\\s(?:to|and|or)\\s)\\$?(?:(?:\\d+[ -])?\\d+/\\d+|\\d{1,3}(?:,\\d{3})+|\\d+)(?:\\.\\d+)?)?(?:\\s?%(?![\\w])|[\\s-]' + UNIT + '(?![\\w/]))');
    const MONEY = /\$(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:\s?(?:–|-|to)\s?\$?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)?/;
    const cut = (t, i, len, cls) => [{ t: t.slice(0, i), plain: true }, { t: t.slice(i, i + len), key: true, cls }, { t: t.slice(i + len), plain: true }].filter(x => x.t);
    const plain = t => [{ t, plain: true }];
    let used = 0;
    const figure = t => {
      if (typeof t === 'string' && t.includes('⟦')) return t.split(/[⟦⟧]/).map((v, i) => i % 2 ? { t: v, key: true, cls: 'wf-key' } : { t: v, plain: true }).filter(x => x.t);
      if (typeof t !== 'string' || used >= 12) return plain(t);
      const m = NUM.exec(t) || MONEY.exec(t);
      if (!m) return plain(t);
      used++;
      return cut(t, m.index, m[0].length, 'wf-num');
    };
    const firstPoint = t => {
      if (!t) return [];
      const re = /[.!?](?=\s+[A-Z0-9“"])/g;
      let m, end = 0;
      while ((m = re.exec(t))) { if (m.index >= 45 && !/(?:\b(?:U\.S|e\.g|i\.e|vs|No|St|Dr|Inc|approx|A\. O|A)|\b[A-Z])$/.test(t.slice(0, m.index))) { end = m.index + 1; break; } }
      if (!end) end = t.length;
      if (end > 190) { const c = [...t.slice(0, 172).matchAll(/(?:[;:,](?=\s)|\s[—–](?=\s))/g)].map(x => x.index).filter(i => i >= 70).pop(); if (c) end = c; }
      return cut(t, 0, end, 'wf-key');
    };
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
    const rawBlocks = (src.blocks || []).map(b => {
      if (b.t === 'photo') { const m = /\/images\/states\/(state-[a-z-]+)\.svg/.exec(b.text || ''); return m ? { t: 'diagram', src: '/images/states/' + m[1] + '.svg', alt: 'Map: location of ' + src.h1.split(/[:—–]/)[0].replace(/ (Water|Well|Septic|Private).*$/, '').trim() + ' in the United States', caption: 'Location map with state boundaries from US Census public-domain data.' } : b; }
      return b;
    });
    if (!rawBlocks.some(b => b.t === 'image' || b.t === 'diagram')) {
      const hay = ((src.h1 || '') + ' ' + (src.lead || '')).toLowerCase();
      const hit = FIG.find(r => r[0].test(hay));
      const fig = hit[1] === 'd' ? { t: 'diagram', src: '/diagrams/' + hit[2] + '.svg', alt: hit[3], caption: hit[3] + '.' } : { t: 'image', src: '/images/' + hit[2] + '.webp', alt: hit[3], caption: hit[3] + '.', w: 1536, h: 864 };
      const h2s = rawBlocks.map((b, i) => b.t === 'h2' ? i : -1).filter(i => i >= 0);
      rawBlocks.splice(h2s.length > 1 ? h2s[1] : (h2s.length ? h2s[0] : 0), 0, fig);
    }
    const blocks = rawBlocks.map(b => {
      const o = { isH2: b.t === 'h2', isP: b.t === 'p', isUl: b.t === 'ul', isOl: b.t === 'ol', isCards: b.t === 'cards', isTable: b.t === 'table', isDiy: b.t === 'diy', isCallout: b.t === 'callout', isDiagram: b.t === 'diagram', isPhoto: b.t === 'photo', isCta: b.t === 'cta', isForm: b.t === 'form', isImage: b.t === 'image' };
      if (o.isForm) return Object.assign(o, { title: b.title, note: b.note || '', submit: b.submit || 'Send', fields: b.fields.map((f, i) => ({ id: 'f' + i, label: f.label + (f.required ? ' *' : ''), name: f.name, isText: f.type === 'text' || f.type === 'email', isArea: f.type === 'textarea', isSelect: f.type === 'select', type: f.type, options: (f.options || []).map(v => ({ v })), required: !!f.required, hint: f.hint || '' })) });
      if (o.isH2) { const id = 's' + (++n); toc.push({ id, text: b.text }); return Object.assign(o, { id, text: b.text }); }
      if (o.isTable) return Object.assign(o, { head: b.head, rows: b.rows.map(r => ({ cells: r.map((v, i) => ({ v, w: i === 0 ? 600 : 400, f: (typeof v === 'string' && /^[<>≤≥~]?[\d.,]+(\s|$)/.test(v)) ? "'JetBrains Mono', monospace" : 'inherit' })) })) });
      if (o.isP) return Object.assign(o, b, { parts: figure(b.text) });
      if (o.isUl || o.isOl) { let k = 0; return Object.assign(o, b, { items: (b.items || []).map(t => { if (k >= 2) return { parts: plain(t) }; const parts = figure(t); if (parts.length > 1 || parts[0].key) k++; return { parts }; }) }); }
      if (o.isDiy) return Object.assign(o, { rows: b.rows.map(([task, w, why]) => ({ task, who: w, why, bg: (who[w] || who['Manual-guided'])[0], fg: (who[w] || who['Manual-guided'])[1] })) });
      if (o.isCallout) { const t = tone[b.tone] || tone.info; return Object.assign(o, { title: b.title || '', text: b.text, bg: t[0], border: t[1], fg: t[2] }); }
      if (o.isCta) return Object.assign(o, { title: b.title, text: b.text, links: b.links.map((l, i) => ({ label: l.label, href: l.href, cls: i === 0 ? 'wf-btn' : 'wf-btn wf-btn-o' })) });
      if (o.isDiagram) o.minW = /^\/images\/states\//.test(b.src || '') ? '0' : '640px';  // the whole country fits on a phone
      return Object.assign(o, b);
    });
    const faq = src.faq || [];
    if (faq.length) toc.push({ id: 'faq', text: 'Questions homeowners ask' });
    toc.push({ id: 'sources', text: 'Sources & methodology' });
    const chips = (src.chips || [['info', 'Guide']]).map(([k, text]) => ({ text, bg: (chipStyle[k] || chipStyle.info)[0], fg: (chipStyle[k] || chipStyle.info)[1] }));
    return { p: {
      h1: src.h1, lead: src.lead, chips, answerParts: firstPoint(src.answer || ''), hasAnswer: !!src.answer,
      hasEmergency: !!src.emergency, em: src.emergency || { steps: [], doNot: '' },
      blocks, toc, faq, hasFaq: faq.length > 0, sources: src.sources || [],
      tools: src.tools || [], guides: src.guides || [],
      proTitle: src.proTitle || 'Find a qualified local professional', proCta: src.proCta || 'Get local service quotes', proHref: /^contact/i.test(src.proCta || '') ? 'trust-contact.dc.html' : /certified lab/i.test(src.proCta || '') ? 'wq-find-lab.dc.html' : 'LocalLookup.dc.html' + (/septic/i.test(src.proTitle || '') ? '?need=septic' : /well|pump/i.test(src.proTitle || '') ? '?need=well' : /treatment|installer/i.test(src.proTitle || '') ? '?need=treatment' : '')
    } };
  }
}

export default Component;
