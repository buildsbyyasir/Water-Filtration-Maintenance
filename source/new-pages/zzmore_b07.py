# Depth pass 7 (Dec 17, 2026). Each addition answers something searchers of the page's keyword look for
# and the page did not yet cover (checked against the top results; see docs/DEPTH-TARGETS.md).
# Facts come from the sources named; our own arithmetic is labeled.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'
NOTE17 = CO('info', 'About the prices:', 'ranges are national figures published by the cost-data sites named in each row (' + C17 + '), not quotes we collected. Use them to sanity-check two or three itemized local quotes.')

MORE = {
 'wq-tds.dc.html': dict(blocks=[
   H('Reading the number'),
   P('EPA’s 500 mg/L secondary standard is about taste and scale, not health. For taste, Culligan cites the World Health Organization’s scale:'),
   TB(['TDS (mg/L)', 'WHO taste rating'], [['Under 300', 'Excellent'], ['300 – 600', 'Good'], ['600 – 900', 'Fair']]),
   P('A reading tells you how much is dissolved, not what. A water with 300 mg/L of calcium and bicarbonate can be fine, while lead harmful at a few parts per billion barely moves a meter at all.'),
   H('Using a TDS meter well'),
   UL('Rinse the probe in the water you are testing and wait for the number to settle.',
      'Temperature changes conductivity. Most meters compensate automatically; compare readings taken at similar temperatures.',
      'Meters estimate TDS from conductivity using a conversion factor, and factors differ between brands — so two meters can disagree by a little on the same glass.',
      'Check the meter now and then in a calibration solution of known value; replace it if it drifts and cannot be adjusted.',
      'Handheld meters cost roughly $10 to $100, according to Water & Wastes Digest.'),
   H('TDS and other treatment'),
   TB(['Equipment', 'What happens to TDS', 'What to watch'], [
      ['Reverse osmosis', 'Drops sharply at the RO faucet', 'Rejection % falling over months means the membrane is wearing'],
      ['Water softener', 'Changes little — sodium replaces calcium and magnesium', 'Use a hardness test, not TDS, to check a softener'],
      ['Carbon filter', 'Changes little', 'Carbon targets chlorine and organics, not dissolved minerals'],
      ['Distiller', 'Drops sharply', 'A rising reading points to a carry-over or scale problem']]),
   P('On a private well, a sudden jump in TDS — after a flood, drought or nearby construction — is a reason to send a full sample to a certified lab.'),
  ], faq_add=[
   Q('Does a water softener lower TDS?', 'Not much. It swaps calcium and magnesium for sodium, so the total stays similar. Check a softener with a hardness test.'),
   Q('What is an excellent TDS level for taste?', 'The World Health Organization rates under 300 mg/L as excellent and 300 to 600 as good for taste, as cited by Culligan.'),
   Q('Why do two TDS meters give different readings?', 'They estimate TDS from conductivity using different conversion factors, and temperature affects the reading.')],
  sources_add=['US EPA — Secondary drinking water standards (TDS 500 mg/L)', 'Culligan — What is TDS (WHO taste classification)',
               'Water & Wastes Digest — What is total dissolved solids', 'InspectandTest — TDS meter guide (conversion factors, lead)']),

 'tr-distillation.dc.html': dict(blocks=[
   H('How much water a distiller makes'),
   TB(['Distiller type', 'Heating element', 'Output'], [
      ['Portable countertop', '500 – 700 watts', '3 – 4 gallons per day'],
      ['Larger units', '1,000 – 1,500 watts', '8 – 12 gallons per day']]),
   P('Those figures come from the Cooperative Extension drinking-water program. Countertop units usually make about a gallon per batch, which takes several hours; Connecticut’s health department notes storage containers range from about 1 to 15 gallons.'),
   H('Energy use'),
   P('Worked example (our arithmetic): a 750-watt countertop unit that takes about 4 hours per gallon uses 0.75 × 4 = 3 kilowatt-hours per gallon. Multiply by the price per kWh on your electric bill to see your cost per gallon — at 3 kWh a gallon, a household distilling 2 gallons a day uses about 180 kWh a month. Extension guidance notes some distillers use incoming water as the coolant before boiling it, which saves energy.'),
   H('What distillation does not remove well'),
   P('Connecticut’s Department of Public Health says distillation is not effective at removing most volatile organic compounds, because many boil off with the steam and condense back into the water. That is why many units add a carbon post-filter or a vent.'),
   H('Keeping a distiller working'),
   UL('Descale the boiling chamber often; hard water leaves a crust quickly.',
      'Alberta Agriculture says to change the carbon filter every 3 months or every 150 to 200 gallons of distilled water.',
      'On automatic units, Alberta notes a sticking float valve can let undistilled water into the holding tank — check it during cleaning.',
      'Store distilled water in a clean, covered container.'),
  ], faq_add=[
   Q('How many gallons a day does a home water distiller make?', 'Portable 500- to 700-watt units make about 3 to 4 gallons a day; larger 1,000- to 1,500-watt units make 8 to 12, per Cooperative Extension.'),
   Q('How much electricity does a water distiller use?', 'Roughly 3 kWh per gallon for a 750-watt unit taking about 4 hours per gallon (our arithmetic).'),
   Q('Does distillation remove VOCs?', 'Not most of them, according to the Connecticut Department of Public Health — a carbon post-filter helps.')],
  sources_add=['Cooperative Extension (extension.org) — Drinking water treatment: distillation',
               'Connecticut Department of Public Health — Distillation treatment systems for private drinking water',
               'Alberta Agriculture — Water distillers (maintenance)']),

 'wq-aquifers.dc.html': dict(blocks=[
   H('Artesian wells, explained'),
   P('USGS explains that when a well taps a confined aquifer, water rises above the top of the aquifer because it is under pressure — and may even flow out at the land surface. That is an artesian well; one that flows on its own is a flowing artesian well.'),
   H('Why deep groundwater can be very old'),
   P('A confined aquifer is often recharged where its layer reaches the surface, sometimes far away. The Maryland Geological Survey notes water in the deeper confined aquifers of Maryland’s Coastal Plain may not have seen daylight for tens to hundreds of thousands of years. Shallow water-table aquifers, by contrast, are refilled by local rain and snowmelt.'),
   H('What pumping does'),
   TB(['', 'Unconfined (water-table) aquifer', 'Confined aquifer'], [
      ['When you pump', 'The water table drops and pore spaces near the well drain', 'Pressure drops; the aquifer stays full of water'],
      ['Storage term', 'Specific yield', 'Storativity'],
      ['Typical depth', 'Near the surface', 'Generally at significant depth']]),
   P('The table follows Penn State’s groundwater course and the Bureau of Reclamation’s groundwater basics. Both kinds can exist under the same property, one above the other.'),
   H('Why your well level changes'),
   P('USGS notes the water level in a well depends on the well’s depth, which kind of aquifer it taps, and how much pumping happens nearby. A static level that keeps falling year after year is worth discussing with a well contractor before the pump is left high and dry.'),
  ], faq_add=[
   Q('What is an artesian well?', 'A well into a confined aquifer where pressure pushes water above the top of the aquifer — sometimes out of the ground on its own (USGS).'),
   Q('Can a property have both confined and unconfined aquifers?', 'Yes. They often lie one above the other, separated by clay or dense rock.'),
   Q('How old is groundwater?', 'It varies widely. Shallow water may be recent rain; Maryland’s geological survey says some deep confined water is tens to hundreds of thousands of years old.')],
  sources_add=['USGS — Aquifers and groundwater; Confined vs. unconfined aquifers (FAQ)', 'Maryland Geological Survey — How groundwater works',
               'U.S. Bureau of Reclamation — Groundwater basics: aquifers', 'Penn State — EARTH 111: Types of aquifers']),

 'wq-hardness-test-kits.dc.html': dict(blocks=[
   H('How accurate each method is'),
   TB(['Method', 'How it reads', 'Typical precision'], [
      ['Test strips', 'Color bands, often 0, 1, 3, 7, 10, 15 and 25 gpg', 'A range — one review site puts it at about ±25 to 50 ppm'],
      ['EDTA drop (titration) kit', 'Count drops until the color changes', 'About 1 gpg (17 ppm) on common home kits'],
      ['Certified lab', 'Instrument measurement', 'Most precise; can report calcium, magnesium, iron and manganese']]),
   P('Hach, a test-equipment maker, says test strips should not be used when an exact hardness value is required — so use a drop kit or lab result for sizing a softener.'),
   H('Getting a good result'),
   UL('Keep strips sealed and use them before the expiration date — humidity degrades the pads.',
      'Read strips in daylight; color matching is harder under warm indoor light.',
      'On a drop kit, follow the kit’s count — many home kits read one drop as 1 grain per gallon, but check yours.',
      'To check a softener, test both the raw water (a tap before the softener, or the outdoor spigot if it is on hard water) and a softened tap.',
      'On a well, test for iron too — many dealers add compensation for iron when sizing.'),
   H('Temporary and permanent hardness'),
   P('Hach explains that hardness is the water’s soap-consuming capacity. Carbonate (temporary) hardness comes from calcium and magnesium bicarbonate and is what forms scale in water heaters; non-carbonate (permanent) hardness comes from chlorides, sulfates and nitrates. A total-hardness kit measures both together, which is the number softener sizing uses.'),
   H('If you are on city water'),
   P('Your utility’s annual water quality report often lists hardness — sometimes as a range. A home test still helps because hardness can vary by season and source.'),
  ], faq_add=[
   Q('Are titration hardness kits more accurate than strips?', 'Yes. Drop kits read to about 1 grain per gallon; strips give color ranges. Hach advises against strips when an exact value is needed.'),
   Q('What is temporary hardness?', 'Hardness from calcium and magnesium bicarbonate — the kind that forms scale when water is heated.')],
  sources_add=['Hach — Hardness (total, Ca and Mg): measurement methods', 'WaterHardness.org — Water hardness test kits (strip vs titration precision)',
               'InspectandTest — Water hardness test guide (strip ranges, storage)']),

 'home-wh-sizes.dc.html': dict(blocks=[
   H('DOE’s peak-hour worksheet'),
   P('The U.S. Department of Energy estimates these average gallons of hot water per use:'),
   TB(['Use', 'Average hot water per use'], [
      ['Shower', '20 gallons'], ['Shaving (0.05 gal/min)', '2 gallons'], ['Hand dishwashing or food prep (2 gal/min)', '3 gallons'],
      ['Automatic dishwasher', '7 gallons'], ['Clothes washer, top-loader', '25 gallons'], ['Clothes washer, front-loading (H-axis)', '15 gallons']]),
   P('DOE’s example: three showers, one shave and one hand-dishwashing in the same hour add up to 66 gallons, so that household needs a first-hour rating of 66 gallons or more. Add your own busiest hour the same way.'),
   P('Worked example (our arithmetic): two showers (40) plus a top-loading wash (25) in the same hour is 65 gallons — a 50-gallon tank alone is not the measure; check that its first-hour rating reaches at least 65.'),
   H('Rule-of-thumb sizes by household'),
   P('CenterPoint Energy publishes this starting point for tank capacity; the first-hour rating still decides:'),
   TB(['Household', 'Higher demand', 'Regular or low demand'], [
      ['1 – 2 people', '40 – 50 gal', '30 gal'], ['2 – 3 people', '40 – 50 gal', '40 gal'],
      ['3 – 4 people', '50 – 75 gal', '40 gal'], ['5 or more', '75 gal', '50 gal']]),
   P('Angi suggests adding about 10 gallons per person beyond five.'),
   H('Where to find the first-hour rating'),
   UL('DOE says the FTC requires an EnergyGuide label on new conventional storage water heaters, with the first-hour rating in the top-left corner as “Capacity (first hour rating).”',
      'Heat pump water heaters do not have to carry that label, so check the maker’s literature.',
      'The rating depends on tank size, heat source and the size of the burner or element — Rheem notes gas heaters recover faster, so two tanks of the same size can deliver different amounts.'),
   H('Sizing a tankless heater instead'),
   P('DOE says tankless units are rated by temperature rise at a given flow rate. Add the flow of fixtures you run together — for example, a 0.75 gpm faucet and a 2.5 gpm shower is 3.25 gpm. Temperature rise is your target temperature minus incoming water temperature; DOE suggests assuming 50 °F if you do not know it, which means a 70 °F rise for 120 °F water. DOE notes typical ratings of a 70 °F rise at 5 gpm for gas units and at 2 gpm for electric units, and cautions that 140 °F output raises scald risk.'),
  ], faq_add=[
   Q('Is a 50-gallon electric water heater enough for a family of four?', 'Often, but check its first-hour rating against your busiest hour. DOE’s example family needs 66 gallons in that hour; electric tanks recover more slowly than gas.'),
   Q('Where is the first-hour rating on a water heater?', 'On the EnergyGuide label, top-left, as “Capacity (first hour rating),” per DOE.'),
   Q('What flow rate does a tankless water heater need?', 'At least the total of fixtures used at once; DOE’s example of one faucet and one shower is 3.25 gpm.')],
  sources_add=['U.S. Department of Energy — Sizing a new water heater (worksheet, tankless sizing)', 'CenterPoint Energy — Residential water heater sizing guide',
               'Angi — What size water heater do I need', 'Rheem — What size gas water heater do I need']),

 'home-trenchless-sewer-repair.dc.html': dict(blocks=[
   H('Cost by length of line'),
   P('Angi’s 2024 data for trenchless replacement by length:'),
   TB(['Line length', 'Trenchless replacement (Angi)'], [
      ['25 – 35 ft', '$1,500 – $8,750'], ['35 – 45 ft', '$2,100 – $11,250'], ['45 – 55 ft', '$2,700 – $13,750'],
      ['55 – 75 ft', '$3,300 – $18,750'], ['75 – 100 ft', '$4,500 – $25,000']]),
   P('Angi lists pipe lining at about $135 to $150 per linear foot and pipe bursting with lining at about $150 to $190 per linear foot.'),
   NOTE17,
   H('Other trenchless methods'),
   TB(['Method', 'What it does', 'Notes'], [
      ['Slip lining', 'Pulls a smaller plastic pipe through the old one', 'Angi calls it the oldest no-dig method; needs two access holes'],
      ['Spray (coating) lining', 'Sprays a coating inside the pipe', 'Angi lists it for minor leaks'],
      ['Spot or sectional repair', 'Short liner over one defect', 'Only when the rest of the line is sound']]),
   H('What industry groups say'),
   UL('NASSCO, the sewer-rehabilitation trade association, notes cured-in-place lining has been in common use for more than 50 years.',
      'NASSCO describes pipe bursting as a way to replace or upsize existing pipe — lining cannot make a line bigger.',
      'Angi reports high-density polyethylene (HDPE) as the most common trenchless pipe material and says trenchless repairs are expected to last up to 100 years — ask what warranty the installer actually puts in writing.'),
  ], faq_add=[
   Q('How much does trenchless sewer repair cost per foot?', 'Angi lists lining at about $135 to $150 and bursting with lining at about $150 to $190 per linear foot (' + C17 + ').'),
   Q('Can pipe lining make my sewer line bigger?', 'No. Lining slightly reduces the inside diameter; pipe bursting can replace with the same or a larger size, per NASSCO.')],
  sources_add=['Angi — Trenchless sewer line cost (2024 data), ' + C17, 'Angi — No-dig sewer pipe repairs; What is a trenchless sewer repair',
               'NASSCO — Technologies defined in pipe rehabilitation (2025)']),
}
