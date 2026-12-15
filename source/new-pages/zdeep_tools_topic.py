# Tool pages built on TplTopic, Dec 15, 2026. Original content kept (ORIG) plus new sections.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, SLOT, Q, L, ORIG = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.SLOT, Z.Q, Z.L, Z.ORIG

REWRITE = {
 'FilterFinder.dc.html': dict(
  blocks=[ORIG(),
   H('Reading a housing or cartridge label'),
   TB(['Label item', 'What it tells you'], [['Model or part number', 'The exact replacement to look up in certification listings'], ['Length × diameter', 'Size class (slim, big)'], ['Micron rating', 'Smallest particle size it is rated to catch'],
                                           ['Media type', 'Sediment, carbon, specialty'], ['Rated capacity', 'Gallons before replacement'], ['Certification marks', 'NSF/ANSI standards the exact model meets']]),
   SLOT('diagram', 'filter-cartridge-measurement-guide', 'How to measure a filter cartridge: overall length, outside diameter, inner core and end caps', 'Cartridge drawing with dimension arrows for length, OD, core ID; end cap styles (open, flat, gasket). Mobile.'),
   H('Compatible vs original cartridges'),
   P('Compatible cartridges can fit the same housing, but certification belongs to the exact product. Look up the replacement’s own model number in the NSF, WQA or IAPMO listings before relying on its claims.'),
   SLOT('image', 'assorted-replacement-filter-cartridges', 'Assorted replacement water filter cartridges of different sizes on a workbench', 'Real-looking photo: slim and big cartridges, pleated and carbon, tape measure. No brand.'),
  ],
  faq_add=[Q('Are 10-inch filter cartridges all the same?', 'No — diameter, exact length and end caps vary; measure the old cartridge before ordering.')],
  guides_add=[L('Filter housing sizes', 'filt-housing-sizes.dc.html'), L('Replacing filter cartridges', 'filt-cartridge-replacement.dc.html')]),

 'tool-zip-hardness.dc.html': dict(
  blocks=[ORIG(),
   H('Turning a result into a decision'),
   OL('Convert the reading to grains per gallon with our converter.', 'If you are on city water, compare with your utility’s Consumer Confidence Report for your address.', 'If you have a private well, test your own water — nearby stations may tap different aquifers.', 'Size a softener only from your own result.'),
   SLOT('diagram', 'zip-hardness-lookup-to-decision', 'From ZIP hardness lookup to decision: nearby measurements, utility report or own well test, convert units, decide on treatment', 'Simple flow with four steps and icons. Mobile vertical.'),
   SLOT('image', 'hardness-test-strip-and-map', 'Hardness test strip beside a printed regional map', 'Real-looking photo: test strip next to generic map print on a table. No brand, no real data.'),
  ],
  faq_add=[Q('Is the hardness near my ZIP code the same as my tap water?', 'Not necessarily — utilities may blend sources and wells may draw from different aquifers. Check your utility report or test.')],
  tools=[L('Hardness converter', 'tool-hardness-converter.dc.html'), L('Water softener sizing calculator', 'SoftenerCalc.dc.html')]),
}
