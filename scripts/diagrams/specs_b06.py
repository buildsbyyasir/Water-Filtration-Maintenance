"""Batch 6 diagrams: the last topic diagrams and the 50 state well-testing flows."""
import glob, json, math, os
from reg import diagram, SLOTS, ROOT
from lib import C, PAD, INNER, W, TONES, rect, circle, text, tblock, arrow, polyarrow, badge, mark, leader, tw
from art import ground, tank_v, septic, house, pipe_h, pipe_v, callouts, water, drops, gauge, toilet, faucet
from specs_b02 import two_panel
from specs_b03 import sep_system
from specs_b04 import ro_fig


@diagram('positive-bacteria-test-action-plan', 'Positive bacteria test: what to do')
def _(d):
    d.steps([('Stop drinking the water', 'Use bottled or boiled water — immediately if E. coli is present.'), ('Call your health department', 'They advise on next steps and retesting.'),
             ('Find the pathway', 'Damaged cap, cracked casing, poor grading, flooding, nearby septic or livestock, recent well work.'), ('Fix the cause', 'A licensed well contractor repairs the well.'),
             ('Shock chlorinate', 'Following the official procedure.'), ('Flush the chlorine out', 'Away from septic systems and sensitive areas.'), ('Retest at a certified lab', 'Repeat until two clean results; then test yearly.')])


@diagram('mcl-mclg-smcl-health-advisory-compared', 'MCLG, MCL, SMCL and other terms')
def _(d):
    d.table(['Term', 'Meaning', 'Enforceable?'], [['MCLG', 'Health goal with a margin of safety', 'no'], ['MCL', 'Maximum Contaminant Level', 'Yes (public water)'],
                                                 ['Treatment technique / action level', 'Required actions when exceeded (lead, copper)', 'Yes (public water)'], ['MRDL', 'Maximum residual disinfectant level', 'Yes (public water)'],
                                                 ['SMCL', 'Secondary guideline for taste, odor and staining', 'no'], ['Health advisory', 'Non-regulatory guidance level', 'no']], [1.1, 1.6, 0.9])
    d.note('None of these limits apply by law to private wells; they are still the best yardstick for your test results.', 'sky', 'i')


@diagram('two-wire-vs-three-wire-well-pump-wiring', '2-wire vs 3-wire well pumps')
def _(d):
    def setup(three):
        def draw(x, y, w):
            x += 34 if three else 118
            o = rect(x + 20, y + 10, 80, 50, '#E2E8F0', C['ink'], 2, 6) + text(x + 60, y + 40, 'Switch', 13, 700, C['ink'], 'middle')
            if three:
                o += rect(x + 140, y + 10, 90, 60, '#334155', C['ink'], 2, 6) + text(x + 185, y + 45, 'Control box', 12, 700, '#fff', 'middle')
                o += f'<path d="M{x+100} {y+35} H{x+140}" stroke="{C["ink"]}" stroke-width="3"/>'
                cols = (C['ink'], C['red'], '#EAB308', C['green'])
                for k, col in enumerate(cols):
                    o += f'<path d="M{x+170+k*10} {y+70} V{y+250}" stroke="{col}" stroke-width="4"/>'
            else:
                for k, col in enumerate((C['ink'], C['ink'], C['green'])):
                    o += f'<path d="M{x+50+k*12} {y+60} V{y+250}" stroke="{col}" stroke-width="4"/>'
            o += rect(x + (150 if three else 35) , y + 250, 60, 50, C['accent'], C['ink'], 2, 6)
            lab = 'Start parts in a control box above ground; three wires plus ground' if three else 'Start parts inside the motor; two wires plus ground'
            b, _ = tblock(x - (34 if three else 118) + 12, y + 312, lab, w - 24, 14, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 380, [('2-wire', setup(False)), ('3-wire', setup(True))])
    d.note('Tell them apart from the pump label or records, or by a control box labeled with horsepower and voltage. Do not open live boxes.', 'red', '!')


@diagram('disposal-and-softener-discharge-to-septic', 'Garbage disposals, softeners and septic tanks')
def _(d):
    d.figure(340, lambda x, y: sep_system(x, y, [(60, 70), (110, 110)]))
    d.cards([dict(title='1  Garbage disposal', items=['Adds solids and grease to the tank', 'Shortens pumping intervals', 'Composting scraps is a septic-friendly alternative'], tone='amber'),
             dict(title='2  Softener regeneration', items=['Adds a volume of water at regeneration time', 'Demand-initiated valves cut water and salt', 'Some counties restrict discharge — check'], tone='sky')])


@diagram('uv-lamp-and-quartz-sleeve-replacement', 'Replacing a UV lamp and quartz sleeve')
def _(d):
    d.steps([('Turn off the power and let the lamp cool', ''), ('Close the valves and relieve pressure', 'Use the bypass if you have one.'), ('Remove the lamp from the sleeve', 'Handle by the ends; do not touch the glass.'),
             ('Remove, clean or replace the quartz sleeve', 'Replace O-rings as the manual says.'), ('Reassemble, restore water, then power', 'Check for leaks; reset the lamp timer.'),
             ('Disinfect the plumbing and retest if required', 'After any opening of the system on a well.')])
    d.note('Lamps are typically replaced yearly; mercury lamps must be recycled as the maker directs.', 'sky', 'i')


@diagram('abandoned-well-contamination-pathway-and-plug', 'Why abandoned wells must be plugged')
def _(d):
    def well(plugged):
        def draw(x, y, w):
            o, h = ground(x + 10, y + 20, w - 20, [('', 120, 'url(#soil)'), ('', 140, 'url(#aquifer)')])
            o += rect(x + w / 2 - 20, y, 40, 250, '#E2E8F0' if not plugged else '#94A3B8', C['ink'], 2, 3)
            if plugged:
                o += f'<rect x="{x+w/2-17}" y="{y+5}" width="34" height="242" fill="url(#hatch)"/>'
                lab = 'Filled with approved sealing material by a licensed contractor'
            else:
                for k in range(3):
                    o += arrow(x + w / 2 - 70 + k * 15, y + 10, x + w / 2 - 5, y + 30 + k * 60, C['accent'], 3)
                lab = 'Runoff and contaminants flow straight down to the aquifer'
            b, _ = tblock(x + 12, y + 280, lab, w - 24, 14, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 365, [('Open, unused well', well(False)), ('Properly plugged', well(True))])
    d.steps([('Remove the pump and debris', ''), ('Fill with approved sealing materials', ''), ('File a decommissioning record with the state', '')], arrows=False, tone='gray')


@diagram('sand-entering-well-causes', 'Why sand gets into well water')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 20, INNER, [('', 120, 'url(#soil)'), ('', 220, 'url(#sand)')])
        wx = x + 250
        o += rect(wx - 22, y, 44, 340, '#E2E8F0', C['ink'], 2, 3) + rect(wx - 22, y + 230, 44, 110, 'url(#hatch)', C['ink'], 2, 3)
        o += rect(wx - 10, y + 300, 20, 36, C['accent'], C['ink'], 2, 3)
        for n, (px, py) in enumerate(((wx + 40, y + 260), (wx + 40, y + 318), (wx - 40, y + 120))):
            o += badge(px, py, n + 1, C['red'])
        return o
    d.figure(350, draw)
    d.steps([('Worn or wrong-size well screen', ''), ('Pump set too low or pumping too hard', 'Pulls sand in from around the screen.'), ('Cracked or separated casing', '')], arrows=False, tone='red')
    d.table(['Fix', 'Notes'], [['Spin-down sediment screen', 'Flushable; catches sand before other equipment'], ['Centrifugal sand separator', 'Spins out heavy sand; for larger amounts'],
                               ['Reduce pump flow or reposition the pump', 'Professional job'], ['Screen or casing repair', 'Professional job']], [1.1, 1.3])


@diagram('well-shock-chlorination-process', 'Shock chlorination: the process')
def _(d):
    d.steps([('Identify and fix the contamination pathway', ''), ('Bypass or protect treatment equipment', 'As directed by the manual or your health department.'),
             ('Introduce and circulate the chlorine solution', 'Per the official procedure.'), ('Allow the required contact time', ''), ('Flush thoroughly', 'Away from septic systems and sensitive areas.'),
             ('Retest at a certified lab', '')])
    d.note('Use unscented bleach or products made for wells. Never mix chlorine with acids or ammonia; work with ventilation and eye protection.', 'red', '!')


@diagram('filter-housing-leak-points', 'Where filter housings leak')
def _(d):
    def draw(x, y):
        o = rect(x + 180, y, 260, 60, '#94A3B8', C['ink'], 3, 10) + pipe_h(x + 80, y + 30, 100, 18) + pipe_h(x + 440, y + 30, 100, 18)
        o += f'<ellipse cx="{x+310}" cy="{y+80}" rx="90" ry="12" fill="none" stroke="{C["ink"]}" stroke-width="8"/>'
        o += rect(x + 230, y + 100, 160, 240, C['skyl'], '#0369A1', 3, 16)
        for n, (px, py) in enumerate(((x + 150, y + 30), (x + 410, y + 80), (x + 310, y + 114), (x + 390, y + 260))):
            o += badge(px, py, n + 1, C['red'])
        return o
    d.figure(350, draw)
    d.steps([('Threaded port connections', 'Tape or sealant missing or over-tightened.'), ('O-ring', 'Twisted, dry, nicked or missing — the most common cause.'),
             ('Housing threads', 'Cross-threaded or not tightened as the manual says.'), ('Cracked sump', 'From freezing, pressure spikes or age — replace it.')], arrows=False, tone='red')


@diagram('septic-system-freeze-points', 'Where septic systems freeze')
def _(d):
    def draw(x, y):
        o = sep_system(x, y)
        o += f'<line x1="{x}" y1="{y+175}" x2="{x+INNER}" y2="{y+175}" stroke="#0369A1" stroke-width="3" stroke-dasharray="9 6"/>' + text(x + 10, y + 170, 'Frost line', 15, 700, '#0369A1')
        for px, py in ((x + 150, y + 140), (x + 480, y + 150), (x + 650, y + 140)):
            o += text(px, py, '❄', 22, 700, '#0369A1', 'middle')
        return o
    d.figure(340, draw)
    d.cards([dict(title='Prevent', items=['Longer grass and mulch over the system', 'Keep vehicles and snowmobiles off', 'Fix trickling fixtures', 'Regular use if the home is vacant'], tone='sky'),
             dict(title='If it freezes', items=['Limit water use', 'Call a septic professional', 'No antifreeze, salt or chemicals', 'No fires or open flames'], tone='red')])


@diagram('bad-water-taste-causes-map', 'What your water\'s taste points to')
def _(d):
    d.table(['Taste', 'Common sources', 'Test for'], [['Metallic', 'Iron, manganese, copper from corrosion, low pH', 'Iron, manganese, copper, pH'], ['Salty', 'Chloride or sodium, softener rinse problems, high TDS', 'Chloride, sodium, TDS'],
                                                     ['Chlorine / bleach', 'Utility disinfection', 'Usually none — check the CCR'], ['Earthy / musty', 'Algae-related compounds, stagnant lines', 'Ask the utility; flush lines'],
                                                     ['Bitter or soapy', 'High alkalinity or TDS', 'pH, alkalinity, TDS']], [0.8, 1.5, 1.1])


@diagram('drain-field-landscaping-zones', 'Landscaping over a drain field')
def _(d):
    def draw(x, y):
        o = rect(x, y, INNER, 300, '#ECFCCB', None, 0, 10)
        o += rect(x + 200, y + 70, 340, 160, '#D9F99D', C['green'], 3, 10) + text(x + 370, y + 60, 'Drain field: grass and shallow-rooted plants', 15, 700, '#15803D', 'middle')
        for k in range(3):
            o += f'<path d="M{x+200} {y+100+k*45} H{x+540}" stroke="#65A30D" stroke-width="2" stroke-dasharray="6 5"/>'
        o += f'<rect x="{x+140}" y="{y+20}" width="460" height="260" fill="none" stroke="{C["accent"]}" stroke-width="3" stroke-dasharray="10 6" rx="14"/>'
        o += text(x + 370, y + 296, 'Keep trees and big shrubs outside a buffer — check local guidance', 14, 700, '#B45309', 'middle')
        for tx in (x + 50, x + 680):
            o += circle(tx, y + 120, 34, '#15803D') + rect(tx - 5, y + 150, 10, 30, '#78350F', None, 0, 2)
        return o
    d.figure(310, draw)
    d.table(['Good choices', 'Avoid'], [['Lawn grasses', 'Trees and large shrubs with aggressive roots'], ['Shallow-rooted perennials and groundcovers', 'Vegetable gardens'],
                                        ['Native grasses', 'Plants needing heavy watering'], ['', 'Raised beds, patios, sheds, parking']], [1, 1])


@diagram('septic-tank-material-failure-modes', 'How septic tank materials fail')
def _(d):
    d.table(['', 'Concrete', 'Polyethylene', 'Fiberglass'], [['Weight', 'Very heavy', 'Light', 'Light'], ['Corrosion', 'Can deteriorate from gases', 'Resistant', 'Resistant'],
                                                             ['Buoyancy risk', 'Low', 'Higher — needs anchoring', 'Higher — needs anchoring'], ['Typical failure', 'Cracks, corroded baffles and lids', 'Deforms if backfilled poorly; floats if not anchored', 'Cracks if bedded poorly; floats if not anchored']], [0.9, 1, 1.1, 1.1], size=16)
    d.note('More important than material: state approval, correct bedding and anchoring, watertightness testing where required, and secure risers and lids.', 'sky', 'i')


@diagram('pressure-tank-waterlogged-short-cycling', 'Healthy vs waterlogged pressure tank')
def _(d):
    def t(bad):
        def draw(x, y, w):
            o = tank_v(x + w / 2 - 55, y + 10, 110, 220, [(0.92 if bad else 0.4, C['water'])], '#F1F5F9')
            gx, gy = x + 20, y + 250
            pts = ' '.join(f'{gx + k * (18 if bad else 60)},{gy + (0 if k % 2 else 40)}' for k in range(14 if bad else 5))
            o += f'<polyline points="{pts}" fill="none" stroke="{C["red"] if bad else C["sky"]}" stroke-width="3"/>'
            lab = 'Little or no air: the pump starts and stops within seconds' if bad else 'Air cushion: long, steady pump cycles'
            b, _ = tblock(x + 12, y + 302, lab, w - 24, 14, 600, C['navy'])
            return o + b
        return draw
    two_panel(d, 370, [('Healthy', t(False)), ('Waterlogged', t(True))])
    d.note('Check pre-charge with the pump breaker off and the tank drained. Water at the air valve means a failed bladder or diaphragm — replace the tank.', 'amber', '!')


@diagram('ro-certification-lookup-steps', 'Checking an RO system\'s certification')
def _(d):
    d.steps([('Find the exact model number', 'On the unit, box or manual.'), ('Open the certifier\'s own listing', 'NSF, WQA or IAPMO R&T.'), ('Check each contaminant listed', '"Tested to" a standard is not "certified to" it.'),
             ('Compare capacity and production', 'Listed figures vs marketing figures.')])


@diagram('specialty-media-contaminant-matching', 'Specialty media and what they treat')
def _(d):
    d.table(['Problem', 'Media often used', 'Watch for'], [['Arsenic', 'Iron-based adsorbents, activated alumina', 'Arsenic III needs oxidizing first; pH'], ['Fluoride', 'Activated alumina, bone char', 'pH; capacity'],
                                                          ['Nitrate', 'Nitrate-selective anion resin', 'Sulfate competition; regeneration'], ['Tannins', 'Anion resin for organics', 'Hardness and iron upstream'],
                                                          ['Low pH', 'Calcite / magnesium oxide', 'Adds hardness; media top-ups']], [0.8, 1.3, 1.3])
    d.note('Confirm the right media and sizing with a full lab test and the media maker\'s limits.', 'sky', 'i')


@diagram('septic-slow-drains-one-vs-all', 'One slow drain or the whole house?')
def _(d):
    d.table(['What you notice', 'Likely area'], [['One sink or toilet slow', 'Clog in that fixture\'s drain'], ['Several fixtures slow, gurgling', 'Main line, tank outlet or effluent filter'],
                                                 ['Slow drains plus wet or lush ground over the field', 'Drain field stress or failure']], [1.3, 1.2])
    d.figure(340, lambda x, y: sep_system(x, y, [(60, 70), (150, 140), (373, 230), (650, 175)]))


@diagram('septic-warning-signs-house-and-yard', 'Septic warning signs')
def _(d):
    d.cards([dict(title='Inside the house', items=['Gurgling drains', 'Slow drains in several fixtures', 'Backups in the lowest drains', 'Alarm sounding (pump systems)'], tone='red'),
             dict(title='In the yard', items=['Odors near the tank or field', 'Soggy, green strips over the field', 'Standing water or effluent', 'Sinking ground over the tank'], tone='amber')])
    d.note('What usually helps: an inspection with sludge and scum depths, pumping when due, cleaning the effluent filter, cutting water use and diverting roof water away from the field.', 'sky', 'i')


@diagram('water-sample-collection-steps', 'How to collect a water sample')
def _(d):
    d.cards([dict(title='1  Use the lab\'s bottle', text='Sterile for bacteria; do not rinse it or touch inside the cap.', tone='gray'), dict(title='2  Pick the right tap', text='Usually cold, before any treatment, unless testing the treatment.', tone='gray'),
             dict(title='3  Remove the aerator', text='Clean the faucet tip if the lab says so.', tone='gray'), dict(title='4  Run or don\'t run the water', text='Bacteria: run as directed. Lead: first draw after the set standing time.', tone='gray'),
             dict(title='5  Fill to the line', text='Do not overfill bottles with preservative.', tone='gray'), dict(title='6  Cap and label', text='Date, time and tap.', tone='gray'),
             dict(title='7  Fill in the form', text='Complete chain-of-custody.', tone='gray'), dict(title='8  Chill and deliver', text='Within the lab\'s holding time.', tone='green')])


@diagram('slow-ro-output-check-sequence', 'Slow RO water: checks in order')
def _(d):
    d.figure(350, lambda x, y: ro_fig(x, y) + ''.join(badge(px, py, n + 1, C['accent']) for n, (px, py) in enumerate(((x + 175, y + 226), (x + 400, y + 112), (x + 686, y + 48), (x + 604, y + 256)))))
    d.steps([('Check filter and membrane change dates', 'Clogged pre-filters starve the membrane.'), ('Check flow from the membrane', 'Close the tank valve, open the RO faucet and watch the trickle.'),
             ('Measure feed and product TDS', ''), ('Check tank air pressure with the tank empty', 'Compare with the manual.')], arrows=False)


@diagram('water-test-report-annotated', 'How to read a water test report')
def _(d):
    d.table(['Analyte', 'Result', 'Units', 'Limit', 'MDL / RL', 'Flag'], [['Substance measured', 'Level found, or ND / "<"', 'mg/L, µg/L, CFU…', 'EPA or state reference', 'Lowest level reported', 'Notes on the sample']], [1, 1, 0.9, 1, 0.9, 0.9], size=14)
    d.table(['Unit', 'Meaning'], [['mg/L = ppm', 'Milligrams per liter'], ['µg/L = ppb', 'Micrograms per liter (1,000 µg/L = 1 mg/L)'], ['gpg', 'Grains per gallon (hardness)'], ['NTU', 'Turbidity'],
                                  ['CFU/100 mL or P/A', 'Bacteria count or presence/absence'], ['pCi/L', 'Radioactivity']], [0.8, 1.6])


@diagram('pressure-tank-precharge-check-steps', 'Checking pressure tank pre-charge')
def _(d):
    d.steps([('Switch off the pump breaker', ''), ('Open a tap until the gauge reads zero', ''), ('Check the air valve with a tire gauge', ''), ('Adjust to the manual\'s setting', 'Commonly about 2 psi below cut-in.'),
             ('Close the tap, restore power, watch a full cycle', '')])
    d.note('Water from the air valve means the bladder or diaphragm has failed.', 'amber', '!')


@diagram('water-treatment-freeze-protection-options', 'Protecting water treatment from freezing')
def _(d):
    d.cards([dict(title='Indoors where possible', text='Conditioned space is the best protection.', tone='sky'), dict(title='Insulated enclosure', text='With an approved heat source.', tone='sky'),
             dict(title='Insulate the pipes', text='To and from the equipment.', tone='sky'), dict(title='Vacant or seasonal homes', text='Bypass and drain filters and softeners per the manual; disinfect and retest UV systems on return.', tone='amber')])
    d.note('Never use heat guns or open flames on plastic housings; replace cracked housings before restoring pressure.', 'red', '!')


@diagram('used-cartridge-color-diagnosis', 'What a used filter cartridge tells you')
def _(d):
    def draw(x, y):
        cols = [('#D6BC7A', 'Sand, grit'), ('#C2410C', 'Orange or brown'), ('#1F2937', 'Black'), ('#84CC16', 'Slime'), ('#F5F5F4', 'White, gritty')]
        o = ''
        for i, (c, lab) in enumerate(cols):
            bx = x + i * 148
            o += rect(bx + 30, y, 80, 160, c, C['ink'], 2, 14) + text(bx + 70, y + 186, lab, 14, 700, C['navy'], 'middle')
        return o
    d.figure(200, draw)
    d.table(['What you see', 'Likely cause', 'Typical fix'], [['Sand, grit', 'Sediment from the well', 'Spin-down screen ahead of the cartridge'], ['Orange or brown coating', 'Iron oxidizing in the filter', 'Iron treatment before fine filtration'],
                                                               ['Black coating', 'Manganese', 'Test; oxidation treatment'], ['Slime', 'Iron or sulfur bacteria', 'Professional disinfection; retest'], ['White, gritty', 'Scale (hardness)', 'Softening or scale control']], [1, 1.1, 1.3])


@diagram('pressure-reducing-valve-cutaway', 'How a pressure-reducing valve works')
def _(d):
    def draw(x, y):
        o = pipe_h(x, y + 200, INNER, 30)
        o += rect(x + 260, y + 160, 200, 80, '#D6D3D1', C['ink'], 3, 10) + rect(x + 320, y + 40, 80, 120, '#E7E5E4', C['ink'], 3, 8)
        for k in range(6):
            o += f'<path d="M{x+330} {y+60+k*14} h60" stroke="{C["muted"]}" stroke-width="3"/>'
        o += rect(x + 350, y + 10, 20, 34, '#94A3B8', C['ink'], 2, 3)
        o += f'<path d="M{x+300} {y+160} H{x+420}" stroke="{C["purple"]}" stroke-width="5"/>'
        o += gauge(x + 120, y + 90, 60, [0, 100], 90, 0, 150) + gauge(x + INNER - 120, y + 90, 60, [0, 100], 60, 0, 150)
        o += text(x + 120, y + 180, 'Street side: higher', 14, 700, C['red'], 'middle') + text(x + INNER - 120, y + 180, 'House side: set lower', 14, 700, C['green'], 'middle')
        o += callouts([(x + 360, y + 20, 'Adjusting screw'), (x + 360, y + 100, 'Spring'), (x + 360, y + 160, 'Diaphragm and valve seat')], x + 470, INNER - 470, 14, y + 250, 6)
        return o
    d.figure(320, draw)
    d.note('Static pressure above 80 psi generally calls for a PRV under plumbing codes. A PRV makes a closed system, so the water heater needs thermal-expansion control.', 'sky', 'i')


@diagram('frost-free-sillcock-cutaway', 'Why a frost-free faucet does not freeze')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y}" width="{INNER*0.42:.0f}" height="250" fill="#FFF4E0"/><rect x="{x+INNER*0.58:.0f}" y="{y}" width="{INNER*0.42:.0f}" height="250" fill="#E3F1FB"/>'
        o += text(x + 16, y + 28, 'Warm inside', 17, 700, '#B45309') + text(x + INNER - 16, y + 28, 'Freezing outside', 17, 700, '#0369A1', 'end')
        wx = x + INNER * 0.42
        o += rect(wx, y, 22, 250, '#F5F5F4', C['ink'], 1.6, 0) + f'<rect x="{wx+22}" y="{y}" width="74" height="250" fill="#F6D7DE"/>'
        o += ''.join(f'<path d="M{wx+24} {y+k*22+6} q17 14 35 0 t35 0" stroke="#E3AEB9" stroke-width="3" fill="none"/>' for k in range(11))
        o += rect(wx + 96, y, 22, 250, '#D6BC7A', C['ink'], 1.6, 0)
        o += f'<g transform="rotate(3 {x+300} {y+120})">' + pipe_h(x + 130, y + 120, 440, 26, '#E8A33D') + rect(x + 96, y + 100, 44, 40, '#94A3B8', C['ink'], 2, 5) + '</g>'
        o += pipe_v(x + 116, y + 136, 114, 22, '#E8A33D')
        o += rect(x + 562, y + 104, 54, 50, '#E8A33D', C['ink'], 2, 8) + rect(x + 574, y + 152, 30, 34, '#E8A33D', C['ink'], 2, 4)
        o += rect(x + 572, y + 78, 34, 28, '#16A34A', C['ink'], 2, 5)
        o += rect(x + 614, y + 122, 22, 14, '#94A3B8', C['ink'], 1.6, 3) + rect(x + 634, y + 98, 14, 62, '#DC2626', C['ink'], 1.8, 7)
        o += drops(x + 589, y + 206, 2)
        o += leader(x + 118, y + 112, x + 70, y + 66) + text(x + 16, y + 60, 'Valve seat', 16, 700, C['navy'])
        o += leader(x + 590, y + 84, x + 640, y + 58) + text(x + 644, y + 62, 'Vacuum', 16, 700, C['navy']) + text(x + 644, y + 81, 'breaker', 16, 700, C['navy'])
        o += text(x + INNER / 2, y + 278, 'The tube slopes down to the outside, so it drains after every use', 17, 700, C['teal'], 'middle')
        return o
    d.figure(290, draw)
    d.note('Remove the hose before freezing weather: a hose left on traps water in the body and can split it inside the wall.', 'red', '!')


@diagram('whole-house-filter-system-layout', 'Whole-house filter system layout')
def _(d):
    d.chain([('Main shutoff', ''), ('Pressure gauge', 'Before the filters'), ('Sediment / spin-down filter', ''), ('Carbon or other media', 'As your test requires'), ('Pressure gauge', 'After: the drop shows when to change'), ('House', '')],
            side=[(2, 'Bypass loop with valves for servicing')])
    d.table(['Problem', 'Typical whole-house approach'], [['Sediment, sand', 'Sediment / spin-down filter'], ['Chlorine or chloramine taste', 'Activated or catalytic carbon tank'],
                                                          ['Iron, manganese, sulfur', 'Oxidizing filter'], ['Hardness', 'Ion-exchange softener'], ['Bacteria (well)', 'Fix the source, then NSF/ANSI 55 Class A UV']], [1, 1.4])


@diagram('asbestos-cement-pipe-fiber-release', 'Asbestos-cement pipe and fibers in water')
def _(d):
    def draw(x, y):
        o = rect(x + 40, y + 40, 500, 120, '#D6D3D1', C['ink'], 3, 60) + rect(x + 60, y + 60, 460, 80, '#F0F9FF', None, 0, 40)
        for k in range(14):
            px, py = x + 90 + k * 30, y + 70 + (k % 3) * 22
            o += f'<path d="M{px} {py} l14 6" stroke="{C["muted"]}" stroke-width="3" stroke-linecap="round"/>'
        o += arrow(x + 80, y + 100, x + 500, y + 100, C['sky'], 3)
        o += text(x + 290, y + 190, 'Aging asbestos-cement mains can shed fibers into water', 15, 700, C['navy'], 'middle')
        return o
    d.figure(200, draw)
    d.note('EPA\'s limit is 7 million fibers per liter (fibers longer than 10 µm). City water: check your CCR. Private wells: use a certified lab.', 'sky', 'i')


@diagram('cryptosporidium-barriers-at-home', 'Barriers against Cryptosporidium at home')
def _(d):
    d.table(['Barrier', 'Works against Crypto?'], [['Rolling boil 1 minute (3 minutes above 6,500 ft)', 'yes'], ['Filter: absolute 1 micron or smaller, or NSF/ANSI 53/58 cyst reduction', 'yes'],
                                                   ['Reverse osmosis', 'yes'], ['UV disinfection', 'yes'], ['Chlorine or bleach', 'no']], [2.2, 1])
    d.note('CDC advises people with weakened immune systems to talk with their doctor about extra precautions with tap water.', 'sky', 'i')


@diagram('sulfate-vs-hydrogen-sulfide', 'Sulfate vs hydrogen sulfide')
def _(d):
    d.cards([dict(title='Sulfate (SO₄²⁻)', items=['No smell', 'Bitter taste; laxative effect at high levels', 'EPA secondary standard 250 mg/L; advisory 500 mg/L', 'From gypsum, pyrite, mine drainage'], tone='sky'),
             dict(title='Hydrogen sulfide (H₂S)', items=['Rotten-egg smell', 'Tarnishes silver, corrodes metal', 'A gas — test on site or with special bottles', 'From sulfur bacteria and low-oxygen groundwater'], tone='amber')])
    d.note('Sulfate-reducing bacteria can turn sulfate into hydrogen sulfide, which is why the two often go together — for example in water heaters.', 'sky', 'i')


@diagram('legionella-growth-zones-home-plumbing', 'Where Legionella can grow at home')
def _(d):
    d.cards([dict(title='Water heater set low or full of sediment', tone='red'), dict(title='Pipes to rarely used bathrooms', tone='red'),
             dict(title='Showerheads and aerators with biofilm', tone='amber'), dict(title='Hot tubs and whirlpool baths', tone='amber')])
    d.scale([('Grows best (CDC)', '77–113 °F', '#FECACA'), ('Hot water storage that limits growth', '≥ 140 °F', '#DCFCE7')], 'Store water hot and deliver it with anti-scald protection; people are exposed by breathing mist, not normal drinking.')


@diagram('radium-removal-softener-and-ro', 'Removing radium: softener or RO')
def _(d):
    d.cards([dict(title='Water softener (whole house)', text='Radium is held by the resin like hardness and goes to the drain during regeneration. Ask about local rules for that discharge.', tone='teal'),
             dict(title='Reverse osmosis (drinking tap)', text='The membrane rejects radium for drinking and cooking water.', tone='sky')])
    d.table(['Radionuclide', 'EPA MCL'], [['Radium-226 + radium-228', '5 pCi/L'], ['Gross alpha', '15 pCi/L'], ['Uranium', '30 µg/L']], [1.5, 1])


@diagram('chromium-3-vs-chromium-6', 'Chromium-3 vs chromium-6')
def _(d):
    d.cards([dict(title='Chromium-3 (trivalent)', items=['Common in nature and food', 'Counted in EPA\'s total chromium limit'], tone='sky'),
             dict(title='Chromium-6 (hexavalent)', items=['From industry and some natural deposits', 'California MCL 10 µg/L'], tone='red')])
    d.table(['Treatment', 'Reduces chromium-6?'], [['Reverse osmosis (check listing)', 'yes'], ['Strong-base anion exchange', 'yes'], ['Most carbon-only pitchers', 'no']], [1.5, 1])
    d.note('EPA\'s total chromium MCL is 0.1 mg/L (100 µg/L). Ask the lab for a chromium-6 test specifically.', 'sky', 'i')


@diagram('pesticide-paths-to-private-wells', 'How pesticides reach a private well')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 100, INNER, [('', 140, 'url(#soil)'), ('', 120, 'url(#aquifer)')])
        o += rect(x + 30, y + 50, 260, 50, '#D9F99D', C['ink'], 2, 6) + text(x + 160, y + 82, 'Treated field or lawn', 15, 700, C['ink'], 'middle')
        o += arrow(x + 160, y + 105, x + 200, y + 280, C['accent'], 3) + arrow(x + 294, y + 84, x + 486, y + 90, C['accent'], 3)
        o += pipe_v(x + 520, y + 30, 330, 16) + rect(x + 500, y + 20, 40, 14, '#475569', C['ink'], 2, 3) + text(x + 520, y + 14, 'Well', 14, 700, C['navy'], 'middle')
        o += text(x + 398, y + 70, 'Runoff to the wellhead', 15, 700, '#B45309', 'middle') + text(x + 210, y + 200, 'Leaching', 14, 700, '#B45309')
        o += rect(x + 580, y + 18, 156, 74, '#F8FAFC', C['ink'], 2, 8) + text(x + 658, y + 42, 'Mixing tank:', 14, 700, C['ink'], 'middle') + text(x + 658, y + 61, 'use a backflow', 14, 600, C['ink'], 'middle') + text(x + 658, y + 80, 'preventer', 14, 600, C['ink'], 'middle')
        return o
    d.figure(370, draw)
    d.note('Mix and store pesticides well away from the wellhead, and never let a filling hose sit in the tank.', 'amber', '!')


@diagram('fuel-and-solvent-plume-to-well', 'How a fuel or solvent plume reaches a well')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 40, INNER, [('', 140, 'url(#soil)'), ('', 180, 'url(#aquifer)')])
        o += rect(x + 60, y + 80, 120, 60, '#94A3B8', C['ink'], 2, 30) + text(x + 120, y + 70, 'Leaking tank', 14, 700, C['ink'], 'middle')
        o += f'<ellipse cx="{x+330}" cy="{y+240}" rx="240" ry="60" fill="#A855F7" opacity=".3"/><ellipse cx="{x+260}" cy="{y+230}" rx="140" ry="40" fill="#A855F7" opacity=".35"/>'
        o += f'<line x1="{x}" y1="{y+180}" x2="{x+INNER}" y2="{y+180}" stroke="#0369A1" stroke-width="3" stroke-dasharray="8 6"/>' + text(x + INNER - 10, y + 172, 'Water table', 14, 700, '#0369A1', 'end')
        o += arrow(x + 300, y + 300, x + 560, y + 300, '#0369A1', 3) + text(x + 430, y + 330, 'Groundwater flow', 14, 700, '#0369A1', 'middle')
        o += pipe_v(x + 620, y + 20, 340, 16) + text(x + 620, y + 14, 'Well', 14, 700, C['navy'], 'middle')
        return o
    d.figure(370, draw)
    d.note('Volatile organic compounds need their own lab test (EPA methods for VOCs). Benzene, TCE and PCE each have an MCL of 0.005 mg/L.', 'sky', 'i')


@diagram('softener-sodium-added-by-hardness', 'Sodium added by a water softener')
def _(d):
    d.formula([('Hardness removed', 'gpg'), '×', ('7.5–8', 'mg/L sodium per gpg (approx.)'), '=', ('Sodium added', 'mg/L')])
    d.table(['Reference', 'Level'], [['EPA advisory for people on 500 mg/day sodium diets', '20 mg/L'], ['EPA taste advisory', '30–60 mg/L'], ['Chloride — EPA secondary standard', '250 mg/L']], [1.8, 0.8])
    d.note('On a sodium-restricted diet? Use potassium chloride, or drink RO water, and ask your doctor.', 'sky', 'i')


@diagram('heavy-metals-treatment-matrix', 'Heavy metals: what treatment typically works')
def _(d):
    d.table(['Metal', 'EPA MCL', 'Reverse osmosis', 'Ion exchange', 'Distillation'], [['Mercury (inorganic)', '0.002 mg/L', 'yes', 'some', 'yes'], ['Cadmium', '0.005 mg/L', 'yes', 'yes', 'yes'],
                                                                                    ['Barium', '2 mg/L', 'yes', 'yes', 'yes'], ['Selenium', '0.05 mg/L', 'yes', 'some', 'yes'], ['Antimony', '0.006 mg/L', 'yes', 'some', 'yes']], [1.3, 1, 1, 1, 1], size=16)
    d.note('Typical performance only — confirm that the exact model is certified for the metal in your test.', 'amber', '!')


@diagram('copper-pipe-corrosion-low-ph', 'How low pH corrodes copper pipe')
def _(d):
    def draw(x, y):
        o = circle(x + 160, y + 140, 110, '#F0F9FF', '#B45309', 18)
        for a in (0.3, 1.2, 2.2, 3.4, 4.6, 5.5):
            o += circle(x + 160 + 100 * math.cos(a), y + 140 + 100 * math.sin(a), 8, '#0EA5E9')
            o += arrow(x + 160 + 88 * math.cos(a), y + 140 + 88 * math.sin(a), x + 160 + 50 * math.cos(a), y + 140 + 50 * math.sin(a), '#14B8A6', 2)
        o += text(x + 160, y + 146, 'Cu²⁺ into water', 15, 700, '#0F766E', 'middle')
        b, _ = tblock(x + 330, y + 30, 'Acidic or aggressive water dissolves copper from the pipe wall and can cause pinholes.', INNER - 330, 16, 600, C['navy'])
        b2, _ = tblock(x + 330, y + 120, 'Signs: blue-green stains, metallic taste in morning water, pinhole leaks.', INNER - 330, 16, 400, C['muted'])
        return o + b + b2
    d.figure(270, draw)
    d.note('EPA action level for copper is 1.3 mg/L; secondary standard 1.0 mg/L. Raising pH with a neutralizer usually helps.', 'sky', 'i')


@diagram('uranium-in-granite-bedrock-wells', 'Uranium in bedrock wells')
def _(d):
    def draw(x, y):
        o, h = ground(x, y + 110, INNER, [('', 90, 'url(#soil)'), ('Granite bedrock', 230, 'url(#rock)')])
        for k in range(4):
            o += f'<path d="M{x+100+k*150} {y+210} l40 60 l-20 50 l50 60" stroke="#0369A1" stroke-width="3" fill="none"/>'
        o += pipe_v(x + 330, y + 80, 340, 16) + house(x + 450, y + 10, 180, 100)
        o += text(x + 352, y + 418, 'Water in rock fractures picks up uranium', 15, 700, '#0369A1')
        return o
    d.figure(430, draw)
    d.note('EPA MCL 30 µg/L. Reverse osmosis or anion exchange can reduce uranium; test with a certified lab.', 'sky', 'i')


@diagram('pfas-parts-per-trillion-scale', 'How small is a part per trillion?')
def _(d):
    d.scale([('Milligrams per liter — iron, nitrate, hardness', '1 ppm = mg/L', '#FEF3C7'), ('Micrograms per liter — lead, arsenic, uranium', '1 ppb = µg/L', '#FED7AA'),
             ('Nanograms per liter — PFAS', '1 ppt = ng/L', '#DDD6FE')], 'Each step is 1,000 times smaller. EPA\'s PFOA and PFOS limits are 4.0 ppt each (2024 rule).')


@diagram('disinfection-byproduct-formation', 'How disinfection byproducts form')
def _(d):
    d.formula([('Natural organic matter', 'leaves, soil in source water'), '+', ('Chlorine', 'disinfectant'), '→', ('Byproducts', 'TTHM and HAA5')])
    d.table(['Byproduct', 'EPA limit'], [['Total trihalomethanes (TTHM)', 'MCL 80 µg/L'], ['Haloacetic acids (HAA5)', 'MCL 60 µg/L'], ['Bromate (ozone byproduct)', 'MCL 10 µg/L'], ['Chlorite (chlorine dioxide byproduct)', 'MCL 1.0 mg/L']], [1.6, 1])
    d.note('Levels rise with time in the pipes and with warm water. Certified carbon filters reduce TTHM at the tap.', 'sky', 'i')


@diagram('choosing-a-water-softener-four-steps', 'Choosing a water softener in four steps')
def _(d):
    d.steps([('Test hardness and iron', 'A lab test or a reliable kit.'), ('Size the grain capacity', 'Hardness × gallons per day × days between regenerations.'),
             ('Choose the type and valve', 'Single or twin tank; demand-initiated valves save salt and water.'), ('Check certification and local rules', 'NSF/ANSI 44; some areas restrict softener discharge.')])


@diagram('filter-cartridge-measurement-guide', 'Measuring a filter cartridge')
def _(d):
    def draw(x, y):
        o = rect(x + 200, y + 40, 120, 300, C['skyl'], '#0369A1', 3, 12) + f'<ellipse cx="{x+260}" cy="{y+40}" rx="60" ry="14" fill="#E0F2FE" stroke="#0369A1" stroke-width="3"/>'
        o += f'<ellipse cx="{x+260}" cy="{y+40}" rx="16" ry="5" fill="#fff" stroke="{C["ink"]}" stroke-width="2"/>'
        o += f'<path d="M{x+170} {y+40} V{y+340}" stroke="{C["red"]}" stroke-width="3"/><path d="M{x+162} {y+40} h16 M{x+162} {y+340} h16" stroke="{C["red"]}" stroke-width="3"/>' + text(x + 160, y + 200, 'Length', 15, 700, C['red'], 'end')
        o += f'<path d="M{x+200} {y+370} H{x+320}" stroke="{C["purple"]}" stroke-width="3"/>' + text(x + 260, y + 392, 'Outside diameter', 15, 700, C['purple'], 'middle')
        o += leader(x + 270, y + 40, x + 380, y + 20) + text(x + 388, y + 26, 'Center hole (core) size', 15, 700, C['navy'])
        b, _ = tblock(x + 380, y + 120, 'End caps: open both ends, flat closed end, or fin / gasket ends — match the housing.', INNER - 380, 15, 600, C['navy'])
        return o + b
    d.figure(400, draw)
    d.table(['Size class', 'Nominal size', 'Typical use'], [['Standard (slim)', '2.5″ × 9.75″', 'Under-sink and RO pre-filters'], ['Slim 20″', '2.5″ × 20″', 'Light-duty whole-house'],
                                                           ['Big 10″', '4.5″ × 10″', 'Whole-house sediment or carbon'], ['Big 20″', '4.5″ × 20″', 'Whole-house, well water']], [1, 1, 1.4])


@diagram('zip-hardness-lookup-to-decision', 'From a ZIP hardness lookup to a decision')
def _(d):
    d.steps([('Look up your ZIP code', 'Nearby monitoring results, not your own tap.'), ('City water? Read your utility\'s CCR', 'It reports the hardness your system delivers.'),
             ('Private well? Test your own water', 'A certified lab or a reliable kit.'), ('Decide with your own number', 'Compare with the hardness classes, then size treatment.')])


# ---- state well-testing flows (from the facts on each state page) ----
def _state_flows():
    for fp in sorted(glob.glob(os.path.join(ROOT, 'source', 'new-pages', 'state_facts', '*.json'))):
        for key, st in json.load(open(fp)).items():
            name = key + '-private-well-testing-steps'
            if name not in SLOTS or not st.get('testing'):
                continue
            label = SLOTS[name]['after'].replace('Private well testing in ', '')

            def fn(d, st=st, label=label):
                d.steps([(t[0], t[1]) for t in st['testing']], tone='sky')
                d.steps([('Test every year', 'For coliform bacteria, nitrate, total dissolved solids and pH (CDC) — more often after floods or well work.')], tone='green', numbered=False)
                srcs = '; '.join(dict.fromkeys(t[2] for t in st['testing']))
                d.note('Sources: ' + srcs + ' (checked Dec 15, 2026).', 'gray', 'i')
            diagram(name, f'Getting your well tested in {label}')(fn)


_state_flows()
