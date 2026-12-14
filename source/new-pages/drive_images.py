# Images from the site owner's Google Drive folder, placed on the pages they explain.
# gen_pages.py inserts each one once, before the page's second section heading.

D = lambda name, alt: {"t": "image", "src": f"/images/{name}.webp", "alt": alt, "caption": alt + ".", "w": 1536, "h": 864}

IMAGES = {
    'prob-cloudy-water.dc.html': D('cloudy-water-glass-test', 'Glass test for cloudy water: air bubbles clear from the bottom up, sediment settles to the bottom'),
    'prob-water-filter-leak.dc.html': D('filter-housing-o-ring', 'Filter housing O-ring seated in its groove before the sump is tightened'),
    'tr-sediment-filtration.dc.html': D('spin-down-sediment-filter', 'Spin-down sediment filter collecting sand ahead of the cartridge filters'),
    'prob-water-filter-clogging.dc.html': D('clean-vs-fouled-sediment-cartridge', 'New sediment cartridge beside a fouled one from well water'),
    'prob-pressure-tank-problems.dc.html': D('waterlogged-pressure-tank-cutaway', 'Cutaway of a waterlogged well pressure tank with a failed bladder'),
    'well-precharge.dc.html': D('pressure-tank-gauge-switch', 'Well pressure tank with tank tee, pressure gauge and pressure switch'),
    'sep-drain-field-failure.dc.html': D('drain-field-failure-cutaway', 'Cutaway of a failing drain field: saturated soil and effluent surfacing over the trenches'),
    'sep-drain-field-anatomy.dc.html': D('house-septic-drain-field-diagram', 'House sewer, septic tank and drain field laid out in order of flow'),
    'sep-risers-lids.dc.html': D('septic-riser-installation', 'Septic tank riser and secured lid brought up to grade'),
    'well-cap-wellhead.dc.html': D('wellhead-pitless-adapter-cutaway', 'Wellhead cutaway: sanitary cap, casing and pitless adapter below the frost line'),
    'home-wh-maintenance.dc.html': D('water-heater-flushing', 'Flushing sediment from a tank water heater through the drain valve'),
    'tool-anode-rod.dc.html': D('water-heater-anode-rod', 'Replacing the anode rod at the top of a tank water heater'),
    'wq-test-kits-vs-labs.dc.html': D('water-testing-workbench', 'Water test kits, sample bottles and meters laid out on a workbench'),
    'prob-rotten-egg-odor.dc.html': D('sulfur-removal-system', 'Whole-house sulfur removal system in a utility room'),
    'tr-iron-sulfur-removal.dc.html': D('iron-staining-and-iron-filter', 'Iron staining in a fixture next to a whole-house iron filter'),
    'sep-pumping.dc.html': D('septic-tank-pumping-cutaway', 'Septic tank pumping cutaway showing scum, liquid and sludge layers'),
    'sep-emergency-pumping.dc.html': D('septic-pump-chamber-cutaway', 'Septic pump chamber with effluent pump, floats and alarm'),
    'sep-distribution-box.dc.html': D('septic-distribution-box', 'Level concrete distribution box feeding equal flow to the drain field lines'),
    'home-sewer-cleaning.dc.html': D('sewer-cleanout-auger', 'Drain auger fed through an outdoor cleanout to clear a main sewer line blockage'),
    'filt-rainwater.dc.html': D('rainwater-harvesting-system', 'Rainwater harvesting: roof, gutter, downspout and storage tank feeding a garden hose'),
    'filt-shower-filters.dc.html': D('shower-filter-cutaway', 'Shower filter cutaway: KDF media, carbon layer and flow restrictor'),
    'soft-regeneration.dc.html': D('softener-regeneration-cycle', 'Ion-exchange softener regeneration cycle: backwash, brine draw, slow rinse, fast rinse and brine refill'),
    'tr-activated-carbon.dc.html': D('whole-house-carbon-filter', 'Whole-house carbon filter tank treating city water before the taps'),
    'prob-slow-ro-output.dc.html': D('ro-tank-pressure-check', 'Checking an RO storage tank’s air pressure at the Schrader valve with the tank empty'),
    'prob-well-pump-problems.dc.html': D('well-pump-control-box', 'Well pump control box, pressure switch, gauge and disconnect beside the pressure tank'),
}

# Custom data infographics (scripts/content-build/infographics.py) for the contaminant library.
_INFO = {
    'wq-trihalomethanes': 'trihalomethanes', 'wq-uranium': 'uranium', 'wq-radium': 'radium', 'wq-copper': 'copper',
    'wq-legionella': 'legionella', 'wq-chromium': 'chromium', 'wq-heavy-metals': 'heavy-metals', 'wq-pesticides': 'pesticides',
    'wq-fuel-solvents': 'fuel-solvents', 'wq-cryptosporidium': 'cryptosporidium', 'wq-pfas-limits': 'pfas', 'wq-sodium': 'sodium',
    'wq-sulfate': 'sulfate', 'wq-asbestos': 'asbestos',
}
for _f, _k in _INFO.items():
    IMAGES[_f + '.dc.html'] = {"t": "diagram", "src": f"/diagrams/info-{_k}.svg",
                               "alt": "Infographic: where it comes from, the federal limit and the treatment that reduces it",
                               "caption": "At a glance: source, EPA limit and treatment options, from the sources listed on this page."}
