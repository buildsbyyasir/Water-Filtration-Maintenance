"""Batch 14 diagrams: 20 toilet, drain and faucet pages, Dec 23, 2026. Part 1: drawings."""
import math

from reg import diagram
from lib import C, INNER, PAD, rect, circle, text, tblock, arrow, polyarrow, leader, badge
from art import ground, house, drops

POR, WAT, PIPE, INK = '#F1F5F9', '#7DD3FC', '#CBD5E1', C['ink']
GRY, RUB, BRS, WALL = '#94A3B8', '#334155', '#D4A24C', '#E7E0D2'


def path(p, fill='none', stroke=INK, sw=2, extra=''):
    return f'<path d="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'


def tube(p, w, fill, edge=INK):
    return path(p, 'none', edge, w + 5) + path(p, 'none', fill, w)


def tag(px, py, tx, ty, s, w=230, anchor='start', size=18):
    b, h = tblock(tx, ty - 16, s, w, size, 600, C['navy'], anchor)
    ex = tx - 8 if anchor == 'start' else tx + 8
    return leader(px, py, ex, ty - 2) + b


def wc(x, y, water=True, clog=None, level=192, tank=True):
    """Side section of a toilet, about 330 x 410. Wall side is right."""
    o = ''
    if tank:
        o += rect(x + 206, y - 14, 128, 146, POR, INK, 2, 10) + rect(x + 200, y - 26, 140, 16, POR, INK, 2, 6)
        o += f'<rect x="{x+214}" y="{y+34}" width="112" height="92" fill="{WAT}" opacity=".8"/>'
    o += path(f'M{x+6} {y+130}H{x+334}V{y+152}L{x+300} {y+330}H{x+92}Q{x+66} {y+330} {x+72} {y+276}Q{x+6} {y+232} {x+6} {y+130}Z', POR)
    o += path(f'M{x+26} {y+140}H{x+206}Q{x+206} {y+214} {x+126} {y+252}Q{x+34} {y+222} {x+26} {y+140}Z', '#FFFFFF')
    trap = f'M{x+126} {y+246}Q{x+150} {y+296} {x+186} {y+246}Q{x+206} {y+196} {x+230} {y+214}Q{x+248} {y+226} {x+248} {y+262}'
    down = f'M{x+248} {y+258}V{y+400}'
    o += tube(down, 34, '#FFFFFF') + tube(trap, 32, '#FFFFFF')
    if water:
        o += path(f'M{x+38} {y+level}H{x+194}Q{x+180} {y+230} {x+126} {y+250}Q{x+58} {y+228} {x+38} {y+level}Z', WAT, WAT, 1)
        o += path(f'M{x+126} {y+244}Q{x+150} {y+296} {x+186} {y+246}Q{x+198} {y+216} {x+212} {y+212}', 'none', WAT, 30)
    if clog:
        for cx, cy in clog:
            o += circle(x + cx, y + cy, 15, '#8B6F47', INK) + circle(x + cx + 11, y + cy + 9, 11, '#A98B5E', INK)
    o += f'<rect x="{x-10}" y="{y+330}" width="236" height="16" fill="{WALL}" stroke="{INK}" stroke-width="1.5"/><rect x="{x+270}" y="{y+330}" width="90" height="16" fill="{WALL}" stroke="{INK}" stroke-width="1.5"/>'
    o += rect(x + 222, y + 322, 52, 12, BRS, INK, 1.5, 4)
    return o


def tankbox(x, y, w=430, h=300, level=82, valve_ok=True):
    o = rect(x, y, w, h, POR, INK, 2, 16) + rect(x + 14, y + 14, w - 28, h - 26, '#FFFFFF', '#94A3B8', 1.5, 10)
    o += f'<rect x="{x+16}" y="{y+level}" width="{w-32}" height="{h-level-14}" fill="{WAT}" opacity=".75"/>'
    fx, ox, by = x + 92, x + 232, y + h - 12
    o += rect(fx - 11, y + 46, 22, by - y - 46, '#E2E8F0', INK, 2, 4) + rect(fx - 22, y + 30, 44, 22, RUB, INK, 2, 6)      # valve and cap
    o += rect(fx - 26, y + level - 14, 52, 46, '#93C5FD', INK, 2, 8)                                                         # float cup
    o += rect(ox - 12, y + level - 22, 24, by - y - level + 22, '#E2E8F0', INK, 2, 3)                                          # overflow
    o += path(f'M{fx+20} {y+40}Q{x+170} {y+6} {ox} {y+level-20}', 'none', '#0369A1', 6)                                        # refill tube
    o += path(f'M{ox+26} {by-6}Q{ox+62} {by-46} {ox+98} {by-6}Z', '#B91C1C', INK, 2)                                           # flapper
    o += path(f'M{ox+62} {by-30}L{x+350} {y+44}', 'none', '#64748B', 3, ' stroke-dasharray="3 5"') + rect(x + 316, y + 36, 92, 9, GRY, INK, 1.5, 4)
    o += rect(fx - 8, by, 16, 34, GRY, INK, 2, 3) + rect(ox + 34, by, 58, 34, '#E2E8F0', INK, 2, 3)
    return o


@diagram('toilet-clog-location', 'Where a toilet clog sits')
def _(d):
    def draw(x, y):
        o = wc(x + 20, y + 40, clog=[(196, 224)], level=162)
        o += tag(x + 218, y + 266, x + 440, y + 196, '1. In the bend: most clogs. Plunger or auger reaches it', 280)
        o += tag(x + 120, y + 214, x + 440, y + 110, 'High water in the bowl. Do not flush again', 280)
        o += tag(x + 268, y + 366, x + 440, y + 312, '2. At the floor flange: auger, or lift the toilet', 280)
        o += tag(x + 268, y + 430, x + 440, y + 408, '3. In the branch or main line: other drains are slow too', 280)
        return o
    d.figure(462, draw)


@diagram('toilet-tank-parts', 'Inside the toilet tank')
def _(d):
    def draw(x, y):
        o = tankbox(x + 10, y + 10)
        for px, py, ty, s in ((180, 30, 22, 'Refill tube: tops up the bowl'), (102, 50, 66, 'Fill valve with cap'), (352, 74, 110, 'Chain: about 1/2 inch of slack'), (102, 116, 168, 'Float cup: rises and closes the valve'), (242, 200, 236, 'Overflow pipe: extra water goes to the bowl'), (304, 290, 304, 'Flapper: holds the water until you flush')):
            o += tag(x + px, y + py, x + 470, y + ty, s, 260)
        return o
    d.figure(352, draw)


@diagram('fill-valve-heights', 'Three heights to set')
def _(d):
    def draw(x, y):
        X, base = x + 30, y + 330
        o = rect(X, y + 20, 360, 312, POR, INK, 2, 14) + f'<rect x="{X+10}" y="{y+176}" width="340" height="146" fill="{WAT}" opacity=".75"/>'
        o += rect(X + 70, y + 50, 26, base - y - 60, '#E2E8F0', INK, 2, 4) + rect(X + 56, y + 34, 54, 24, RUB, INK, 2, 6) + rect(X + 50, y + 160, 66, 46, '#93C5FD', INK, 2, 8)
        o += rect(X + 220, y + 154, 28, base - y - 164, '#E2E8F0', INK, 2, 3)
        o += f'<path d="M{X+60} {y+108}H{X+106}" stroke="#DC2626" stroke-width="5"/>' + text(X + 116, y + 114, 'C.L.', 18, 700, '#B91C1C')
        for yy in (34, 108, 154, 176):
            o += f'<path d="M{X+(160 if yy == 108 else 130)} {y+yy}H{X+400}" stroke="#475569" stroke-width="1.6" stroke-dasharray="6 5"/>'
        o += arrow(X + 380, y + 150, X + 380, y + 38, C['teal'], 2.5) + arrow(X + 330, y + 150, X + 330, y + 112, '#B91C1C', 2.5) 
        a, _ = tblock(X + 420, y + 34, 'Valve cap: about 3 inches above the overflow pipe', 280, 18, 600, C['teal'])
        b, _ = tblock(X + 420, y + 100, 'C.L. mark: at least 1 inch above it. A code rule', 280, 18, 600, '#B91C1C')
        c, _ = tblock(X + 420, y + 176, 'Water: 1/2 inch below the top of the pipe', 280, 18, 600, '#0369A1')
        e, _ = tblock(X + 420, y + 254, 'The overflow pipe itself ends at least 1 inch below the lever hole', 280, 18, 500, C['muted'])
        return o + a + b + c + e
    d.figure(344, draw)


@diagram('toilet-rim-jets-and-siphon-jet', 'Rim holes, siphon jet and bend')
def _(d):
    def draw(x, y):
        o = wc(x + 20, y + 40)
        for i in range(6):
            o += arrow(x + 58 + i * 28, y + 182, x + 58 + i * 28, y + 206, '#0369A1', 2.5)
        o += tube(f'M{x+226} {y+176}Q{x+246} {y+300} {x+166} {y+298}', 12, '#7DD3FC') if False else ''
        o += arrow(x + 76, y + 262, x + 128, y + 284, '#B45309', 4)
        o += tag(x + 114, y + 186, x + 440, y + 128, 'Rim holes: rinse the sides and start the swirl', 280)
        o += tag(x + 126, y + 284, x + 440, y + 336, 'Siphon jet: one large hole that starts the pull', 280)
        o += tag(x + 232, y + 250, x + 440, y + 226, 'Bend (trapway): when it fills, the siphon empties the bowl', 280)
        o += tag(x + 284, y + 110, x + 440, y + 44, 'Tank: 1.28 to 1.6 gallons must drop fast', 280)
        return o
    d.figure(452, draw)


@diagram('toilet-five-leak-points', 'Five places a toilet can leak')
def _(d):
    def draw(x, y):
        o = wc(x + 20, y + 40)
        o += tube(f'M{x+250} {y+172}V{y+214}', 10, GRY) if False else ''
        o += path(f'M{x+320} {y+168}Q{x+352} {y+230} {x+374} {y+280}', 'none', '#64748B', 8) + rect(x + 364, y + 274, 22, 26, BRS, INK, 2, 4)
        for n, (px, py) in enumerate([(374, 288), (320, 170), (244, 172), (232, 60), (304, 368)], 1):
            o += circle(x + px, y + py, 16, '#DC2626', '#FFFFFF', 2.5) + text(x + px, y + py + 7, n, 19, 700, '#fff', 'middle')
        for i, s in enumerate(['1  Supply valve and hose: under pressure all day', '2  Nut and washer of the fill valve', '3  Tank bolts and gasket', '4  Sweat on a cold tank', '5  Wax seal or flange: waste water, only after a flush']):
            b, _ = tblock(x + 440, y + 40 + i * 78, s, 290, 18, 600, C['navy'])
            o += b
        return o
    d.figure(452, draw)


@diagram('tank-and-bowl-water-paths', 'Two paths after every flush')
def _(d):
    def draw(x, y):
        o = tankbox(x + 10, y + 10, h=280, level=110)
        o += arrow(x + 102, y + 250, x + 102, y + 170, '#0369A1', 4) + path(f'M{x+242} {y+110}V{y+330}', 'none', '#B45309', 5, ' stroke-dasharray="10 7"') + arrow(x + 242, y + 312, x + 242, y + 352, '#B45309', 5)
        o += tag(x + 102, y + 200, x + 470, y + 90, 'Most of the water fills the tank for the next flush', 260)
        o += tag(x + 182, y + 38, x + 470, y + 176, 'Thin refill tube: must pour into the open pipe', 260)
        o += tag(x + 242, y + 300, x + 470, y + 262, 'That water runs down into the bowl and seals out sewer gas', 260)
        o += text(x + 262, y + 350, 'to the bowl', 18, 700, '#B45309')
        return o
    d.figure(362, draw)


@diagram('air-paths-gurgling', 'Two ways air reaches the bowl')
def _(d):
    def panel(x, y, title, push):
        o = rect(x, y, 350, 376, '#F8FAFC', C['line'], 2, 14)
        b, _ = tblock(x + 175, y + 12, title, 320, 20, 700, C['navy'], 'middle')
        o += b + path(f'M{x+96} {y+150}H{x+176}Q{x+172} {y+212} {x+136} {y+216}Q{x+100} {y+212} {x+96} {y+150}Z', '#FFFFFF') + path(f'M{x+102} {y+(172 if push else 194)}H{x+170}Q{x+164} {y+208} {x+136} {y+212}Q{x+108} {y+208} {x+102} {y+(172 if push else 194)}Z', WAT, WAT)
        o += tube(f'M{x+136} {y+214}V{y+262}H{x+330}', 22, '#FFFFFF') + tube(f'M{x+250} {y+262}V{y+70}', 16, '#FFFFFF') + f'<rect x="{x+236}" y="{y+54}" width="28" height="18" fill="#F8FAFC"/>'
        if push:
            o += circle(x + 304, y + 262, 13, '#8B6F47', INK) + circle(x + 318, y + 256, 10, '#A98B5E', INK)
            o += arrow(x + 284, y + 262, x + 160, y + 262, '#DC2626', 4) + arrow(x + 136, y + 250, x + 136, y + 188, '#DC2626', 4)
            o += ''.join(circle(x + 124 + 12 * i, y + 160 - (i % 2) * 10, 5, '#FFFFFF', '#0369A1', 2) for i in range(3))
        else:
            o += rect(x + 238, y + 58, 24, 16, '#8B6F47', INK, 2, 4) + arrow(x + 176, y + 262, x + 300, y + 262, '#0369A1', 4) + arrow(x + 136, y + 176, x + 136, y + 246, '#DC2626', 4)
        s = 'A clog holds the water. Air is pushed back and bubbles up.' if push else 'The vent is closed. Running water sucks air, and water, out of the bowl.'
        b, _ = tblock(x + 175, y + 286, s, 320, 18, 500, C['ink'], 'middle')
        return o + b
    d.figure(376, lambda x, y: panel(x, y, 'Drain blocked: air pushed in', True) + panel(x + 386, y, 'Vent blocked: air pulled out', False))


@diagram('toilet-tub-shared-drain', 'Why the tub fills when you flush')
def _(d):
    def draw(x, y):
        o = path(f'M{x+20} {y+118}H{x+260}V{y+150}Q{x+256} {y+206} {x+216} {y+206}H{x+64}Q{x+24} {y+206} {x+20} {y+150}Z', POR) + path(f'M{x+34} {y+176}H{x+246}Q{x+240} {y+196} {x+214} {y+196}H{x+66}Q{x+40} {y+196} {x+34} {y+176}Z', '#A98B5E', '#8B6F47')
        o += path(f'M{x+430} {y+70}H{x+540}Q{x+536} {y+150} {x+500} {y+206}H{x+452}Q{x+440} {y+140} {x+430} {y+70}Z', POR) + rect(x + 520, y + 6, 70, 74, POR, INK, 2, 8)
        o += f'<rect x="{x}" y="{y+206}" width="{INNER}" height="14" fill="{WALL}" stroke="{INK}" stroke-width="1.5"/>'
        o += tube(f'M{x+140} {y+206}V{y+286}', 24, '#A98B5E') + tube(f'M{x+476} {y+206}V{y+286}', 32, '#A98B5E') + tube(f'M{x+140} {y+290}H{x+720}', 34, '#A98B5E')
        o += circle(x + 610, y + 288, 18, '#5B4630', INK) + circle(x + 630, y + 294, 14, '#7A6045', INK)
        o += arrow(x + 476, y + 224, x + 476, y + 270, '#DC2626', 4) + arrow(x + 440, y + 290, x + 190, y + 290, '#DC2626', 4) + arrow(x + 140, y + 276, x + 140, y + 220, '#DC2626', 4)
        o += text(x + 140, y + 100, 'Tub: the lower opening', 19, 700, C['navy'], 'middle') + text(x + 604, y + 50, 'You flush here', 19, 700, C['navy'])
        o += path(f'M{x+620} {y+314}V{y+336}', 'none', '#475569', 1.6) + text(x + 620, y + 358, 'Clog, past the joint', 19, 700, C['navy'], 'middle') + text(x + 60, y + 358, 'Shared drain under the floor', 19, 600, C['muted'])
        return o
    d.figure(368, draw)


@diagram('gate-valve-vs-ball-valve', 'Read a valve at a glance')
def _(d):
    def draw(x, y):
        o = ''
        for i, (t, op) in enumerate([('Ball valve: open', 1), ('Ball valve: closed', 0)]):
            X = x + i * 376
            o += rect(X, y, 360, 180, '#F8FAFC', C['line'], 2, 14) + text(X + 180, y + 30, t, 20, 700, C['green'] if op else C['red'], 'middle')
            o += tube(f'M{X+20} {y+124}H{X+340}', 26, WAT if op else '#FFFFFF') + (path(f'M{X+22} {y+124}H{X+160}', 'none', WAT, 26) if not op else '') + rect(X + 140, y + 98, 80, 52, BRS, INK, 2, 10)
            o += (rect(X + 170, y + 76, 130, 14, '#DC2626', INK, 2, 6) if op else rect(X + 173, y + 44, 14, 62, '#DC2626', INK, 2, 6)) + rect(X + 172, y + 84, 16, 18, GRY, INK, 1.5, 3)
            Y = y + 200
            o += rect(X, Y, 360, 196, '#F8FAFC', C['line'], 2, 14) + text(X + 180, Y + 30, ['Gate valve: open', 'Gate valve: closed'][i], 20, 700, C['green'] if op else C['red'], 'middle')
            o += tube(f'M{X+20} {Y+144}H{X+340}', 26, WAT if op else '#FFFFFF') + (path(f'M{X+22} {Y+144}H{X+164}', 'none', WAT, 26) if not op else '') + rect(X + 148, Y + 92, 64, 76, 'none', INK, 2, 8)
            o += rect(X + 170, Y + (92 if op else 128), 20, 34, GRY, INK, 2, 2) + rect(X + 176, Y + 62, 8, 36, GRY, INK, 1.5, 2) + rect(X + 136, Y + 50, 88, 14, '#DC2626', INK, 2, 7)
        return o
    d.figure(396, draw)
    d.note('Lever in line with the pipe: open. Across the pipe: closed. Round wheel: clockwise closes, and it takes many turns.', 'sky', 'i')


@diagram('p-trap-water-seal', 'Full trap, dry trap')
def _(d):
    def draw(x, y):
        o = ''
        for i, full in enumerate((1, 0)):
            X = x + i * 376
            o += rect(X, y, 360, 330, '#F8FAFC', C['line'], 2, 14) + text(X + 180, y + 32, 'Full: gas stays out' if full else 'Dry: gas comes in', 21, 700, C['green'] if full else C['red'], 'middle')
            p = f'M{X+110} {y+60}V{y+200}Q{X+110} {y+262} {X+160} {y+262}Q{X+210} {y+262} {X+210} {y+200}V{y+176}Q{X+212} {y+160} {X+232} {y+160}H{X+340}'
            o += tube(p, 34, '#FFFFFF')
            if full:
                o += path(f'M{X+110} {y+176}V{y+200}Q{X+110} {y+262} {X+160} {y+262}Q{X+210} {y+262} {X+210} {y+200}V{y+178}', 'none', WAT, 32, '')
                o += arrow(X + 330, y + 160, X + 244, y + 160, '#A16207', 4) + text(X + 246, y + 134, 'sewer gas', 18, 600, '#A16207')
            else:
                o += path(f'M{X+330} {y+160}H{X+232}Q{X+211} {y+160} {X+210} {y+180}V{y+200}Q{X+210} {y+262} {X+160} {y+262}Q{X+110} {y+262} {X+110} {y+200}V{y+100}', 'none', '#CA8A04', 5, ' stroke-dasharray="9 8"') + arrow(X + 110, y + 110, X + 110, y + 52, '#CA8A04', 5)
            b, _ = tblock(X + 180, y + 288, 'Water fills the bend' if full else 'Pour in a quart of water', 330, 18, 600, C['ink'], 'middle')
            o += b
        return o
    d.figure(330, draw)


@diagram('tub-drain-parts-section', 'What sits under a bathtub')
def _(d):
    def draw(x, y):
        o = path(f'M{x+20} {y+70}H{x+46}V{y+200}Q{x+48} {y+226} {x+80} {y+228}H{x+400}V{y+250}H{x+66}Q{x+22} {y+248} {x+20} {y+200}Z', POR)
        o += f'<rect x="{x+46}" y="{y+150}" width="354" height="76" fill="{WAT}" opacity=".55"/>'
        o += tube(f'M{x+2} {y+112}H{x-6}', 1, '#fff') if False else ''
        o += tube(f'M{x+34} {y+112}H{x+0}', 20, '#E2E8F0') + tube(f'M{x+6} {y+112}V{y+318}H{x+150}', 24, '#E2E8F0') + tube(f'M{x+150} {y+240}V{y+318}', 26, '#E2E8F0')
        o += tube(f'M{x+76} {y+318}V{y+356}Q{x+78} {y+392} {x+112} {y+392}Q{x+146} {y+392} {x+148} {y+360}H{x+330}', 24, '#E2E8F0')
        o += rect(x + 40, y + 94, 10, 38, GRY, INK, 2, 3) + rect(x + 120, y + 222, 60, 9, BRS, INK, 2, 3) + rect(x + 128, y + 231, 44, 24, BRS, INK, 2, 3) + rect(x + 118, y + 250, 64, 10, RUB, INK, 1.5, 3)
        o += rect(x + 126, y + 196, 48, 12, GRY, INK, 2, 6) + rect(x + 146, y + 206, 8, 26, GRY, INK, 1.5, 2)
        L = [((46, 112), 'Overflow plate, with a gasket behind it'), ((150, 202), 'Stopper on its post, 3/8 or 5/16 inch'), ((172, 227), 'Strainer: screws into the shoe'), ((178, 255), 'Shoe gasket, under the tub'), ((6, 270), 'Overflow pipe: joins the drain below'), ((112, 392), 'Trap: 1-1/2 inch for a tub')]
        for i, ((px, py), s) in enumerate(L):
            o += tag(x + px, y + py, x + 452, y + 40 + i * 66, s, 280)
        return o
    d.figure(410, draw)


@diagram('aav-under-sink-installation', 'Air admittance valve under a sink')
def _(d):
    def draw(x, y):
        o = rect(x, y, 440, 400, '#F8FAFC', INK, 2, 6) + path(f'M{x+60} {y+18}H{x+230}V{y+70}Q{x+228} {y+96} {x+200} {y+96}H{x+90}Q{x+62} {y+96} {x+60} {y+70}Z', '#CBD5E1')
        o += tube(f'M{x+145} {y+96}V{y+230}Q{x+145} {y+282} {x+184} {y+282}Q{x+224} {y+282} {x+224} {y+236}Q{x+226} {y+218} {x+246} {y+218}H{x+438}', 26, '#FFFFFF')
        o += path(f'M{x+145} {y+222}V{y+230}Q{x+145} {y+282} {x+184} {y+282}Q{x+224} {y+282} {x+224} {y+236}', 'none', WAT, 24) + tube(f'M{x+320} {y+216}V{y+110}', 26, '#FFFFFF')
        o += rect(x + 300, y + 58, 40, 52, '#1E293B', INK, 2, 10) + ''.join(rect(x + 304 + i * 9, y + 78, 5, 18, '#94A3B8', None, 0, 2) for i in range(4))
        o += arrow(x + 380, y + 196, x + 380, y + 116, '#B45309', 3) + arrow(x + 380, y + 130, x + 380, y + 200, '#B45309', 3) + text(x + 390, y + 162, '4 in', 19, 700, '#B45309')
        o += arrow(x + 356, y + 60, x + 338, y + 78, '#0369A1', 3) + arrow(x + 284, y + 60, x + 302, y + 78, '#0369A1', 3)
        o += tag(x + 322, y + 74, x + 480, y + 50, 'Valve: upright, within 15 degrees, easy to reach', 250) + tag(x + 320, y + 214, x + 480, y + 152, 'Tee after the trap, branch pointing up', 250)
        o += tag(x + 184, y + 282, x + 480, y + 240, 'Trap keeps its water because air comes in at the valve', 250) + tag(x + 424, y + 218, x + 480, y + 330, 'At least 4 inches above this horizontal pipe', 250)
        return o
    d.figure(400, draw)


@diagram('aav-open-and-closed', 'Open while water runs, closed at rest')
def _(d):
    def draw(x, y):
        o = ''
        for i, op in enumerate((1, 0)):
            X = x + i * 376
            o += rect(X, y, 360, 318, '#F8FAFC', C['line'], 2, 14) + text(X + 180, y + 32, 'Water runs: open' if op else 'At rest: closed', 21, 700, '#0369A1' if op else C['green'], 'middle')
            o += path(f'M{X+100} {y+180}V{y+100}Q{X+100} {y+56} {X+180} {y+56}Q{X+260} {y+56} {X+260} {y+100}V{y+180}', '#FFFFFF') + tube(f'M{X+180} {y+197}V{y+220}', 50, '#FFFFFF')
            o += rect(X + 100, y + 172, 54, 12, GRY, INK, 2, 3) + rect(X + 206, y + 172, 54, 12, GRY, INK, 2, 3)
            o += rect(X + 128, y + (112 if op else 158), 104, 13, RUB, INK, 2, 5)
            if op:
                o += arrow(X + 60, y + 150, X + 112, y + 146, '#0369A1', 4) + arrow(X + 300, y + 150, X + 248, y + 146, '#0369A1', 4) + arrow(X + 180, y + 140, X + 180, y + 232, '#0369A1', 5)
            else:
                o += arrow(X + 180, y + 236, X + 180, y + 186, '#A16207', 4)
            b, _ = tblock(X + 180, y + 264, 'Suction lifts the rubber disk; room air goes in' if op else 'The disk falls back; sewer gas stays below', 330, 18, 500, C['ink'], 'middle')
            o += b
        return o
    d.figure(318, draw)


@diagram('faucet-leak-location', 'Where it leaks tells you the part')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+250}" width="410" height="18" fill="{WALL}" stroke="{INK}" stroke-width="1.5"/>'
        o += tube(f'M{x+150} {y+226}V{y+130}Q{x+150} {y+60} {x+220} {y+60}Q{x+300} {y+60} {x+300} {y+130}', 26, '#CBD5E1') + rect(x + 118, y + 196, 64, 54, '#CBD5E1', INK, 2, 10)
        o += path(f'M{x+118} {y+214}L{x+52} {y+176}', 'none', INK, 17) + path(f'M{x+118} {y+214}L{x+52} {y+176}', 'none', '#CBD5E1', 12)
        o += tube(f'M{x+134} {y+268}V{y+350}', 9, GRY) + tube(f'M{x+166} {y+268}V{y+350}', 9, GRY) + drops(x + 300, y + 156)
        L = [((300, 140), 'Spout drips: washer, cartridge, seats or disk'), ((112, 210), 'Handle wet: O-ring or packing'), ((150, 246), 'Base wet: spout O-rings'), ((166, 326), 'Below the sink: hose, connector or nut')]
        for i, ((px, py), s) in enumerate(L):
            o += tag(x + px, y + py, x + 452, y + 70 + i * 82, s, 280)
        return o
    d.figure(356, draw)


@diagram('shower-valve-cartridge-section', 'Inside a single-handle shower valve')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x+226}" y="{y}" width="18" height="380" fill="{WALL}" stroke="{INK}" stroke-width="1.5"/>'
        o += tube(f'M{x+120} {y+190}V{y+20}', 22, '#E2E8F0') + tube(f'M{x+120} {y+190}V{y+366}', 22, '#E2E8F0') + tube(f'M{x+10} {y+164}H{x+90}', 20, '#FCA5A5') + tube(f'M{x+10} {y+216}H{x+90}', 20, WAT)
        o += rect(x + 76, y + 138, 104, 104, BRS, INK, 2, 12) + rect(x + 104, y + 164, 124, 52, '#F8FAFC', INK, 2, 6) + rect(x + 120, y + 172, 12, 36, '#0369A1', INK, 1, 3) + rect(x + 146, y + 172, 6, 36, RUB, None, 0, 2) + rect(x + 164, y + 172, 6, 36, RUB, None, 0, 2)
        o += rect(x + 244, y + 118, 12, 144, GRY, INK, 2, 4) + rect(x + 256, y + 176, 44, 28, GRY, INK, 2, 6) + rect(x + 292, y + 160, 14, 96, GRY, INK, 2, 6)
        o += text(x + 14, y + 146, 'Hot', 18, 700, '#B91C1C') + text(x + 14, y + 252, 'Cold', 18, 700, '#0369A1') + text(x + 136, y + 34, 'to shower head', 17, 600, C['muted']) .replace('x="', 'x="', 1) + text(x + 136, y + 364, 'to tub', 17, 600, C['muted'])
        L = [((190, 190), 'Cartridge: the wear part. Pulls straight out'), ((126, 190), 'Pressure balance: protects against scalding'), ((149, 206), 'O-rings and seals'), ((250, 240), 'Trim plate, with a limit stop behind the handle'), ((90, 236), 'Brass body stays in the wall')]
        for i, ((px, py), s) in enumerate(L):
            o += tag(x + px, y + py, x + 452, y + 40 + i * 74, s, 280)
        return o
    d.figure(384, draw)


@diagram('under-sink-leak-points', 'Nine places to look under a sink')
def _(d):
    def draw(x, y):
        o = rect(x, y, 430, 430, '#F8FAFC', INK, 2, 6) + path(f'M{x+90} {y+6}H{x+300}V{y+70}Q{x+298} {y+100} {x+266} {y+100}H{x+124}Q{x+92} {y+100} {x+90} {y+70}Z', '#CBD5E1')
        o += tube(f'M{x+195} {y+104}V{y+260}Q{x+195} {y+314} {x+236} {y+314}Q{x+278} {y+314} {x+278} {y+264}Q{x+280} {y+246} {x+300} {y+246}H{x+428}', 24, '#FFFFFF') + rect(x + 168, y + 100, 54, 18, BRS, INK, 2, 4)
        for px, py, w, h in ((178, 176, 34, 18), (178, 238, 34, 18), (262, 246, 32, 18), (340, 230, 18, 34)):
            o += rect(x + px, y + py, w, h, '#E2E8F0', INK, 2, 4)
        o += path(f'M{x+44} {y+370}Q{x+40} {y+190} {x+330} {y+40}', 'none', '#64748B', 7) + path(f'M{x+92} {y+370}Q{x+80} {y+230} {x+348} {y+44}', 'none', '#64748B', 7) + rect(x + 32, y + 366, 26, 30, BRS, INK, 2, 4) + rect(x + 80, y + 366, 26, 30, BRS, INK, 2, 4) + rect(x + 322, y + 14, 36, 34, GRY, INK, 2, 6)
        o += path(f'M{x+406} {y+420}V{y+60}Q{x+404} {y+30} {x+384} {y+40}Q{x+372} {y+60} {x+360} {y+150}L{x+222} {y+156}', 'none', '#0F766E', 8)
        pts = [(45, 380), (56, 250), (340, 30), (195, 110), (195, 185), (236, 314), (278, 255), (349, 246), (222, 156)]
        nm = ['Shutoff valves', 'Supply hoses', 'Faucet base and nut', 'Basket strainer', 'Tailpiece nut', 'Trap', 'Slip nut and washer', 'Joint at the wall', 'Dishwasher hose']
        for i, (px, py) in enumerate(pts):
            o += circle(x + px, y + py, 15, '#DC2626', '#FFFFFF', 2.5) + text(x + px, y + py + 6, i + 1, 18, 700, '#fff', 'middle') + circle(x + 474, y + 22 + i * 46, 15, '#DC2626') + text(x + 474, y + 28 + i * 46, i + 1, 18, 700, '#fff', 'middle') + text(x + 500, y + 29 + i * 46, nm[i], 19, 600, C['navy'])
        return o
    d.figure(430, draw)


@diagram('slip-joint-washer', 'Which way round does the washer go?')
def _(d):
    def draw(x, y):
        o = ''
        for i, ok in enumerate((1, 0)):
            X = x + i * 376
            o += rect(X, y, 360, 300, '#F8FAFC', C['line'], 2, 14) + text(X + 180, y + 32, 'Right: it seals' if ok else 'Wrong: it leaks', 21, 700, C['green'] if ok else C['red'], 'middle')
            o += rect(X + 150, y + 54, 60, 150, '#E2E8F0', INK, 2, 3)                          # upper pipe
            o += path(f'M{X+128} {y+240}V{y+150}L{X+140} {y+134}H{X+150}V{y+240}Z', '#CBD5E1') + path(f'M{X+232} {y+240}V{y+150}L{X+220} {y+134}H{X+210}V{y+240}Z', '#CBD5E1')
            w = [(f'M{X+150} {y+150}V{y+118}H{X+130}V{y+132}Z', f'M{X+210} {y+150}V{y+118}H{X+230}V{y+132}Z'), (f'M{X+150} {y+104}V{y+134}H{X+130}V{y+122}Z', f'M{X+210} {y+104}V{y+134}H{X+230}V{y+122}Z')][0 if ok else 1]
            o += path(w[0], '#0369A1' if ok else '#DC2626') + path(w[1], '#0369A1' if ok else '#DC2626')
            o += rect(X + 106, y + 96, 22, 84, GRY, INK, 2, 4) + rect(X + 232, y + 96, 22, 84, GRY, INK, 2, 4)
            b, _ = tblock(X + 180, y + 252, 'Thin, slanted side points into the joint' if ok else 'Slanted side points at the nut', 330, 18, 500, C['ink'], 'middle')
            o += b
            if ok:
                o += tag(X + 118, y + 104, X + 84, y + 84, 'nut', 60, 'end') + tag(X + 140, y + 126, X + 84, y + 206, 'washer', 80, 'end')
            else:
                o += drops(X + 262, y + 200)
        return o
    d.figure(300, draw)


@diagram('outdoor-faucet-leak-guide', 'Where does your outdoor faucet leak?')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x+150}" y="{y}" width="70" height="330" fill="{WALL}" stroke="{INK}" stroke-width="1.5"/>' + text(x + 70, y + 30, 'Inside', 19, 700, C['muted'], 'middle') + text(x + 320, y + 30, 'Outside', 19, 700, C['muted'], 'middle')
        o += tube(f'M{x+20} {y+140}H{x+300}', 26, '#E2E8F0') + rect(x + 222, y + 108, 14, 64, BRS, INK, 2, 3) + rect(x + 262, y + 116, 56, 48, BRS, INK, 2, 8) + tube(f'M{x+290} {y+160}V{y+206}', 24, BRS) + rect(x + 272, y + 200, 36, 16, GRY, INK, 2, 3)
        o += rect(x + 276, y + 92, 28, 24, '#1E293B', INK, 2, 8) + rect(x + 316, y + 132, 34, 16, GRY, INK, 2, 3) + rect(x + 350, y + 104, 14, 72, '#DC2626', INK, 2, 6)
        pts = [(290, 262), (333, 114), (290, 90), (252, 208), (96, 104)]
        o += drops(x + 290, y + 224) + path(f'M{x+80} {y+128}l12 10l-8 8l14 10', 'none', '#DC2626', 4)
        nm = ['Spout: washer or seat', 'Handle: packing nut', 'Cap on top: vacuum breaker', 'Hose thread: hose washer', 'Inside the wall: tube split by frost. Close the water, call a plumber']
        for i, (px, py) in enumerate(pts):
            o += circle(x + px, y + py, 15, '#DC2626', '#FFFFFF', 2.5) + text(x + px, y + py + 6, i + 1, 18, 700, '#fff', 'middle')
            b, _ = tblock(x + 468, y + 24 + i * 60, nm[i], 262, 18, 600, C['navy'])
            o += circle(x + 444, y + 34 + i * 60, 15, '#DC2626') + text(x + 444, y + 40 + i * 60, i + 1, 18, 700, '#fff', 'middle') + b
        return o
    d.figure(332, draw)


@diagram('frost-free-hose-left-on', 'Hose off, hose on')
def _(d):
    def draw(x, y):
        o = ''
        for i, ok in enumerate((1, 0)):
            Y = y + i * 206
            o += rect(x, Y, INNER, 190, '#F8FAFC', C['line'], 2, 14) + text(x + 20, Y + 32, 'Hose off: the tube drains and stays empty' if ok else 'Hose on: water is trapped, freezes and splits the tube', 20, 700, C['green'] if ok else C['red'])
            o += f'<rect x="{x+330}" y="{Y+46}" width="44" height="140" fill="{WALL}" stroke="{INK}" stroke-width="1.5"/>'
            o += tube(f'M{x+60} {Y+104}L{x+520} {Y+118}', 28, '#FFFFFF' if ok else '#7DD3FC') + path(f'M{x+60} {Y+104}L{x+130} {Y+106}', 'none', '#7DD3FC', 28) + rect(x + 128, Y + 90, 14, 32, RUB, INK, 2, 4)
            o += tube(f'M{x+520} {Y+118}V{Y+150}', 22, '#FFFFFF' if ok else '#7DD3FC') + rect(x + 536, Y + 104, 40, 14, GRY, INK, 2, 3) + rect(x + 572, Y + 78, 13, 66, '#DC2626', INK, 2, 6)
            if ok:
                o += arrow(x + 250, Y + 112, x + 440, Y + 118, '#0369A1', 4) + drops(x + 520, Y + 160, 2)
            else:
                o += tube(f'M{x+520} {Y+150}Q{x+530} {Y+176} {x+600} {Y+172}H{x+716}', 16, '#16A34A') + path(f'M{x+262} {Y+94}l14 10l-10 8l16 14', 'none', '#DC2626', 5)
            o += text(x + 60, Y + 152, 'warm inside', 17, 600, '#B45309') + text(x + 130, Y + 78, 'valve closes here', 17, 600, C['muted']) + text(x + 612, Y + 116, 'cold outside', 17, 600, '#0369A1')
        return o
    d.figure(396, draw)


@diagram('yard-hydrant-cutaway', 'How a yard hydrant stays ice-free')
def _(d):
    def draw(x, y):
        g = y + 150
        o = f'<rect x="{x}" y="{g}" width="420" height="330" fill="{C["soil"]}"/><rect x="{x}" y="{g}" width="420" height="120" fill="#DCE9F5" opacity=".75"/><path d="M{x} {g} H{x+420}" stroke="#65A30D" stroke-width="6"/><path d="M{x} {g+120}H{x+420}" stroke="#0369A1" stroke-width="2.5" stroke-dasharray="9 7"/>'
        o += text(x + 12, g + 110, 'frozen ground', 17, 700, '#0369A1') + f'<ellipse cx="{x+190}" cy="{g+226}" rx="104" ry="66" fill="{C["gravel"]}" stroke="#94A3B8" stroke-width="2"/>'
        o += ''.join(circle(x + 190 + 92 * (i / 60) ** 0.5 * math.cos(i * 2.39996), g + 226 + 55 * (i / 60) ** 0.5 * math.sin(i * 2.39996), 5 + i * 7 % 4, '#94A3B8', '#64748B', 1) for i in range(60))
        o += tube(f'M{x+190} {y+70}V{g+214}', 24, '#F8FAFC') + path(f'M{x+190} {y+50}V{g+196}', 'none', '#475569', 5) + rect(x + 174, g + 190, 32, 22, RUB, INK, 2, 4) + rect(x + 170, g + 212, 40, 34, BRS, INK, 2, 6)
        o += tube(f'M{x+190} {g+242}V{g+286}H{x+418}', 22, WAT) + rect(x + 172, y + 46, 36, 32, '#0F766E', INK, 2, 6) + tube(f'M{x+206} {y+66}H{x+246}V{y+92}', 16, '#0F766E') + path(f'M{x+186} {y+44}L{x+92} {y+20}', 'none', INK, 14) + path(f'M{x+186} {y+44}L{x+92} {y+20}', 'none', '#0F766E', 9)
        o += arrow(x + 172, g + 224, x + 128, g + 236, '#0369A1', 4) + rect(x + 160, g + 300, 60, 22, '#A8A29E', INK, 2, 3)
        L = [((100, 22), 'Handle: fully up or fully down, never halfway'), ((190, 210), 'Standpipe: empty when the hydrant is closed'), ((190, 350), 'Plunger: closes below the frost line'), ((170, 374), 'Drain hole: lets the pipe empty'), ((262, 396), 'Gravel: at least 3 inches above the valve body'), ((380, 436), 'Water line, buried below frost')]
        for i, ((px, py), s) in enumerate(L):
            o += tag(x + px, y + py, x + 462, y + 30 + i * 78, s, 270)
        return o
    d.figure(484, draw)
