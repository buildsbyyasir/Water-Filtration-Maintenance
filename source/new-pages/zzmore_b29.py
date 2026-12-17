# Depth pass 29 (Dec 17, 2026) — 30 content pages at ~560–645 words.
import importlib.util, os
_s = importlib.util.spec_from_file_location('zh', os.path.join(os.path.dirname(__file__), 'zdeep_helpers.py'))
Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
H, P, UL, OL, TB, CO, Q = Z.H, Z.P, Z.UL, Z.OL, Z.TB, Z.CO, Z.Q

C17 = 'checked Dec 17, 2026'

MORE = {
 'wq-tannins.dc.html': dict(blocks=[
   H('Why softening usually comes first'),
   P('Tannin resin is an anion resin: tannins carry a slight negative charge and are exchanged for chloride, and the resin is regenerated with salt (WaterWorld). Water & Wastes Digest notes that dealers usually soften first, because hardness and iron can foul the anion resin, and hardness above about 10 grains entering a tannin unit can drop out as calcium carbonate that blinds the resin.'),
   TB(['Point', 'What the trade literature says'], [
      ['Backwash rate', 'Anion resin is lighter than softener resin: about 2 gpm/ft² versus about 5 gpm/ft² (WaterWorld)'],
      ['Chloride', 'Regeneration adds chloride; the secondary standard is 250 mg/L (WWD)'],
      ['Results vary by area', 'A method that works in one place may fail ten miles away, depending on vegetation (WWD)']]),
   P('Ask the installer for a written expected removal for your measured color or tannin level, and how often resin cleaning is planned.'),
  ], faq_add=[
   Q('Does a water softener remove tannins?', 'No. Tannins pass through softening (cation) resin; they need anion resin or another targeted method.')],
  sources_add=['WaterWorld — Tannin removal', 'Water & Wastes Digest — Tannin removal', 'University of Nevada, Reno Extension — Matching water quality problems to treatment (SP-00-19)']),

 'filt-brine-tank.dc.html': dict(blocks=[
   H('Breaking a salt bridge safely'),
   P('A salt bridge is a hard crust over an empty space, so salt never dissolves into brine (GE Appliances). Maker manuals describe the same gentle fix:'),
   OL('Put the softener in bypass.', 'Push a broom handle down into the salt; a hard layer above the bottom is likely a bridge.', 'Break it carefully — do not pound the walls; GE warns this can crack the tank.', 'If it will not break, GE suggests pouring about 1 gallon of warm (not hot) water in to help dissolve it.', 'Scoop out chunks, then run a manual regeneration and confirm the brine level drops.'),
   P('EcoWater lists high humidity, the wrong salt, an overfull tank and long gaps between regenerations as common causes. GE’s manuals advise filling with less salt, more often, in humid areas, and using nugget or pellet salt only.'),
  ], faq_add=[
   Q('How do I know I have a salt bridge?', 'The tank looks full of salt but water is hard. A broom handle that stops on a hard layer above the bottom usually confirms it.')],
  sources_add=['GE Appliances — Water softener salt bridge', 'EcoWater Systems — Salt bridges', 'GE GNSF18Z01 owner’s manual — Breaking a salt bridge']),

 'wq-chlorine.dc.html': dict(blocks=[
   H('The federal limits'),
   P('EPA sets a Maximum Residual Disinfectant Level (MRDL) of 4.0 mg/L for chloramines, measured as chlorine (Water Quality Association; Health Canada). Utilities must keep some disinfectant throughout the pipes so bacteria do not regrow (Virginia Department of Health).'),
   TB(['Example', 'Typical tap level (as published)'], [['Lincoln and Omaha, Nebraska (chloramine)', 'About 0.5–2.3 ppm (University of Nebraska–Lincoln)'], ['Federal ceiling', '4.0 mg/L MRDL']]),
   H('Two groups who must act'),
   UL('Dialysis: chloraminated water must not be used for dialysis; utilities notify dialysis providers when they switch (Health Canada).', 'Aquariums: chlorine and chloramine harm fish (Virginia Department of Health); Health Canada says aquarium owners need aeration or chlorine/chloramine quenching.'),
   P('For everyone else, Virginia’s health department says chloraminated water that meets EPA’s standard is safe for drinking, bathing and laundry.'),
  ], faq_add=[
   Q('What is the legal limit for chloramine in tap water?', 'EPA’s maximum residual disinfectant level is 4.0 mg/L as chlorine.')],
  sources_add=['Water Quality Association — Chloramine fact sheet', 'Virginia Department of Health — Chloramines', 'Health Canada — Water Talk: Chloramines in drinking water', 'University of Nebraska–Lincoln Extension — G1704 Drinking water: chloramines']),

 'filt-acid-neutralizer.dc.html': dict(blocks=[
   H('Which method fits your pH'),
   P('Neutralizing filters dissolve calcite (limestone) or magnesium oxide into the water to raise pH, and extension sources note this can increase hardness. Soda ash injection raises pH without adding hardness (eXtension, Nelsen data).'),
   TB(['Water', 'Common approach (dealer and extension guidance)'], [
      ['pH about 6.0–6.9', 'Calcite neutralizer'],
      ['pH below about 6.0', 'Calcite blended with magnesium oxide (Corosex)'],
      ['pH in the low 5s or high 4s', 'Soda ash injection with a chemical feed pump'],
      ['Hardness above about 10 gpg', 'Soda ash may suit better than calcite, which adds hardness']]),
   P('UMass Extension notes soda ash feed can raise pH to 8 or higher, so dosing needs setting and checking. Test pH, alkalinity and hardness before choosing.'),
  ], faq_add=[
   Q('Does an acid neutralizer make water harder?', 'Calcite and magnesium oxide filters add calcium or magnesium, so hardness usually rises; soda ash injection does not.')],
  sources_add=['eXtension — Drinking water treatment: pH adjustment', 'UMass Extension — pH/acidity of private drinking water wells', 'Clean Water Store — Choosing a calcite neutralizer (dealer guidance)']),

 'prob-bacteria-positive.dc.html': dict(blocks=[
   H('How states say to retest'),
   TB(['Source', 'Guidance'], [
      ['New Jersey Department of Health', 'Total coliform positive, E. coli negative: retest within the week and again six months later'],
      ['Vermont Department of Health', 'After repairs and disinfection, retest two to three days after the chlorine smell is gone'],
      ['Wisconsin DHS', 'Retest a week after disinfection; keep using another water source meanwhile'],
      ['Mississippi State Extension', 'After a negative result, retest in 6 months to a year, then at least yearly']]),
   P('If coliform keeps returning, or E. coli is found even once, New Jersey advises identifying and correcting the possible contamination sources, such as surface contamination near the well, not just disinfecting again.'),
  ], faq_add=[
   Q('How soon should I retest after shocking a well?', 'Vermont says two to three days after the chlorine smell is gone; Wisconsin says about a week.')],
  sources_add=['New Jersey Department of Health — Total coliform and E. coli in private well water', 'Vermont Department of Health — Coliform bacteria', 'Wisconsin DHS — Bacteria in private wells (P-02132)', 'Mississippi State University Extension — P3078']),

 'prob-well-pump-problems.dc.html': dict(blocks=[
   H('Short cycling: check the tank first'),
   P('InspectAPedia identifies loss of air in the pressure tank as the most common cause of a pump turning on and off every few seconds. A tank that feels heavy, or water from its air valve, points the same way.'),
   UL('A waterlogged tank or burst bladder.', 'A leak in the well piping.', 'Silt clogging the pressure switch tube.', 'Wrong pressure switch settings.'),
   P('InspectAPedia warns very rapid cycling can damage the pump or switch, so treat it as urgent. A pump that runs nonstop can instead mean a plumbing leak, a falling water level or a pump too large for the well.'),
   CO('danger', 'Electrical safety:', 'pressure switches carry line voltage. Turn off the breaker before opening the cover, or leave switch work to a licensed pump installer.'),
  ], faq_add=[
   Q('Why does my well pump click on and off quickly?', 'Most often the pressure tank has lost its air charge; a leak or a clogged switch can also cause it.')],
  sources_add=['InspectAPedia — Water pump short cycling causes']),

 'wq-alkalinity-lsi.dc.html': dict(blocks=[
   H('One extension scale for the index'),
   P('University of Georgia Extension (C 858-9) calculates the saturation index from pH, hardness, alkalinity, total dissolved solids and temperature. Negative values point toward corrosion; positive values toward scale; values near zero toward balance.'),
   TB(['UGA scale', 'Meaning'], [['Above −1.0 and below 1.0', 'No corrosive or scale-forming effect; treatment unneeded'], ['1.0 to below 3.0', 'Mild scale; treatment optional'], ['3.0 to below 4.0', 'Moderate scale; consider treatment'], ['4.0 or more', 'Severe scale; treatment recommended']]),
   P('Other references draw tighter lines — some treat anything below −0.5 as serious corrosion. Read the number with the scale your lab or source used, and look at copper and lead results alongside it.'),
  ], faq_add=[
   Q('Is a negative LSI always a problem?', 'It indicates a tendency to dissolve calcium carbonate; how much it matters depends on the scale used and on metal test results.')],
  sources_add=['University of Georgia Extension — Corrosive or scaling water (C 858-9)', 'Lenntech — Langelier saturation index']),

 'filt-cartridge-replacement.dc.html': dict(blocks=[
   H('What “capacity” on the box means'),
   P('Certification to NSF/ANSI 53 requires the maker to state filter capacity — the volume that can pass before the cartridge must be changed. NSF says to replace it at that point so it keeps reducing the contaminants it is certified for.'),
   TB(['Example from a data sheet', 'Stated life'], [['Pentair Everpure H-54', '750 gallons, up to 1 year; replace when capacity is reached or flow slows'], ['A refrigerator filter (Lowe’s data sheet)', '750 gallons; every 6 months on models without an indicator']]),
   P('NSF also notes cartridges are not necessarily universal: use the replacement the maker lists, or one certified for the same housing. EPA’s filter guide says to track days or gallons when there is no indicator light.'),
  ], faq_add=[
   Q('Can I use a filter past its rated capacity?', 'NSF says to replace it at the stated capacity so it keeps reducing certified contaminants.')],
  sources_add=['NSF — Changing water filters', 'NSF — Certified product listings for lead reduction', 'Pentair Everpure H-54 specification sheet', 'US EPA — Learn how to maintain your water filter']),

 'sep-choosing-company.dc.html': dict(blocks=[
   H('What health departments suggest'),
   UL('Contact at least three septic professionals before hiring (King County, Washington).', 'Ask whether the price includes county fees and electrical work (King County).', 'For a repair, the installer should inspect and find the cause of failure before proposing work (King County).', 'If a new tank is installed, make sure the contractor warrants it watertight (University of Rhode Island).', 'Spell out components, payment schedule and site restoration in the contract (University of Rhode Island).'),
   P('Licensing differs by state. Washington, for example, requires installers to be approved by the local health department — ask which license or approval applies and check it.'),
  ], faq_add=[
   Q('How many septic quotes should I get?', 'King County recommends contacting at least three professionals.')],
  sources_add=['King County Public Health — Professionals who can help', 'University of Rhode Island — Finding a wastewater professional', 'Washington DOH — Hiring a septic system professional']),

 'wq-turbidity.dc.html': dict(blocks=[
   H('The numbers utilities must hit'),
   TB(['Filtration type', '95% of monthly readings', 'Never above'], [['Conventional or direct filtration', '0.3 NTU', '1 NTU'], ['Slow sand or diatomaceous earth', '1 NTU', '5 NTU']]),
   P('These come from EPA’s surface water treatment rules (40 CFR 141 and the Long Term 1 rule quick reference).'),
   P('There is no federal turbidity limit for private wells. If your well water turns cloudy after storms, treat it as a sign surface water may be reaching the well and test for bacteria.'),
  ], faq_add=[
   Q('What turbidity must city water meet?', 'For conventional filtration, 0.3 NTU in at least 95% of monthly readings and never more than 1 NTU.')],
  sources_add=['eCFR — 40 CFR 141.551', 'US EPA — Long Term 1 Enhanced Surface Water Treatment Rule quick reference']),

 'soft-regeneration.dc.html': dict(blocks=[
   H('Salt dose: more is not proportionally better'),
   P('Alberta Agriculture notes one cubic foot of high-capacity resin can remove about 30,000 grains. Getting all of that takes a heavy salt dose; lower doses recover less capacity per regeneration but more grains per pound of salt.'),
   TB(['Salt dose per ft³ of resin', 'Effect (dealer literature)'], [['About 6 lb', 'Roughly two-thirds of full capacity; most grains per pound'], ['About 15 lb', 'Near full capacity, but fewer grains per pound']]),
   P('WaterWorld cautions that simply lowering the setting to 6 lb is not enough on its own — valve type and system design also decide efficiency. Change one setting at a time and test hardness afterward.'),
  ], faq_add=[
   Q('Does a higher salt setting soften better?', 'It raises capacity per regeneration, but with diminishing returns per pound of salt.')],
  sources_add=['Alberta Agriculture — Water softening (Agdex 9354)', 'WaterWorld — In search of softener efficiency']),

 'filt-bath-filters.dc.html': dict(blocks=[
   H('The certification for shower filters'),
   P('NSF/ANSI 177 is the standard for shower filtration systems. It covers material safety, structural integrity, minimum flow rate and free available chlorine reduction, and NSF notes there are no federal rules for residential shower filters.'),
   UL('Look for the model on NSF’s or IAPMO’s listing, not just “tested to 177”.', 'Note the rated life — makers list it in gallons or showers.', 'If your utility uses chloramine, check that claim separately; 177 is a free chlorine test.'),
   P('Delta notes certified products must publish a performance data sheet naming what is reduced. Read it before buying.'),
  ], faq_add=[
   Q('What should a shower filter be certified to?', 'NSF/ANSI 177, which tests free available chlorine reduction.')],
  sources_add=['NSF — NSF/ANSI 177 shower filter certification', 'Plumbing & Mechanical — NSF/ANSI 177 overview', 'Delta Faucet — Do shower filters work?']),

 'soft-service.dc.html': dict(blocks=[
   H('Resin life and chlorine'),
   P('WaterWorld reports some resin makers expect standard 8% gel softening resin to last 10–15 years, and that about 2 ppm residual chlorine can cut that in half. Purolite notes little loss at 0.3 mg/L free chlorine in cold water.'),
   UL('On chlorinated city water, a carbon filter ahead of the softener is often recommended (WaterWorld).', 'After well shock chlorination, bypass the softener until chlorine is flushed.', 'Iron fouling also shortens resin life; treat iron first.'),
  ], faq_add=[
   Q('How long does softener resin last?', 'Often 10–15 years for standard resin; heavy chlorine can roughly halve that.')],
  sources_add=['WaterWorld — Extending the life of resin for water softeners', 'Purolite — Factors that affect softening resin performance and life']),

 'filt-sand-filters.dc.html': dict(blocks=[
   H('How slow sand filters actually work'),
   P('Most of the work in a slow sand filter happens in the biological top layer, the schmutzdecke (PMC review). A full-scale study found removing that layer cut bacterial removal by about 2 log, so cleaning must be gentle and the filter needs time to mature again.'),
   P('CDC’s household fact sheet lists proven reduction of protozoa and most bacteria and a flow of up to 0.6 liters per minute — far below household demand. That is why these filters suit drinking-water use where no other treatment exists, not whole-house use.'),
   UL('Expect lower performance while a new filter matures.', 'Follow with disinfection for drinking water.', 'Pressurized “sand filters” sold for sediment are a different device.'),
  ], faq_add=[
   Q('Does a slow sand filter make water safe?', 'CDC lists proven reduction of protozoa and most bacteria — not all — so it is not a stand-alone guarantee.')],
  sources_add=['CDC — Household water treatment: slow sand filtration', 'Hijnen et al., Water Sci. Technol. 2004 — Elimination by slow sand filtration']),

 'filt-microplastics.dc.html': dict(blocks=[
   H('What the 401 microplastics claim covers'),
   P('Microplastics reduction is a claim under NSF/ANSI 401, the emerging-contaminants standard. NSF’s listing shows the claim next to others such as BPA and pharmaceuticals, so check that “Microplastics Reduction” is printed for the exact model.'),
   UL('Search NSF’s 401 listing by brand and model.', 'Note the service cycle in gallons and the flow rate listed beside the claim.', 'A claim without a listing is the maker’s own testing.'),
   P('Pentair’s Everpure H-54 sheet is one example: it lists NSF/ANSI 42, 53 and 401 certification and a 750-gallon capacity. Capacity matters as much as the claim.'),
  ], faq_add=[
   Q('Which standard covers microplastics in filters?', 'NSF/ANSI 401 includes a microplastics reduction claim.')],
  sources_add=['NSF — Certified product listings, NSF/ANSI 401', 'Pentair Everpure H-54 specification sheet']),

 'wq-test-iron.dc.html': dict(blocks=[
   H('What to ask the lab for'),
   P('Minnesota’s health department says iron above 0.3 mg/L is usually considered objectionable, and suggests testing hardness, pH, alkalinity and iron bacteria alongside iron. Illinois notes as little as 0.3 mg/L can turn water reddish brown.'),
   TB(['What you see', 'Likely form'], [['Clear at the tap, red or brown after standing', 'Ferrous (clear-water) iron'], ['Red or yellow straight from the tap', 'Ferric (red-water) iron'], ['Slime or red-brown film in the toilet tank', 'Possible iron bacteria']]),
   P('UGA Extension notes iron bacteria can be a problem with iron as low as 0.01 ppm — far below staining levels — so mention slime to the lab.'),
  ], faq_add=[
   Q('What iron level causes stains?', 'About 0.3 mg/L, the EPA secondary level; Minnesota calls levels above it usually objectionable.')],
  sources_add=['Minnesota Department of Health — Iron in well water', 'Illinois DPH — Iron in drinking water', 'University of Georgia Extension — Iron and manganese (C 858-11)']),

 'wq-manganese.dc.html': dict(blocks=[
   H('The numbers in one place'),
   TB(['Level', 'Meaning'], [['0.05 mg/L', 'EPA secondary level: taste, staining, dark water'], ['0.3 mg/L', 'EPA lifetime health advisory; also the 10-day limit for infants under 6 months'], ['1 mg/L', 'EPA one-day and 10-day advisory for adults']]),
   P('Maine and Rhode Island summarize EPA’s advice: infants up to 6 months should not drink water — or formula made with it — above 0.3 mg/L for more than 10 days a year. Alaska advises stopping right away for infants when levels exceed 0.3 mg/L.'),
   P('Maine notes infants absorb more manganese and excrete less than adults, which is why the infant guidance is stricter.'),
  ], faq_add=[
   Q('Is manganese in well water dangerous for babies?', 'EPA advises infants under 6 months not drink water above 0.3 mg/L for more than 10 days a year.')],
  sources_add=['Maine CDC — Manganese in drinking water', 'Rhode Island DOH — Manganese do-not-drink policy', 'Alaska DEC — Manganese fact sheet', 'MassDEP — ORSG for manganese']),

 'filt-birm.dc.html': dict(blocks=[
   H('Operating limits from Clack'),
   TB(['Condition', 'Clack data sheet'], [['pH', '6.8–9.0 (8.0–9.0 for manganese)'], ['Dissolved oxygen', 'At least 15% of the iron content'], ['Hydrogen sulfide', 'None; remove before Birm'], ['Oil and polyphosphates', 'None present'], ['Free chlorine', 'Less than 0.5 ppm'], ['Organic matter', 'Not over 4–5 ppm'], ['Alkalinity', 'More than twice combined sulfate and chloride']]),
   P('Clack says low pH or lack of oxygen are the most likely causes of media destruction when chlorine and sulfide are absent. Below pH 6.8, a neutralizer such as Corosex, calcite or soda ash ahead of Birm is the usual fix; low oxygen can be raised by aeration.'),
  ], faq_add=[
   Q('Why did my Birm filter stop removing iron?', 'Clack lists low pH or low dissolved oxygen as the most likely causes when chlorine and sulfide are absent.')],
  sources_add=['Clack Corporation — Birm media data sheet']),

 'filt-countertop-ro.dc.html': dict(blocks=[
   H('Read the certification line carefully'),
   UL('NSF/ANSI 58 is the reverse osmosis performance standard; look for the model on the certifier’s listing.', 'NSF/ANSI 372 covers lead content of materials, not contaminant removal.', 'Some products list 58 for materials only — that is not a performance claim.', 'Check the efficiency rating on the performance data sheet.'),
   P('Countertop units fill from a reservoir instead of a pipe, so production depends on you refilling it. Keep the reservoir clean and follow the maker’s filter schedule.'),
  ], faq_add=[
   Q('Is NSF/ANSI 372 the same as 58?', 'No. 372 covers lead-free materials; 58 covers RO performance.')],
  sources_add=['Water Filter Guru — Countertop RO comparison (certification column)']),

 'home-yard-storm-drains.dc.html': dict(blocks=[
   H('Redirecting downspouts the right way'),
   P('EPA’s Soak Up the Rain program and Penn State Extension suggest sending downspouts to lawn, garden or a rain garden instead of pavement or the storm drain. Local guides add practical limits:'),
   UL('Keep the water flowing away from the foundation; Portland says roof runoff must not pool at the base of a building.', 'Portland asks for a soak-in area at least 10% of the roof area draining to it.', 'University of Maryland Extension limits the receiving slope to 5% or less.', 'Get any local permits first; some cities credit stormwater bills for redirection.'),
  ], faq_add=[
   Q('Where should a downspout drain?', 'To a lawn, garden or rain garden that slopes away from the house — not onto pavement or into the storm drain.')],
  sources_add=['US EPA — Soak Up the Rain', 'Penn State Extension — How can I control stormwater on my property?', 'City of Portland — Downspout disconnect', 'University of Maryland Extension — Disconnecting downspouts (EBR-336)', 'Arlington County, VA — Downspout redirection']),

 'well-vfd.dc.html': dict(blocks=[
   H('What a drive does and does not save'),
   P('Pumps & Systems explains that a VFD’s benefit is usually energy savings from running below full speed, not higher pump efficiency — and savings need excess capacity for part of the time. Utah State Extension adds that if only a soft start is needed, a VFD is usually not warranted.'),
   UL('Soft start reduces inrush current and heat (WaterTech).', 'Installing a VFD is not a do-it-yourself project (WaterTech).', 'Some installers pair a drive with a 4- or 8-gallon tank; follow the drive maker’s manual (The Driller).', 'Ask about surge protection; extension guidance lists lightning and surge arrestors.'),
  ], faq_add=[
   Q('Will a VFD lower my electric bill?', 'Only if demand often runs below full pump capacity; otherwise savings are small.')],
  sources_add=['Pumps & Systems — Choosing VFDs for water applications', 'Utah State University Extension — VFDs for irrigation pumps', 'WaterTech — The ABCs of installing a VFD', 'The Driller — Constant pressure systems']),

 'well-artesian.dc.html': dict(blocks=[
   H('Why uncontrolled flow matters'),
   P('USGS defines the potentiometric surface as the level water rises to in a tightly cased artesian well; when it is above ground, the well flows. British Columbia’s guidance gives the cost of leaving one open: a 10 gpm flow wastes 14,400 gallons a day.'),
   UL('Minnesota rules require flow control able to stop all flow — a valved pipe, watertight pump connection, special pitless unit or receiving tank.', 'Minnesota’s health department warns that once flow becomes uncontrolled it is often difficult or impossible to regain control.', 'USDA NRCS says a licensed well contractor must perform all work on an existing flowing well.'),
  ], faq_add=[
   Q('Can I cap a flowing well myself?', 'No. NRCS and state rules require a licensed well contractor for flowing wells.')],
  sources_add=['USGS — Artesian water and artesian wells', 'Minnesota Rules 4725.3450', 'Minnesota Department of Health — Flowing well special construction area', 'USDA NRCS — Practice standard 352', 'British Columbia — Flowing artesian wells']),

 'filt-ro-membranes-tanks.dc.html': dict(blocks=[
   H('Two checks before buying parts'),
   TB(['Check', 'Typical target (maker manuals)'], [['Tank air with the tank empty', 'About 5–7 psi; some makers specify 7–8 psi'], ['Membrane rejection', 'Replace when below about 80%']]),
   P('Our arithmetic for rejection: (tap TDS − RO TDS) ÷ tap TDS. Tap 300 ppm and RO 30 ppm gives 90%. If the tank spurts water from the air valve when checked, the bladder has failed and the tank needs replacing (Fresh Water Systems).'),
   P('Use the figure in your own system’s manual; tank precharges differ by model.'),
  ], faq_add=[
   Q('What pressure should an empty RO tank have?', 'Most manuals say about 5–7 psi; some specify 7–8 psi.')],
  sources_add=['Brita — RO storage tank pressure', 'ESP Water Products — RO troubleshooting guide', 'Fresh Water Systems — Troubleshooting RO systems']),

 'tr-sediment-filtration.dc.html': dict(blocks=[
   H('Nominal versus absolute ratings'),
   P('University of Nebraska–Lincoln Extension says a nominal-rated cartridge should trap about 85% of particles at its rating, and an absolute-rated one about 99.9%. Absolute ratings matter before UV or other sensitive equipment.'),
   P('Maker sheets give a practical change point. Aqua-Flo’s data says initial pressure drop is under 5 psi at rated flow and to change the cartridge when the drop exceeds 10 psi. Gauges before and after the housing make this easy to see.'),
   UL('On sandy wells, staging coarse then fine cartridges spreads the load.', 'A fast-clogging fine cartridge may need a coarser stage ahead of it.'),
  ], faq_add=[
   Q('What is the difference between nominal and absolute microns?', 'Nominal catches about 85% at the rating; absolute about 99.9% (UNL Extension).')],
  sources_add=['University of Nebraska–Lincoln Extension — G1492 Drinking water treatment: sediment filtration', 'Aqua-Flo — Filter cartridge data']),

 'soft-parts.dc.html': dict(blocks=[
   H('Brine not drawing? Check in this order'),
   OL('Probe the salt for a bridge — it can mimic an injector failure.', 'Start a manual regeneration and watch the brine tank; Culligan says the level should begin to drop within a few minutes.', 'With the softener in service and pressure off at the valve, remove and clean the nozzle and venturi as the manual directs (GE).', 'Check the drain line for kinks or restriction; GE notes it can stop brine draw.'),
   P('Sears PartsDirect lists salt bridges, depleted resin, a clogged venturi and timer faults among the main causes of hard water from a softener.'),
  ], faq_add=[
   Q('How do I test whether my softener draws brine?', 'Run a manual regeneration; the brine tank level should start dropping within minutes.')],
  sources_add=['Culligan — Water softener full of water', 'GE water softener owner’s manuals — Cleaning the nozzle and venturi', 'Sears PartsDirect — How to clean a water softener nozzle and venturi']),

 'wq-test-chlorine.dc.html': dict(blocks=[
   H('Reading free, total and combined'),
   P('DPD kits read free chlorine first; adding the next reagent reads total chlorine. Combined chlorine is total minus free (Florida DOH pool guide). The MRDL for chlorine in drinking water is 4 mg/L.'),
   UL('Washington’s health department warns readings under 0.2 mg/L are essentially zero on color kits.', 'Read within the time the kit states; a color that keeps darkening can mean combined chlorine is being counted.', 'Cloudy or colored water can skew the color match.', 'DPD also reacts to permanganate and ozone.'),
  ], faq_add=[
   Q('How do I find combined chlorine?', 'Subtract the free chlorine reading from the total chlorine reading.')],
  sources_add=['Washington DOH — Measuring chlorine residual (331-442)', 'Florida DOH Sarasota — How to use your test kit', 'CHEMetrics — Chlorine free and total kit']),

 'filt-kdf.dc.html': dict(blocks=[
   H('What the certification covers'),
   P('KDF 55 is a copper-zinc medium that works by redox. The maker reports NSF certification to NSF/ANSI 42, the aesthetic-effects standard. That certification is for the medium; a finished filter needs its own listing for the claims on its box.'),
   P('Wider claims, such as heavy-metal or bacteria control, come from the maker’s own literature. Check a finished filter’s performance data sheet to see which claims were certified for that product.'),
  ], faq_add=[
   Q('Is KDF certified?', 'The KDF 55 medium is certified to NSF/ANSI 42; finished filters need their own listings.')],
  sources_add=['Water & Wastes Digest — KDF process medium receives NSF certification', 'Kymera International — KDF-55 product information']),

 'filt-ro-aquarium.dc.html': dict(blocks=[
   H('Use a TDS meter at three points'),
   TB(['Where', 'What it tells you'], [['Tap water', 'Your starting TDS'], ['After the RO membrane', 'Membrane health — rejection should be high'], ['After DI resin', 'Should read 0 for reef use; anything higher means the resin is exhausted']]),
   P('Bulk Reef Supply’s guidance for reef keepers is to replace DI resin when final TDS rises above 0, and to change color-changing resin before the color reaches the top. A failing membrane sends more TDS to the resin and exhausts it faster.'),
  ], faq_add=[
   Q('When should I replace DI resin?', 'When water leaving the DI stage reads above 0 TDS.')],
  sources_add=['Bulk Reef Supply — RO/DI FAQs and DI resin replacement']),

 'home-recirculation-pumps.dc.html': dict(blocks=[
   H('What Energy Star and DOE research say'),
   P('Energy Star notes demand recirculation can save water and energy, but systems that run continuously may use more energy — pumping plus heat lost from pipes — than they save by cutting wasted water.'),
   P('In a DOE Building America multifamily study, demand and temperature controls cut pump run time to 14 minutes or less per day, with estimated annual cost savings of 8%, 1% and 14% for the control methods tested. Results in a single home will differ.'),
   UL('Prefer push-button, motion or other demand controls over constant running.', 'Insulate the hot and return lines.'),
  ], faq_add=[
   Q('Do continuous recirculation pumps save energy?', 'Energy Star warns continuous systems can use more energy than they save; demand controls do better.')],
  sources_add=['ENERGY STAR — Demand hot water recirculating systems', 'US DOE Building America — Control retrofits for multifamily DHW recirculation (OSTI 1358069)']),

 'sep-permits-diy.dc.html': dict(blocks=[
   H('Examples of homeowner-install rules'),
   TB(['Place', 'Rule (as published)'], [
      ['Clallam County, WA', 'Homeowners may install conventional gravity systems; an extra $145 in permit fees covers added inspections'],
      ['Skagit County, WA', 'Gravity-only systems may be eligible for homeowner install; inspection before backfill'],
      ['St. Louis County, MN', 'Owner may install for their own dwelling with a permit and a pre-construction inspection']]),
   P('Across these rules, the health department inspects before cover goes on, and the design must be followed. Washington’s rule says no changes to an approved design without the designer’s and health officer’s authorization.'),
   CO('warn', 'Safety:', 'trenches can collapse. Never work alone in an excavation, and leave tank setting and any electrical work to licensed professionals.'),
  ], faq_add=[
   Q('Can I install my own septic system?', 'Some counties allow it for simple gravity systems with permits and inspections; many do not. Ask your health department first.')],
  sources_add=['Clallam County — Homeowner installer guidance (2023)', 'Skagit County — Septic permits', 'St. Louis County, MN — Homeowner installation', 'Washington WAC 246-272A-0250']),
}
