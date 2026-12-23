"""Batch 17 diagrams: 20 pipe, valve, heater, humidifier and appliance pages, Dec 23, 2026. Part 2: drawings."""
from reg import diagram
from lib import C, INNER, rect, circle, text, tblock, arrow, polyarrow, badge
from art import house, drops, faucet, water
from specs_b14 import path, tube, tag, wc, POR, WAT, GRY, RUB, BRS, WALL, INK

RED, BLU, GRN = '#DC2626', '#0369A1', '#15803D'
HOTW, COP = '#FCA5A5', '#D08A55'


def cap(x, y, s, w=330, size=18, weight=500, fill=None):
    return tblock(x, y, s, w, size, weight, fill or C['ink'], 'middle')[0]


def head(x, y, s, fill=None, size=20):
    return text(x, y, s, size, 700, fill or C['navy'], 'middle')


def panel(x, y, w, h):
    return rect(x, y, w, h, '#F8FAFC', C['line'], 2, 14)


def legend(x, y, items, w, gap=12, size=18):
    o = ''
    for i, s in enumerate(items, 1):
        b, h = tblock(x + 40, y, s, w - 40, size, 600, C['navy'])
        h = max(h, 30)
        o += badge(x + 15, y + 15, i, r=15) + b
        y += h + gap
    return o


def nums(pts):
    return ''.join(circle(a, b, 16.5, '#FFFFFF') + badge(a, b, i, r=15) for i, (a, b) in enumerate(pts, 1))


def heater(x, y, w=150, h=300, fill=None):
    o = rect(x, y, w, h, '#E2E8F0', INK, 2, 18) + rect(x + 12, y + 14, w - 24, h - 28, '#FFFFFF', '#94A3B8', 1.5, 10)
    return o + (fill or '')


def cabinet(x, y, w, h):
    return rect(x, y, w, h, '#FBF6EC', '#8A8371', 2, 4) + rect(x - 8, y - 14, w + 16, 14, '#CBD5E1', INK, 2, 3)


@diagram('water-hammer-shock-wave', 'What makes the bang')
def _(d):
    def draw(x, y):
        o = ''
        for i, t in enumerate(('Valve open: water moves', 'Valve shuts at once: shock')):
            Y = y + i * 178
            o += text(x, Y + 20, t, 21, 700, BLU if i == 0 else RED)
            o += tube(f'M{x+20} {Y+80}H{x+600}', 48, WAT)
            o += rect(x + 590, Y + 46, 60, 68, BRS, INK, 2, 8)
            if i == 0:
                o += rect(x + 560, Y + 28, 120, 12, RED, INK, 2, 5) + rect(x + 614, Y + 36, 12, 14, GRY, INK, 1.5, 2)
                for k in range(4): o += arrow(x + 50 + k * 130, Y + 80, x + 140 + k * 130, Y + 80, BLU, 5)
                o += tube(f'M{x+656} {Y+80}H{x+700}', 30, WAT) + arrow(x + 664, Y + 80, x + 716, Y + 80, BLU, 4)
            else:
                o += rect(x + 614, Y + 4, 12, 46, RED, INK, 2, 4)
                for k in range(5): o += path(f'M{x+560-k*36} {Y+58}q-14 22 0 44', 'none', RED, 6 - k)
                o += arrow(x + 360, Y + 80, x + 190, Y + 80, RED, 5)
                o += text(x + 20, Y + 132, 'Pressure jumps and runs back through the pipe', 18, 600, C['ink'])
        return o
    d.figure(318, draw)


@diagram('hammer-arrestor-locations', 'Put an arrestor at every fast valve')
def _(d):
    def draw(x, y):
        o = house(x + 10, y + 6, 420, 330, plain=True) if False else path(f'M{x+10} {y+120}L{x+220} {y+16}L{x+430} {y+120}', '#CBD5E1') + rect(x + 26, y + 120, 388, 260, '#FBF6EC', '#8A8371', 2, 2)
        o += f'<path d="M{x+26} {y+250}H{x+414}" stroke="#8A8371" stroke-width="5"/>'
        o += tube(f'M{x+60} {y+372}V{y+146}', 9, WAT) + tube(f'M{x+60} {y+350}H{x+392}', 9, WAT) + tube(f'M{x+60} {y+226}H{x+330}', 9, WAT)
        # washer, dishwasher, fridge, toilet
        o += rect(x + 100, y + 282, 62, 74 - 10, '#FFFFFF', INK, 2, 6) + circle(x + 131, y + 316, 18, WAT, INK)
        o += rect(x + 200, y + 282, 58, 64, '#E2E8F0', INK, 2, 4) + rect(x + 206, y + 290, 46, 8, '#475569', None, 0, 3)
        o += rect(x + 300, y + 262, 58, 84, '#F1F5F9', INK, 2, 5) + f'<path d="M{x+300} {y+294}H{x+358}" stroke="#334155" stroke-width="2"/>'
        o += rect(x + 250, y + 156, 26, 50, POR, INK, 2, 4) + path(f'M{x+276} {y+196}H{x+322}Q{x+318} {y+226} {x+296} {y+232}V{y+246}H{x+272}Z', POR)
        o += rect(x + 432, y + 356, 54, 22, '#86EFAC', INK, 1.5, 4) + tube(f'M{x+392} {y+350}H{x+446}V{y+362}', 9, WAT)
        o += nums([(x + 114, y + 268), (x + 214, y + 268), (x + 252, y + 142), (x + 372, y + 332), (x + 470, y + 340)])
        o += legend(x + 508, y + 40, ['Washing machine, hot and cold', 'Dishwasher', 'Toilet fill valve', 'Ice maker', 'Sprinkler valves'], 226, 22)
        return o
    d.figure(384, draw)


@diagram('backflow-siphon-and-pressure', 'Two ways water runs backward')
def _(d):
    def draw(x, y):
        o = ''
        for i in (0, 1):
            X = x + i * 378
            o += panel(X, y, 358, 344) + head(X + 179, y + 32, 'Sucked back' if i == 0 else 'Pushed back', RED)
            o += tube(f'M{X+30} {y+236}H{X+328}', 24, WAT) + text(X + 34, y + 272, 'Street main', 17, 600, C['muted'])
            if i == 0:
                o += tube(f'M{X+270} {y+236}V{y+116}H{X+220}', 14, WAT) + path(f'M{X+216} {y+116}Q{X+150} {y+116} {X+130} {y+170}', 'none', GRN, 9)
                o += path(f'M{X+90} {y+140}H{X+166}L{X+156} {y+204}H{X+100}Z', '#E2E8F0') + path(f'M{X+95} {y+164}H{X+162}L{X+156} {y+202}H{X+101}Z', '#BEF264', '#65A30D', 1)
                o += polyarrow([(X + 150, y + 126), (X + 196, y + 98), (X + 256, y + 98)], RED, 4) + arrow(X + 292, y + 130, X + 292, y + 210, RED, 4) + arrow(X + 230, y + 236, X + 70, y + 236, RED, 5)
                o += cap(X + 179, y + 286, 'Main breaks, pressure drops: the hose drinks from the bucket.', 330)
            else:
                o += rect(X + 200, y + 86, 92, 110, '#FCA5A5', INK, 2, 10) + text(X + 246, y + 132, 'Boiler', 18, 700, INK, 'middle') + text(X + 246, y + 156, 'or pump', 17, 600, INK, 'middle')
                o += tube(f'M{X+160} {y+236}V{y+150}H{X+196}', 14, WAT)
                o += arrow(X + 194, y + 128, X + 140, y + 128, RED, 4) + arrow(X + 138, y + 142, X + 138, y + 214, RED, 4) + arrow(X + 200, y + 236, X + 70, y + 236, RED, 5)
                o += cap(X + 179, y + 286, 'More pressure in the house than in the street.', 330)
        return o
    d.figure(344, draw)


@diagram('vacuum-breaker-open-closed', 'Air breaks the suction')
def _(d):
    def draw(x, y):
        o = ''
        for i in (0, 1):
            X = x + i * 378
            o += panel(X, y, 358, 372) + head(X + 179, y + 32, 'Water on: vents shut' if i == 0 else 'Suction: vents open', BLU if i == 0 else RED)
            o += tube(f'M{X+179} {y+76}V{y+120}', 44, WAT if i == 0 else '#FFFFFF')
            o += rect(X + 104, y + 118, 150, 100, BRS, INK, 2, 14) + rect(X + 122, y + 132, 114, 72, WAT if i == 0 else '#FFFFFF', '#7C5A1E', 1.5, 6)
            o += tube(f'M{X+179} {y+216}V{y+282}', 40, WAT if i == 0 else '#FFFFFF')
            for s in (-1, 1):
                o += f'<rect x="{X+179+s*75-(10 if s>0 else 10)}" y="{y+178}" width="20" height="14" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            if i == 0:
                o += rect(X + 126, y + 176, 106, 12, RUB, INK, 1.5, 4) + arrow(X + 179, y + 74, X + 179, y + 132, BLU, 5) + arrow(X + 179, y + 214, X + 179, y + 278, BLU, 5)
                o += cap(X + 179, y + 312, 'Pressure presses the disk on the air holes.', 320)
            else:
                o += rect(X + 126, y + 134, 106, 12, RUB, INK, 1.5, 4)
                o += arrow(X + 50, y + 185, X + 124, y + 185, GRN, 5) + arrow(X + 308, y + 185, X + 234, y + 185, GRN, 5) + arrow(X + 179, y + 218, X + 179, y + 280, GRN, 4)
                o += text(X + 54, y + 168, 'Air', 19, 700, GRN, 'middle') + text(X + 306, y + 168, 'Air', 19, 700, GRN, 'middle')
                o += cap(X + 179, y + 312, 'The disk lets go. Air goes in, and dirty water stays in the hose.', 320)
        return o
    d.figure(372, draw)


@diagram('sprinkler-system-layout', 'The way of the water')
def _(d):
    def draw(x, y):
        g = y + 210
        o = f'<rect x="{x}" y="{g}" width="736" height="110" fill="{C["soil"]}"/><path d="M{x} {g} H{x+736}" stroke="#65A30D" stroke-width="6"/>'
        o += rect(x, y + 60, 130, 150, '#FBF6EC', '#8A8371', 2, 2) + path(f'M{x} {y+60}L{x+65} {y+14}L{x+130} {y+60}', '#CBD5E1')
        o += tube(f'M{x+30} {y+160}H{x+176}', 12, WAT) + tube(f'M{x+176} {y+160}V{y+110}H{x+232}V{g+60}', 12, WAT) + tube(f'M{x+232} {g+60}H{x+330}', 12, WAT)
        o += circle(x + 70, y + 160, 12, BRS, INK) + rect(x + 184, y + 92, 40, 36, BRS, INK, 2, 6)
        o += rect(x + 46, y + 84, 40, 32, '#E2E8F0', INK, 2, 4) + path(f'M{x+86} {y+100}H{x+150}V{g+32}H{x+330}', 'none', '#7C3AED', 2.5, ' stroke-dasharray="6 5"')
        o += rect(x + 322, g + 8, 104, 76, '#86EFAC', INK, 2, 6)
        for k in (0, 1): o += rect(x + 336 + k * 44, g + 42, 30, 28, '#334155', INK, 1.5, 4) + rect(x + 345 + k * 44, g + 24, 12, 20, GRY, INK, 1.5, 3)
        o += tube(f'M{x+426} {g+60}H{x+690}', 12, WAT)
        for hx in (500, 595, 690):
            o += tube(f'M{x+hx} {g+60}V{g+4}', 8, WAT) + rect(x + hx - 9, g - 22, 18, 28, '#334155', INK, 1.5, 3)
            for s in (-1, 1): o += path(f'M{x+hx} {g-22}q{s*18} -44 {s*46} -30', 'none', C['sky'], 3, ' stroke-dasharray="3 6"')
        o += nums([(x + 70, y + 186), (x + 204, y + 72), (x + 106, y + 84), (x + 374, g - 12), (x + 595, g - 76)])
        o += legend(x, g + 128, ['Shutoff in the house', 'Backflow device'], 230, 10) + legend(x + 250, g + 128, [], 1)
        for i, (s, lx) in enumerate((('Controller and wires', 250), ('One valve per zone', 250), ('Heads', 520))):
            yy = g + 128 + (i % 2) * 40
            o += badge(x + lx + 15, yy + 15, i + 3, r=15) + text(x + lx + 40, yy + 21, s, 18, 600, C['navy'])
        return o
    d.figure(412, draw)


@diagram('drip-system-layout', 'From the faucet to the root')
def _(d):
    def draw(x, y):
        g = y + 250
        o = f'<rect x="{x}" y="{g}" width="736" height="70" fill="{C["soil"]}"/><path d="M{x} {g} H{x+736}" stroke="#65A30D" stroke-width="6"/>'
        o += rect(x, y + 10, 60, 240, '#E7E0D2', '#8A8371', 2, 0) + tube(f'M{x+60} {y+34}H{x+92}', 14, BRS) + rect(x + 74, y + 14, 22, 10, RED, INK, 1.5, 3)
        parts = [('#475569', 34), (BRS, 33), ('#16A34A', 35), ('#0EA5E9', 34), ('#1E293B', 32)]
        yy, pts = y + 42, []
        for k, (c, h) in enumerate(parts):
            o += rect(x + 74, yy, 36, h, c, INK, 2, 5)
            pts.append((x + 134, yy + h / 2)); yy += h + 3
        o += path(f'M{x+92} {yy}V{g-14}H{x+720}', 'none', '#111827', 9)
        for px, big in ((330, 0), (420, 0), (510, 0)):
            o += path(f'M{x+px} {g-4}V{g-70}', 'none', '#4D7C0F', 5) + ''.join(circle(x + px + a, g - b, 13, '#65A30D', '#4D7C0F', 1.5) for a, b in ((-13, 58), (13, 64), (0, 80), (-6, 42)))
            o += drops(x + px + 18, g + 6, 1) + f'<ellipse cx="{x+px+18}" cy="{g+26}" rx="24" ry="16" fill="#7DB8D8" opacity=".55"/>'
        o += path(f'M{x+650} {g-4}V{g-110}', 'none', '#7C5A3A', 13) + ''.join(circle(x + 650 + a, g - b, 32, '#4D7C0F', '#3F6212', 1.5) for a, b in ((-30, 124), (30, 128), (0, 156)))
        for a in (-44, 44): o += drops(x + 650 + a, g + 6, 1) + f'<ellipse cx="{x+650+a}" cy="{g+30}" rx="26" ry="18" fill="#7DB8D8" opacity=".55"/>'
        o += nums(pts) + circle(x + 236, g - 14, 16.5, '#fff') + badge(x + 236, g - 14, 6, r=15)
        o += legend(x, g + 88, ['Timer', 'Backflow preventer', 'Filter, 150 mesh or finer'], 260, 8)
        for i, s in enumerate(('Regulator, 25 psi', 'Tubing adapter', '1/2-inch tubing with emitters')):
            o += badge(x + 315, g + 103 + i * 38, i + 4, r=15) + text(x + 340, g + 109 + i * 38, s, 18, 600, C['navy'])
        return o
    d.figure(454, draw)


@diagram('drip-soil-wetting', 'One emitter in three soils')
def _(d):
    def draw(x, y):
        o = ''
        for i, (n, c, rx, ry, s) in enumerate((('Clay', '#C08457', 104, 50, '3 to 4 feet wide'), ('Loam', '#A98B5E', 76, 72, '2 to 3 feet wide'), ('Sand', '#E9D8A6', 44, 98, '1 to 2 feet wide'))):
            X = x + i * 250
            o += head(X + 118, y + 22, n) + f'<rect x="{X}" y="{y+74}" width="236" height="210" fill="{c}"/>'
            o += f'<ellipse cx="{X+118}" cy="{y+74+ry*.86}" rx="{rx}" ry="{ry}" fill="#38BDF8" opacity=".6"/><rect x="{X}" y="{y+36}" width="236" height="38" fill="#fff"/>'
            o += path(f'M{X} {y+62}H{X+236}', 'none', '#111827', 9) + drops(X + 118, y + 74, 1) + text(X + 118, y + 312, s, 18, 700, C['navy'], 'middle')
        return o
    d.figure(320, draw)


@diagram('leak-sensor-placement', 'Where to put the sensors')
def _(d):
    def draw(x, y):
        o = path(f'M{x+6} {y+92}L{x+220} {y+6}L{x+434} {y+92}', '#CBD5E1') + rect(x + 22, y + 92, 396, 330, '#FBF6EC', '#8A8371', 2, 2)
        for yy in (202, 312): o += f'<path d="M{x+22} {y+yy}H{x+418}" stroke="#8A8371" stroke-width="5"/>'
        o += rect(x + 60, y + 330, 56, 90, '#E2E8F0', INK, 2, 10)                                       # heater
        o += rect(x + 170, y + 356, 60, 62, '#FFFFFF', INK, 2, 6) + circle(x + 200, y + 390, 17, WAT, INK)  # washer
        o += rect(x + 320, y + 404, 60, 18, '#64748B', INK, 1.5, 3) + rect(x + 340, y + 380, 20, 34, GRY, INK, 1.5, 4)  # sump
        o += rect(x + 60, y + 250, 92, 60, '#E7D9C4', INK, 2, 3) + faucet(x + 90, y + 250, 34, 40)       # sink
        o += rect(x + 180, y + 250, 58, 60, '#E2E8F0', INK, 2, 4) + rect(x + 186, y + 257, 46, 8, '#475569', None, 0, 3)  # dishwasher
        o += rect(x + 320, y + 220, 58, 90, '#F1F5F9', INK, 2, 5) + f'<path d="M{x+320} {y+252}H{x+378}" stroke="#334155" stroke-width="2"/>'
        o += rect(x + 90, y + 126, 24, 44, POR, INK, 2, 4) + path(f'M{x+114} {y+160}H{x+156}Q{x+152} {y+186} {x+134} {y+190}V{y+199}H{x+112}Z', POR)
        o += rect(x + 260, y + 158, 80, 42, '#E7D9C4', INK, 2, 3) + faucet(x + 286, y + 158, 30, 34)
        o += nums([(x + 130, y + 404), (x + 246, y + 404), (x + 306, y + 398), (x + 106, y + 292), (x + 252, y + 296), (x + 392, y + 296), (x + 174, y + 186)])
        o += legend(x + 456, y + 34, ['Water heater', 'Washing machine', 'Sump pit', 'Kitchen sink', 'Dishwasher', 'Refrigerator', 'Upstairs bathroom'], 280, 22)
        return o
    d.figure(424, draw)


@diagram('smart-shutoff-position', 'The right order on the pipe')
def _(d):
    def draw(x, y):
        o = ''
        rows = (('City water', [('Meter', '#CBD5E1'), ('Main shutoff', '#FCA5A5'), ('Pressure valve', BRS), ('Smart shutoff', '#7DD3FC'), ('House', '#BBF7D0')]),
                ('Private well', [('Well pump', '#CBD5E1'), ('Pressure tank', '#93C5FD'), ('Filters, softener', '#FDE68A'), ('Smart shutoff', '#7DD3FC'), ('House', '#BBF7D0')]))
        for r, (t, ps) in enumerate(rows):
            Y = y + r * 170
            o += text(x, Y + 20, t, 21, 700, C['navy']) + tube(f'M{x+10} {Y+88}H{x+726}', 14, WAT)
            for i, (n, c) in enumerate(ps):
                X = x + i * 150
                o += rect(X, Y + 44, 136, 88, c, C['navy'] if i == 3 else INK, 3 if i == 3 else 1.8, 10)
                ls = n.split(' ', 1) if ' ' in n else [n]
                for k, s in enumerate(ls): o += text(X + 68, Y + 94 + (k - (len(ls) - 1) / 2) * 25, s, 19, 700, '#0F172A', 'middle')
                if i < 4: o += arrow(X + 135, Y + 88, X + 151, Y + 88, BLU, 4)
        return o
    d.figure(304, draw)


@diagram('relief-valve-cutaway', 'Inside a T&P relief valve')
def _(d):
    def draw(x, y):
        o = rect(x, y + 206, 330, 210, '#E2E8F0', INK, 2, 16) + f'<rect x="{x+14}" y="{y+226}" width="302" height="180" fill="{HOTW}" opacity=".75"/>'
        o += rect(x + 118, y + 60, 84, 150, BRS, INK, 2, 8) + rect(x + 138, y + 78, 44, 88, '#FFFFFF', '#7C5A1E', 1.5, 4)
        o += path(''.join(f'{"M" if k == 0 else "L"}{x+(142 if k % 2 == 0 else 178)} {y+84+k*9}' for k in range(8)), 'none', '#475569', 4)
        o += rect(x + 136, y + 152, 48, 12, RUB, INK, 1.5, 3) + rect(x + 154, y + 164, 12, 160, COP, INK, 1.5, 5)
        o += rect(x + 152, y + 36, 16, 28, GRY, INK, 1.5, 3) + path(f'M{x+160} {y+42}L{x+96} {y+18}', 'none', INK, 13) + path(f'M{x+160} {y+42}L{x+96} {y+18}', 'none', GRY, 9)
        o += tube(f'M{x+202} {y+182}H{x+352}V{y+396}', 26, '#E7D3B1') + drops(x + 352, y + 424, 3)
        for px, py, ty, s in ((104, 22, 24, 'Test lever'), (178, 102, 78, 'Spring: gives way at about 150 psi'), (182, 158, 144, 'Rubber seat: where grit makes it drip'), (352, 250, 222, 'Discharge pipe: runs down, never plugged'), (160, 290, 300, 'Probe in the hot water: opens the valve at 210°F'), (290, 370, 384, 'Hot water at the top of the tank')):
            o += tag(x + px, y + py, x + 440, y + ty, s, 290)
        return o
    d.figure(436, draw)


@diagram('dip-tube-good-broken', 'Whole tube, broken tube')
def _(d):
    def draw(x, y):
        o = ''
        for i in (0, 1):
            X = x + i * 378
            o += panel(X, y, 358, 432) + head(X + 179, y + 32, 'Good: hot stays on top' if i == 0 else 'Broken: cold mixes in', GRN if i == 0 else RED)
            tx, ty = X + 84, y + 100
            o += tube(f'M{tx+50} {y+54}V{ty+6}', 16, WAT) + tube(f'M{tx+140} {y+54}V{ty+6}', 16, HOTW)
            o += rect(tx, ty, 190, 252, '#E2E8F0', INK, 2, 20)
            if i == 0:
                o += f'<rect x="{tx+12}" y="{ty+14}" width="166" height="150" fill="#FCA5A5" opacity=".85"/><rect x="{tx+12}" y="{ty+164}" width="166" height="74" fill="{WAT}" opacity=".9"/>'
                o += tube(f'M{tx+50} {ty+10}V{ty+200}', 12, '#FFFFFF') + arrow(tx + 50, ty + 30, tx + 50, ty + 190, BLU, 3.5) + arrow(tx + 62, ty + 214, tx + 150, ty + 214, BLU, 4)
                o += arrow(tx + 140, ty + 110, tx + 140, ty + 24, RED, 4) + text(tx + 110, ty + 142, 'Hot', 19, 700, INK, 'middle') + text(tx + 128, ty + 192, 'Cold', 19, 700, INK, 'middle')
                o += cap(X + 179, y + 366, 'Cold water comes in at the bottom.', 320)
            else:
                o += f'<rect x="{tx+12}" y="{ty+14}" width="166" height="224" fill="#FBD5B5"/>'
                o += tube(f'M{tx+50} {ty+10}V{ty+44}', 12, '#FFFFFF') + polyarrow([(tx + 50, ty + 60), (tx + 95, ty + 78), (tx + 138, ty + 28)], BLU, 4)
                o += path(f'M{tx+40} {ty+214}l42 8', 'none', '#FFFFFF', 11) + ''.join(rect(tx + a, ty + b, 9, 6, '#FFFFFF', '#64748B', 1.2, 1) for a, b in ((60, 120), (110, 150), (90, 100), (140, 190), (130, 110), (36, 170)))
                o += text(tx + 95, ty + 178, 'Lukewarm', 19, 700, INK, 'middle')
                o += cap(X + 179, y + 366, 'Cold water goes straight to the hot outlet. White bits break off.', 320)
        return o
    d.figure(432, draw)


@diagram('instant-hot-water-three-types', 'Three machines under the sink')
def _(d):
    def draw(x, y):
        o = ''
        for i, (n, s) in enumerate((('Dispenser', '2/3 gallon at about 200°F, own small tap'), ('Mini tank', '2.5 to 7 gallons on the hot line'), ('Tankless', 'Heats while water flows, heavy cable'))):
            X = x + i * 250
            o += head(X + 118, y + 20, n) + cabinet(X + 8, y + 136, 220, 200) + faucet(X + 120, y + 122, 60, 74)
            if i == 0:
                o += path(f'M{X+66} {y+122}V{y+88}q0 -14 22 -12', 'none', INK, 9) + path(f'M{X+66} {y+122}V{y+88}q0 -14 22 -12', 'none', '#CBD5E1', 6)
                o += rect(X + 34, y + 186, 74, 92, '#F1F5F9', INK, 2, 10) + text(X + 71, y + 238, '200°F', 18, 700, RED, 'middle') + path(f'M{X+66} {y+136}V{y+186}', 'none', RED, 5)
                o += rect(X + 180, y + 220, 26, 34, '#FFFFFF', INK, 1.5, 4) + path(f'M{X+108} {y+252}Q{X+150} {y+276} {X+180} {y+238}', 'none', INK, 3) + tube(f'M{X+86} {y+334}V{y+280}', 7, WAT)
            elif i == 1:
                o += rect(X + 40, y + 210, 106, 116, '#F1F5F9', INK, 2, 12) + tube(f'M{X+70} {y+210}V{y+180}H{X+112}V{y+136}', 8, HOTW) + tube(f'M{X+170} {y+334}V{y+190}H{X+118}V{y+210}', 8, WAT)
                o += rect(X + 146, y + 224, 16, 12, BRS, INK, 1.5, 2) + text(X + 93, y + 276, '2.5 gal', 18, 700, INK, 'middle')
            else:
                o += rect(X + 60, y + 196, 110, 62, '#F1F5F9', INK, 2, 6) + text(X + 115, y + 234, '240 V', 18, 700, INK, 'middle') + tube(f'M{X+90} {y+196}V{y+168}H{X+112}V{y+136}', 8, HOTW) + tube(f'M{X+90} {y+334}V{y+260}', 8, WAT)
                o += path(f'M{X+150} {y+258}V{y+300}H{X+228}', 'none', '#111827', 8)
            o += cap(X + 118, y + 346, s, 226, 17)
        return o
    d.figure(398, draw)


@diagram('outdoor-tankless-wall', 'What belongs on the wall')
def _(d):
    def draw(x, y):
        g = y + 420
        o = rect(x, y, 440, 420, '#E7D9C4', '#8A8371', 2, 0) + ''.join(f'<path d="M{x} {y+k*28}H{x+440}" stroke="#CDBB9C" stroke-width="1.5"/>' for k in range(1, 15))
        o += f'<rect x="{x}" y="{g}" width="440" height="28" fill="{C["soil"]}"/><path d="M{x} {g} H{x+440}" stroke="#65A30D" stroke-width="6"/>'
        o += rect(x + 150, y + 60, 130, 180, '#F1F5F9', INK, 2, 8) + rect(x + 176, y + 80, 78, 34, '#475569', INK, 1.5, 4) + ''.join(f'<path d="M{x+182} {y+88+k*7}H{x+248}" stroke="#CBD5E1" stroke-width="2"/>' for k in range(4))
        for px, c in ((180, WAT), (215, HOTW)):
            o += tube(f'M{x+px} {y+240}V{y+350}', 26, '#475569') + path(f'M{x+px} {y+262}V{y+340}', 'none', '#F97316', 4, ' stroke-dasharray="9 7"') + tube(f'M{x+px} {y+240}V{y+262}', 10, c)
            o += rect(x + px - 12, y + 250, 24, 16, BRS, INK, 1.5, 3) + tube(f'M{x+px} {y+350}V{y+362}', 10, c)
        o += tube(f'M{x+256} {y+240}V{y+390}H{x+360}V{g-2}', 12, '#FACC15') + rect(x + 246, y + 296, 22, 16, RED, INK, 1.5, 3)
        o += rect(x + 60, y + 190, 36, 48, '#CBD5E1', INK, 2, 4) + path(f'M{x+96} {y+214}Q{x+124} {y+232} {x+150} {y+214}', 'none', INK, 4)
        o += rect(x + 340, y + 50, 78, 98, '#BAE6FD', '#FFFFFF', 6, 0) + arrow(x + 284, y + 90, x + 334, y + 90, RED, 3) + arrow(x + 332, y + 104, x + 284, y + 104, RED, 3)
        o += nums([(x + 215, y + 160), (x + 152, y + 316), (x + 146, y + 262), (x + 286, y + 330), (x + 78, y + 170), (x + 310, y + 74)])
        o += legend(x + 464, y + 14, ['Heater with the vent in its cover', 'Pipes with heat cable under insulation', 'Service valves for draining and descaling', 'Gas line with shutoff', 'GFCI outlet in a rain cover', 'Clear space to windows, as in the manual'], 272, 18)
        return o
    d.figure(450, draw)


@diagram('water-heater-electric-parts', 'Inside an electric water heater')
def _(d):
    def draw(x, y):
        o = tube(f'M{x+90} {y+4}V{y+40}', 14, WAT) + tube(f'M{x+190} {y+4}V{y+40}', 14, HOTW)
        o += rect(x + 40, y + 36, 200, 370, '#E2E8F0', INK, 2, 22) + f'<rect x="{x+54}" y="{y+52}" width="172" height="200" fill="#FCA5A5" opacity=".8"/><rect x="{x+54}" y="{y+252}" width="172" height="140" fill="{WAT}" opacity=".85"/>'
        for yy in (140, 300):
            o += path(f'M{x+236} {y+yy}H{x+110}q-14 10 0 20H{x+236}', 'none', INK, 9) + path(f'M{x+236} {y+yy}H{x+110}q-14 10 0 20H{x+236}', 'none', COP, 6)
            o += rect(x + 232, y + yy - 34, 30, 78, '#F8F0DC', INK, 2, 4) + rect(x + 238, y + yy - 28, 18, 26, '#475569', INK, 1.5, 2)
        o += circle(x + 247, y + 164, 6, RED, INK, 1.5) + path(f'M{x+262} {y+120}H{x+330}V{y+60}', 'none', '#111827', 6) + path(f'M{x+262} {y+120}H{x+276}V{y+290}H{x+262}', 'none', '#111827', 4)
        o += rect(x + 300, y + 8, 62, 56, '#CBD5E1', INK, 2, 5) + rect(x + 310, y + 18, 18, 36, '#334155', INK, 1.5, 2) + rect(x + 334, y + 18, 18, 36, '#334155', INK, 1.5, 2)
        for px, py, ty, s in ((352, 36, 26, 'Double breaker, usually 30 amps'), (256, 116, 104, 'Upper thermostat with high-limit switch'), (253, 164, 164, 'Red reset button'), (130, 150, 224, 'Upper element, 240 volts'), (256, 278, 288, 'Lower thermostat'), (130, 310, 348, 'Lower element: often fails first, sediment buries it')):
            o += tag(x + px, y + py, x + 430, y + ty, s, 300)
        return o
    d.figure(410, draw)


@diagram('whole-house-humidifier-flow', 'Bypass humidifier on a furnace')
def _(d):
    def draw(x, y):
        o = rect(x + 150, y + 180, 150, 230, '#CBD5E1', INK, 2, 6) + text(x + 225, y + 330, 'Furnace', 20, 700, INK, 'middle')
        o += rect(x + 165, y + 10, 120, 172, '#FDE2D2', INK, 2, 2) + arrow(x + 200, y + 176, x + 200, y + 26, '#EA580C', 6) + arrow(x + 250, y + 176, x + 250, y + 26, '#EA580C', 6)
        o += rect(x + 10, y + 10, 76, 400, '#DBEAFE', INK, 2, 2) + arrow(x + 48, y + 30, x + 48, y + 350, BLU, 6) + rect(x + 84, y + 350, 70, 54, '#DBEAFE', INK, 2, 0) + arrow(x + 90, y + 378, x + 146, y + 378, BLU, 5)
        o += rect(x + 284, y + 48, 84, 118, '#F1F5F9', INK, 2, 6) + rect(x + 300, y + 66, 26, 82, '#94A3B8', INK, 1.5, 2) + ''.join(f'<path d="M{x+300} {y+74+k*10}l26 5" stroke="#E2E8F0" stroke-width="2"/>' for k in range(8))
        o += drops(x + 313, y + 62, 2) + tube(f'M{x+392} {y+410}V{y+36}H{x+314}V{y+48}', 8, WAT) + rect(x + 380, y + 120, 24, 24, BRS, INK, 1.5, 4)
        o += tube(f'M{x+340} {y+166}V{y+406}', 10, '#E2E8F0') + arrow(x + 340, y + 220, x + 340, y + 300, '#64748B', 3)
        for px, py, ty, s in ((250, 24, 22, 'Warm supply air to the rooms'), (313, 100, 84, 'Wet pad: warm air takes up vapor'), (392, 132, 162, 'Water valve, opened by the humidistat'), (340, 330, 262, 'Drain: carries unused water and minerals away'), (48, 390, 356, 'Return air from the house')):
            o += tag(x + px, y + py, x + 462, y + ty, s, 270)
        return o
    d.figure(416, draw)


@diagram('humidifier-types-how-they-work', 'What each type puts in the air')
def _(d):
    def draw(x, y):
        o = ''
        for i, (n, s) in enumerate((('Ultrasonic', 'Tiny drops, with all the minerals'), ('Evaporative', 'Only vapor. Minerals stay in the wick'), ('Warm mist', 'Clean steam. Hot water inside'))):
            X = x + i * 250
            o += head(X + 118, y + 20, n) + rect(X + 38, y + 150, 160, 150, '#F1F5F9', INK, 2, 16) + f'<rect x="{X+50}" y="{y+220}" width="136" height="70" rx="6" fill="{WAT}"/>'
            if i == 0:
                o += rect(X + 94, y + 280, 48, 9, '#475569', INK, 1.5, 3) + ''.join(path(f'M{X+100+k*18} {y+274}q-8 -8 0 -16q8 -8 0 -16', 'none', BLU, 2.5) for k in range(3))
                for k in range(26):
                    a, b = X + 118 + ((k * 37) % 100 - 50) * (0.35 + k / 26), y + 146 - k * 3.6
                    o += circle(a, b, 4, '#7DD3FC') + (circle(a + 6, b - 3, 2.4, '#94A3B8', '#64748B', .8) if k % 2 else '')
            elif i == 1:
                o += rect(X + 104, y + 172, 28, 112, '#E9D8A6', INK, 1.5, 3) + ''.join(circle(X + 110 + (k * 7) % 18, y + 184 + k * 11, 2.4, '#94A3B8', '#64748B', .8) for k in range(9))
                o += circle(X + 72, y + 190, 17, '#E2E8F0', INK) + path(f'M{X+60} {y+190}h24M{X+72} {y+178}v24', 'none', INK, 3) + arrow(X + 92, y + 190, X + 104, y + 190, BLU, 3)
                o += ''.join(path(f'M{X+146+k*14} {y+186}q12 -40 -4 -72q-8 -20 4 -44', 'none', '#93C5FD', 3, ' stroke-dasharray="4 7"') for k in range(3))
            else:
                o += path(f'M{X+70} {y+280}h96', 'none', RED, 7) + ''.join(circle(X + 80 + k * 15, y + 262 - (k * 13) % 28, 5, '#FFFFFF', '#38BDF8', 1.5) for k in range(6))
                o += ''.join(path(f'M{X+98+k*20} {y+144}q-12 -16 0 -32q12 -16 0 -34', 'none', '#CBD5E1', 6) for k in range(3))
            o += cap(X + 118, y + 312, s, 226, 18, 600)
        return o
    d.figure(370, draw)


@diagram('water-cooler-types', 'Four kinds of water cooler')
def _(d):
    def draw(x, y):
        o = ''
        jug = lambda a, b, w=66, h=88: rect(a, b, w, h, '#93C5FD', INK, 2, 12)
        for i, n in enumerate(('Top-load', 'Bottom-load', 'Countertop', 'Bottleless')):
            X = x + i * 187
            f = y + 336
            if i == 2:
                o += rect(X + 6, y + 246, 162, 90, '#E7D9C4', '#8A8371', 2, 3)
                f = y + 246
                o += jug(X + 60, f - 172, 54, 66) + rect(X + 48, f - 108, 78, 108, '#F1F5F9', INK, 2, 8)
                tx, ty = X + 62, f - 72
            else:
                o += (jug(X + 52, y + 40) if i == 0 else '') + rect(X + 38, y + (124 if i == 0 else 84), 94, 336 - (124 if i == 0 else 84), '#F1F5F9', INK, 2, 8)
                tx, ty = X + 62, y + (168 if i == 0 else 128)
                if i == 1: o += rect(X + 46, y + 218, 78, 108, '#FBF6EC', '#94A3B8', 1.5, 4) + jug(X + 58, y + 236, 54, 84) + path(f'M{X+85} {y+236}V{y+206}', 'none', INK, 5)
                if i == 3: o += tube(f'M{X+132} {y+304}H{X+170}V{y+110}', 7, WAT) + rect(X + 60, y + 224, 26, 78, '#BBF7D0', INK, 1.5, 6) + rect(X + 92, y + 224, 26, 78, '#BBF7D0', INK, 1.5, 6) + circle(X + 170, y + 200, 9, BRS, INK, 1.5)
            o += rect(tx - 10, ty - 14, 70, 50, '#475569', INK, 1.5, 4) + rect(tx + 2, ty - 6, 12, 18, RED, INK, 1.2, 2) + rect(tx + 34, ty - 6, 12, 18, '#2563EB', INK, 1.2, 2)
            o += text(X + 86, y + 366, n, 20, 700, C['navy'], 'middle') + cap(X + 86, y + 376, ('Lift 42 pounds', 'Pump lifts the water', 'Small, weaker cooling', 'Water line and filters')[i], 178, 17)
        return o
    d.figure(424, draw)


@diagram('faucet-install-parts', 'Above and below the deck')
def _(d):
    def draw(x, y):
        o = rect(x + 10, y + 130, 390, 20, '#CBD5E1', INK, 2, 3) + rect(x + 10, y + 150, 390, 250, '#FBF6EC', '#8A8371', 2, 2)
        o += path(f'M{x+190} {y+150}V{y+232}H{x+392}V{y+150}', '#E2E8F0') + faucet(x + 110, y + 126, 130, 96)
        o += rect(x + 80, y + 124, 60, 7, RUB, INK, 1.5, 2) + rect(x + 102, y + 130, 16, 52, GRY, INK, 1.5, 2) + rect(x + 84, y + 154, 52, 8, RUB, INK, 1.5, 2) + rect(x + 88, y + 164, 44, 14, BRS, INK, 1.5, 3)
        o += path(f'M{x+106} {y+182}Q{x+90} {y+270} {x+48} {y+342}', 'none', RED, 6) + path(f'M{x+114} {y+182}Q{x+124} {y+270} {x+160} {y+342}', 'none', '#2563EB', 6)
        o += path(f'M{x+110} {y+182}Q{x+100} {y+372} {x+122} {y+372}Q{x+146} {y+372} {x+118} {y+182}', 'none', '#475569', 4) + rect(x + 106, y + 300, 26, 32, '#64748B', INK, 2, 5)
        for px in (48, 160): o += rect(x + px - 13, y + 340, 26, 18, BRS, INK, 1.5, 3) + rect(x + px - 7, y + 358, 14, 42, WAT, INK, 1.5, 2)
        for px, py, ty, s in ((236, 62, 28, 'Pull-down spray head'), (110, 127, 82, 'Gasket or deck plate, on a clean deck'), (128, 171, 152, 'Washer and mounting nut, reached with a basin wrench'), (120, 316, 238, 'Weight: pulls the spray hose back'), (160, 334, 306, 'Supply hoses: hot left, cold right'), (160, 350, 372, 'Stop valves, 3/8-inch compression')):
            o += tag(x + px, y + py, x + 440, y + ty, s, 290)
        return o
    d.figure(404, draw)


@diagram('faucet-hole-patterns', 'Count the holes from below')
def _(d):
    def draw(x, y):
        o = ''
        for i, (n, hs, dim, s) in enumerate((('One hole', (118,), None, 'Single-handle faucet'), ('Three holes', (73, 118, 163), '4 inches', 'Small bath faucet, or one-hole with plate'), ('Three or four holes', (38, 98, 158, 212), '8 inches', 'Widespread or kitchen. Fourth hole: sprayer'))):
            X = x + i * 250
            o += head(X + 118, y + 20, n) + rect(X, y + 36, 236, 190, '#E2E8F0', INK, 2, 12) + rect(X + 18, y + 112, 200, 98, '#FFFFFF', '#94A3B8', 2, 24)
            for k, h in enumerate(hs): o += circle(X + h, y + 78, 14, '#1E293B') if not (i == 2 and k == 3) else circle(X + h, y + 78, 13, '#FFFFFF', '#1E293B', 2.5)
            if dim:
                a, b = X + hs[0], X + hs[2]
                o += arrow((a + b) / 2, y + 128, a, y + 128, RED, 2.5) + arrow((a + b) / 2, y + 128, b, y + 128, RED, 2.5) + text((a + b) / 2, y + 156, dim, 18, 700, RED, 'middle')
            o += cap(X + 118, y + 236, s, 226, 18, 600)
        return o
    d.figure(292, draw)


@diagram('floor-drain-cross-section', 'Below the grate')
def _(d):
    def draw(x, y):
        o = f'<rect x="{x}" y="{y+90}" width="440" height="300" fill="{C["soil"]}"/>' + rect(x, y + 60, 100, 46, '#CBD5E1', INK, 2, 0) + rect(x + 260, y + 60, 180, 46, '#CBD5E1', INK, 2, 0)
        o += path(f'M{x+100} {y+62}H{x+260}L{x+236} {y+160}H{x+206}V{y+180}H{x+154}V{y+160}H{x+124}Z', '#94A3B8') + path(f'M{x+112} {y+66}H{x+248}L{x+228} {y+152}H{x+134}Z', '#FFFFFF')
        o += tube(f'M{x+180} {y+170}V{y+270}Q{x+180} {y+316} {x+226} {y+316}Q{x+272} {y+316} {x+272} {y+270}V{y+252}H{x+430}', 38, '#FFFFFF')
        o += path(f'M{x+180} {y+240}V{y+270}Q{x+180} {y+316} {x+226} {y+316}Q{x+272} {y+316} {x+272} {y+270}V{y+262}', 'none', WAT, 36)
        o += tube(f'M{x+240} {y+134}H{x+330}V{y+238}', 26, '#FFFFFF') + rect(x + 224, y + 118, 18, 32, BRS, INK, 2, 3)
        o += rect(x + 108, y + 58, 144, 10, '#475569', INK, 1.5, 2) + ''.join(f'<rect x="{x+118+k*17}" y="{y+59}" width="8" height="8" fill="#fff"/>' for k in range(8))
        o += arrow(x + 340, y + 252, x + 424, y + 252, '#64748B', 4) + polyarrow([(x + 60, y + 30), (x + 150, y + 30), (x + 168, y + 54)], BLU, 4)
        for px, py, ty, s in ((240, 62, 34, 'Grate, level with the floor'), (150, 120, 98, 'Bowl: collects dirt and lint'), (233, 128, 158, 'Cleanout plug: way around the trap. Must stay closed'), (400, 252, 240, 'To the sewer, septic tank or sump'), (216, 314, 316, 'Water in the trap blocks sewer gas')):
            o += tag(x + px, y + py, x + 470, y + ty, s, 262)
        return o
    d.figure(394, draw)


@diagram('fridge-water-line-route', 'From the sink to the fridge')
def _(d):
    def draw(x, y):
        o = rect(x, y + 130, 470, 16, '#CBD5E1', INK, 2, 3) + rect(x + 6, y + 146, 220, 180, '#FBF6EC', '#8A8371', 2, 2) + rect(x + 226, y + 146, 238, 180, '#F1E8D8', '#8A8371', 2, 2) + faucet(x + 96, y + 126, 70, 84)
        o += rect(x + 510, y + 20, 160, 306, '#F1F5F9', INK, 2, 10) + f'<path d="M{x+510} {y+130}H{x+670}" stroke="#334155" stroke-width="2.5"/>' + rect(x + 524, y + 60, 8, 54, GRY, INK, 1.2, 3) + rect(x + 524, y + 146, 8, 70, GRY, INK, 1.2, 3)
        o += tube(f'M{x+96} {y+326}V{y+254}', 12, WAT) + path(f'M{x+96} {y+252}V{y+146}', 'none', '#2563EB', 6) + rect(x + 82, y + 240, 28, 24, BRS, INK, 2, 4) + rect(x + 110, y + 246, 22, 12, BRS, INK, 1.5, 2) + rect(x + 116, y + 230, 10, 16, RED, INK, 1.2, 2)
        o += path(f'M{x+132} {y+252}Q{x+160} {y+300} {x+230} {y+304}H{x+684}', 'none', '#0369A1', 6)
        o += ''.join(f'<ellipse cx="{x+696}" cy="{y+278-k*16}" rx="22" ry="9" fill="none" stroke="#0369A1" stroke-width="4"/>' for k in range(4)) + path(f'M{x+684} {y+304}q28 -4 28 -26', 'none', '#0369A1', 5) + path(f'M{x+690} {y+222}V{y+190}H{x+672}', 'none', '#0369A1', 5) + rect(x + 662, y + 180, 14, 20, BRS, INK, 1.5, 2)
        o += nums([(x + 60, y + 252), (x + 146, y + 224), (x + 226, y + 278), (x + 700, y + 160)])
        o += legend(x, y + 344, ['Cold pipe with a tee', 'Quarter-turn shutoff'], 330, 10)
        for i, s in enumerate(('Tube through low holes in the cabinets', '6 to 8 feet of coil, so it can roll out')):
            o += badge(x + 355, y + 359 + i * 40, i + 3, r=15) + text(x + 380, y + 365 + i * 40, s, 18, 600, C['navy'])
        return o
    d.figure(424, draw)


@diagram('washer-connections', 'Behind the washing machine')
def _(d):
    def draw(x, y):
        o = rect(x + 90, y + 10, 200, 92, '#FFFFFF', INK, 2, 6)
        for px, c in ((130, RED), (180, '#2563EB')):
            o += rect(x + px - 12, y + 36, 24, 24, BRS, INK, 1.5, 4) + rect(x + px - 20, y + 26, 40, 9, c, INK, 1.5, 3) + rect(x + px - 9, y + 62, 18, 32, COP, INK, 1.5, 4)
        o += circle(x + 250, y + 62, 17, '#1E293B')
        o += rect(x + 60, y + 190, 280, 210, '#E2E8F0', INK, 2, 10) + rect(x + 34, y + 400, 332, 16, '#94A3B8', INK, 2, 4)
        o += path(f'M{x+130} {y+94}C{x+120} {y+150} {x+112} {y+170} {x+112} {y+214}', 'none', INK, 13) + path(f'M{x+130} {y+94}C{x+120} {y+150} {x+112} {y+170} {x+112} {y+214}', 'none', '#FCA5A5', 9)
        o += path(f'M{x+180} {y+94}C{x+184} {y+150} {x+166} {y+170} {x+166} {y+214}', 'none', INK, 13) + path(f'M{x+180} {y+94}C{x+184} {y+150} {x+166} {y+170} {x+166} {y+214}', 'none', '#93C5FD', 9)
        for px in (112, 166): o += rect(x + px - 15, y + 212, 30, 20, BRS, INK, 1.5, 4)
        o += path(f'M{x+280} {y+350}V{y+80}Q{x+280} {y+44} {x+250} {y+54}V{y+66}', 'none', INK, 17) + path(f'M{x+280} {y+350}V{y+80}Q{x+280} {y+44} {x+250} {y+54}V{y+66}', 'none', '#CBD5E1', 13)
        o += rect(x + 366, y + 404, 26, 9, '#94A3B8', INK, 1.5, 2)
        for px, py, ty, s in ((250, 62, 26, 'Drain opening in the outlet box'), (192, 48, 78, 'Hot and cold valves: close after use'), (189, 80, 130, 'Water hammer arrestors'), (170, 160, 182, 'Supply hoses: replace every 3 to 5 years'), (170, 222, 248, 'Inlet screens and water inlet valve'), (284, 290, 314, 'Drain hose'), (386, 408, 366, 'Pan with its own drain')):
            o += tag(x + px, y + py, x + 440, y + ty, s, 290)
        return o
    d.figure(420, draw)
