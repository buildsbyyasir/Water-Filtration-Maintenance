"""Batch 19 diagrams: 21 kitchen, laundry, fixture and well-service pages, Dec 24, 2026. Part 2: drawings."""
from reg import diagram
from lib import C, INNER, rect, circle, text, tblock, arrow, polyarrow, badge
from art import house, drops, faucet
from specs_b14 import path, tube, tag, POR, WAT, GRY, RUB, BRS, WALL, INK
from specs_b17 import cap, head, panel, legend, nums, cabinet, RED, BLU, GRN, HOTW, COP

STL, DRN = '#E2E8F0', '#C9B79C'


def line(x1, y1, x2, y2, c=INK, w=2, dash=''):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'


def label(x, y, s, a='middle', size=18, fill=None):
    return text(x, y, s, size, 600, fill or C['navy'], a)


def counter(x, y, w):
    return rect(x, y, w, 16, '#CBD5E1', INK, 2, 3)


def disposal(x, y, w=78, h=116):
    return (rect(x + w / 2 - 20, y - 14, 40, 16, GRY, INK, 1.8, 3) + rect(x, y, w, h, '#64748B', INK, 2, 14)
            + rect(x + 8, y + 10, w - 16, 26, '#94A3B8', None, 0, 6) + rect(x + 10, y + h - 34, w - 20, 20, '#475569', None, 0, 4))


def dishw(x, y, w=190, h=230, water=0):
    o = rect(x, y, w, h, '#F1F5F9', INK, 2.2, 6) + rect(x + 12, y + 14, w - 24, h - 56, '#FFFFFF', '#64748B', 1.6, 5)
    if water: o += rect(x + 13.5, y + h - 43 - water, w - 27, water, WAT, None, 0, 2)
    o += line(x + 22, y + 74, x + w - 22, y + 74, '#64748B', 3) + line(x + 22, y + h - 74, x + w - 22, y + h - 74, '#64748B', 3)
    return o


def washer(x, y, w=190, h=236, level=36):
    return (rect(x, y, w, h, '#F8FAFC', INK, 2.2, 8) + rect(x + 10, y + 10, w - 20, 26, STL, '#64748B', 1.4, 4)
            + circle(x + w / 2, y + 126, 72, STL, INK, 2) + circle(x + w / 2, y + 126, 56, '#FFFFFF', '#64748B', 1.6)
            + f'<path d="M{x+w/2-50} {y+126+(56-level)*.62:.0f} A56 56 0 0 0 {x+w/2+50} {y+126+(56-level)*.62:.0f} Z" fill="{WAT}"/>')


@diagram('dishwasher-drain-path', 'The way out of the dishwasher')
def _(d):
    def draw(x, y):
        o = counter(x, y + 30, 480) + dishw(x + 10, y + 60, water=26)
        o += rect(x + 80, y + 236, 50, 14, GRY, INK, 1.6, 3) + circle(x + 105, y + 270, 14, BRS, INK, 2)
        o += tube(f'M{x+118} {y+272}H{x+222}V{y+66}Q{x+222} {y+56} {x+234} {y+56}H{x+262}Q{x+274} {y+56} {x+274} {y+68}V{y+150}H{x+308}', 9, DRN)
        o += path(f'M{x+296} {y+46}H{x+410}L{x+400} {y+104}H{x+306}Z', '#FFFFFF') + disposal(x + 312, y + 120)
        o += tube(f'M{x+392} {y+206}H{x+424}V{y+260}Q{x+424} {y+282} {x+442} {y+282}Q{x+458} {y+282} {x+458} {y+262}V{y+236}H{x+484}', 15, DRN)
        o += nums([(x + 62, y + 236), (x + 105, y + 304), (x + 196, y + 180), (x + 248, y + 82), (x + 290, y + 172), (x + 351, y + 262), (x + 442, y + 312)])
        return o + legend(x + 520, y + 24, ['Filter', 'Drain pump', 'Drain hose', 'High loop', 'Dishwasher inlet, with a plug when new', 'Garbage disposal', 'Trap'], 214, 13)
    d.figure(332, draw)


@diagram('dishwasher-air-gap-high-loop', 'Two ways to stop backflow')
def _(d):
    def draw(x, y):
        o = ''
        for i in (0, 1):
            X = x + i * 378
            o += panel(X, y, 358, 348) + head(X + 179, y + 30, 'High loop' if i == 0 else 'Air gap')
            o += counter(X + 14, y + 96, 330) + path(f'M{X+206} {y+112}H{X+330}L{X+318} {y+164}H{X+218}Z', '#FFFFFF') + disposal(X + 228, y + 180, 72, 104)
            if i == 0:
                o += tube(f'M{X+20} {y+300}H{X+90}V{y+134}Q{X+90} {y+122} {X+102} {y+122}H{X+146}Q{X+158} {y+122} {X+158} {y+134}V{y+214}H{X+226}', 10, DRN)
                o += rect(X + 112, y + 113, 24, 18, GRN, INK, 1.4, 3) + arrow(X + 58, y + 278, X + 58, y + 150, BLU, 4)
                o += tag(X + 124, y + 124, X + 24, y + 70, 'Strap at the highest point', 240)
            else:
                o += rect(X + 122, y + 62, 34, 36, STL, INK, 2, 8)
                o += tube(f'M{X+20} {y+300}H{X+90}V{y+150}Q{X+90} {y+138} {X+102} {y+138}H{X+130}V{y+114}', 9, DRN) + tube(f'M{X+149} {y+114}V{y+214}H{X+226}', 13, DRN)
                o += arrow(X + 58, y + 278, X + 58, y + 150, BLU, 4) + tag(X + 154, y + 74, X + 172, y + 66, 'Cap with open air inside', 180)
            o += cap(X + 179, y + 312, 'Hose tied under the counter.' if i == 0 else 'Water falls through open air.', 330)
        return o
    d.figure(348, draw)


@diagram('dishwasher-float-and-fill', 'The float decides')
def _(d):
    def draw(x, y):
        o = ''
        for i in (0, 1):
            X = x + i * 378; up = i * 26
            o += panel(X, y, 358, 322) + head(X + 179, y + 30, 'Float down: water comes' if i == 0 else 'Float up: valve shuts', BLU if i == 0 else RED)
            o += path(f'M{X+30} {y+70}V{y+186}H{X+330}V{y+70}', 'none', INK, 3)
            o += rect(X + 32, y + (170 if i == 0 else 128), 296, 15 if i == 0 else 56, WAT, None, 0, 0)
            o += rect(X + 70, y + 132 - up, 54, 34, '#FDE68A', INK, 2, 10) + rect(X + 92, y + 166 - up, 10, 44, '#FDE68A', INK, 1.6, 2)
            o += rect(X + 74, y + 212, 46, 20, '#475569', INK, 1.4, 3) + label(X + 97, y + 256, 'Switch')
            o += tube(f'M{X+330} {y+240}H{X+250}V{y+190}', 11, WAT if i == 0 else '#FFFFFF') + rect(X + 262, y + 226, 40, 28, BRS, INK, 2, 4) + label(X + 282, y + 280, 'Inlet valve')
            if i == 0: o += arrow(X + 250, y + 182, X + 250, y + 128, BLU, 5)
            else: o += path(f'M{X+270} {y+230}L{X+294} {y+250}M{X+294} {y+230}L{X+270} {y+250}', 'none', RED, 4)
            o += cap(X + 179, y + 296, 'Moves freely by hand.' if i == 0 else 'Food below it does the same.', 330)
        return o
    d.figure(322, draw)


@diagram('dishwasher-spray-pattern', 'One pan can shade half the rack')
def _(d):
    def draw(x, y):
        o = rect(x + 10, y + 8, 470, 330, '#F1F5F9', INK, 2.4, 8) + rect(x + 26, y + 24, 438, 292, '#FFFFFF', '#64748B', 1.6, 5)
        for yy in (150, 268): o += line(x + 44, y + yy, x + 446, y + yy, '#64748B', 3)
        for k, xx in enumerate((70, 100, 130, 330, 360, 390, 420)): o += path(f'M{x+xx} {y+262}V{y+200}', 'none', '#0F766E', 6)
        o += rect(x + 196, y + 186, 96, 78, '#94A3B8', INK, 2, 6) + label(x + 244, y + 232, 'Pan', fill='#FFFFFF')
        for xx in (70, 130, 190, 300, 360, 420): o += path(f'M{x+xx-18} {y+112}H{x+xx+18}L{x+xx+12} {y+144}H{x+xx-12}Z', '#FEF3C7', '#B45309', 1.6)
        for yy in (164, 286): o += rect(x + 60, y + yy, 374, 10, STL, INK, 1.6, 5) + circle(x + 247, y + yy + 5, 9, GRY, INK, 1.6)
        for xx in (80, 120, 160, 320, 360, 400): o += arrow(x + xx, y + 282, x + xx + 8, y + 190, BLU, 3)
        for xx in (90, 150, 340, 400): o += arrow(x + xx, y + 162, x + xx + 4, y + 82, BLU, 3)
        o += path(f'M{x+206} {y+280}L{x+240} {y+262}M{x+284} {y+280}L{x+252} {y+262}', 'none', RED, 3)
        o += rect(x + 200, y + 34, 92, 52, '#FEE2E2', RED, 1.6, 6) + label(x + 246, y + 66, 'Dry spot', fill=RED)
        o += nums([(x + 50, y + 291), (x + 50, y + 169), (x + 306, y + 206), (x + 306, y + 58)])
        return o + legend(x + 508, y + 40, ['Lower arm: pushes water up', 'Upper arm: feeds the top rack', 'Tall pan stops the lower jets', 'Nothing above it gets clean'], 226, 22)
    d.figure(346, draw)


@diagram('dishwasher-leak-map', 'Five places to look')
def _(d):
    def draw(x, y):
        o = counter(x, y + 6, 470) + dishw(x + 60, y + 30, 260, 250, 30)
        o += path(f'M{x+60} {y+40}V{y+268}', 'none', '#0F766E', 9) + label(x + 34, y + 150, 'Door', 'middle')
        o += rect(x + 60, y + 280, 260, 34, STL, INK, 2, 3) + circle(x + 192, y + 268, 15, BRS, INK, 2) + rect(x + 86, y + 286, 34, 22, BRS, INK, 1.8, 3)
        o += tube(f'M{x+208} {y+270}H{x+352}V{y+44}H{x+396}V{y+130}H{x+440}', 9, DRN) + tube(f'M{x+120} {y+300}H{x+440}', 7, WAT)
        for a, b in ((52, 296), (103, 328), (192, 304), (352, 240), (420, 320)): o += drops(x + a, y + b, 2, BLU)
        o += nums([(x + 30, y + 276), (x + 103, y + 268), (x + 222, y + 246), (x + 378, y + 214), (x + 440, y + 276)])
        return o + legend(x + 500, y + 20, ['Door: seal, foam, cracked arm, tilt', 'Elbow and inlet valve', 'Pump and sump seal', 'Drain hose and clamps', 'Supply hose and shutoff valve'], 234, 18)
    d.figure(342, draw)


@diagram('washer-drain-path', 'Tub, filter, pump, hose, wall')
def _(d):
    def draw(x, y):
        o = washer(x + 14, y + 40, 220, 262, 46) + rect(x + 430, y + 10, 14, 320, WALL, '#8A8371', 1.5, 0)
        o += tube(f'M{x+124} {y+240}V{y+270}H{x+76}', 13, WAT) + rect(x + 34, y + 256, 44, 28, '#FDE68A', INK, 2, 5) + circle(x + 150, y + 274, 17, BRS, INK, 2)
        o += tube(f'M{x+166} {y+276}H{x+262}V{y+92}Q{x+262} {y+60} {x+300} {y+60}Q{x+370} {y+60} {x+370} {y+94}V{y+116}', 11, DRN)
        o += tube(f'M{x+370} {y+108}V{y+270}Q{x+370} {y+300} {x+392} {y+300}Q{x+412} {y+300} {x+412} {y+272}V{y+250}H{x+470}', 24, '#F8FAFC')
        o += path(f'M{x+370} {y+262}Q{x+370} {y+300} {x+392} {y+300}Q{x+412} {y+300} {x+412} {y+262}', 'none', WAT, 20)
        o += arrow(x + 236, y + 230, x + 236, y + 120, BLU, 4) + arrow(x + 392, y + 126, x + 392, y + 206, BLU, 4)
        o += nums([(x + 124, y + 150), (x + 56, y + 234), (x + 182, y + 248), (x + 290, y + 170), (x + 340, y + 196), (x + 392, y + 328)])
        return o + legend(x + 500, y + 26, ['Tub', 'Pump filter: coins, lint', 'Drain pump', 'Drain hose with a high bend', 'Standpipe', 'Trap: lint and soap'], 234, 18)
    d.figure(348, draw)


@diagram('washer-standpipe-dimensions', 'Height, depth and air')
def _(d):
    def draw(x, y):
        o = rect(x + 250, y, 16, 400, WALL, '#8A8371', 1.5, 0) + rect(x, y + 400, 470, 12, '#CBD5E1', '#64748B', 1.5, 0)
        o += tube(f'M{x+170} {y+70}V{y+300}Q{x+170} {y+336} {x+196} {y+336}Q{x+222} {y+336} {x+222} {y+300}V{y+290}H{x+330}', 32, '#F8FAFC')
        o += path(f'M{x+170} {y+294}Q{x+170} {y+336} {x+196} {y+336}Q{x+222} {y+336} {x+222} {y+294}', 'none', WAT, 28)
        o += tube(f'M{x+40} {y+400}V{y+60}Q{x+40} {y+14} {x+105} {y+14}Q{x+170} {y+14} {x+170} {y+50}V{y+112}', 14, DRN)
        o += line(x + 92, y + 290, x + 154, y + 290, RED, 2.5, '6 5') + line(x + 92, y + 70, x + 152, y + 70, RED, 2.5, '6 5') + arrow(x + 110, y + 176, x + 110, y + 76, RED, 3) + arrow(x + 110, y + 176, x + 110, y + 284, RED, 3)
        o += arrow(x + 214, y + 92, x + 214, y + 72, BLU, 3) + arrow(x + 214, y + 92, x + 214, y + 112, BLU, 3)
        o += arrow(x + 330, y + 350, x + 330, y + 340, GRN, 3) + arrow(x + 330, y + 350, x + 330, y + 396, GRN, 3) + line(x + 226, y + 336, x + 350, y + 336, GRN, 2, '5 5')
        o += nums([(x + 78, y + 178), (x + 236, y + 60), (x + 142, y + 40), (x + 356, y + 366), (x + 60, y + 120)])
        return o + legend(x + 500, y + 14, ['18 to 42 inches from the trap weir to the top (IRC)', 'Hose no more than 4.5 inches deep', 'Air space around the hose', 'Trap 6 to 18 inches above the floor (UPC)', 'Hose end 96 inches high at most'], 234, 18)
    d.figure(414, draw)


@diagram('washer-leak-map', 'Six places above one puddle')
def _(d):
    def draw(x, y):
        o = rect(x, y + 330, 470, 12, '#CBD5E1', '#64748B', 1.5, 0) + washer(x + 80, y + 50, 240, 276, 50) + rect(x + 420, y + 6, 14, 326, WALL, '#8A8371', 1.5, 0)
        o += rect(x + 396, y + 60, 24, 22, BRS, INK, 1.6, 3) + tube(f'M{x+396} {y+72}Q{x+356} {y+72} {x+322} {y+110}', 8, WAT) + tube(f'M{x+322} {y+290}H{x+372}V{y+130}H{x+452}', 9, DRN)
        o += rect(x + 100, y + 288, 40, 24, '#FDE68A', INK, 1.8, 4) + circle(x + 200, y + 300, 15, BRS, INK, 2) + rect(x + 296, y + 98, 24, 24, BRS, INK, 1.8, 3)
        for a, b in ((398, 98), (308, 138), (200, 250), (120, 322), (214, 326), (372, 316)): o += drops(x + a, y + b, 2, BLU)
        o += nums([(x + 376, y + 48), (x + 278, y + 96), (x + 200, y + 224), (x + 82, y + 300), (x + 236, y + 300), (x + 396, y + 210)])
        return o + legend(x + 500, y + 20, ['Wall valve and supply hoses', 'Inlet valve', 'Door seal', 'Filter cap', 'Drain pump', 'Drain hose and standpipe'], 234, 20)
    d.figure(344, draw)


@diagram('washer-smell-sources', 'Where smell hides in a washer')
def _(d):
    def draw(x, y):
        o = washer(x + 60, y + 20, 280, 316, 40)
        o += circle(x + 200, y + 146, 90, 'none', '#65A30D', 7) + rect(x + 74, y + 34, 80, 24, '#FEF9C3', INK, 1.8, 4)
        o += path(f'M{x+140} {y+196}Q{x+200} {y+236} {x+260} {y+196}', 'none', '#4D7C0F', 9)
        o += rect(x + 84, y + 286, 54, 30, '#FDE68A', INK, 2, 5) + tube(f'M{x+200} {y+236}V{y+300}H{x+140}', 15, DRN) + tube(f'M{x+220} {y+300}H{x+380}V{y+120}H{x+430}', 11, DRN)
        o += nums([(x + 200, y + 206), (x + 114, y + 78), (x + 304, y + 146), (x + 110, y + 266), (x + 228, y + 268)])
        return o + legend(x + 500, y + 20, ['Fold of the door seal', 'Soap drawer and the hole behind it', 'Outside of the drum, out of sight', 'Pump filter at the bottom', 'Hose between tub and pump'], 234, 22)
    d.figure(340, draw)


@diagram('washer-inlet-screen', 'Screen in the port, washer in the hose')
def _(d):
    def draw(x, y):
        o = rect(x, y + 6, 160, 300, '#F8FAFC', INK, 2.2, 6) + label(x + 78, y + 36, 'Back of washer')
        for k, (yy, c, t) in enumerate(((110, HOTW, 'Hot'), (226, WAT, 'Cold'))):
            o += rect(x + 156, y + yy - 26, 62, 52, BRS, INK, 2, 4)
            for j in range(4): o += line(x + 164 + j * 14, y + yy - 26, x + 164 + j * 14, y + yy + 26, '#7C5A1E', 1.5)
            o += label(x + 110, y + yy + 6, t)
            o += path(f'M{x+246} {y+yy-20}L{x+282} {y+yy}L{x+246} {y+yy+20}Z', '#FFFFFF', INK, 2)
            for j in range(3): o += line(x + 250 + j * 9, y + yy - 14 + j * 5, x + 250 + j * 9, y + yy + 14 - j * 5, '#64748B', 1.5)
            o += rect(x + 306, y + yy - 22, 12, 44, RUB, INK, 1.6, 4) + rect(x + 340, y + yy - 30, 56, 60, STL, INK, 2, 6) + tube(f'M{x+398} {y+yy}H{x+476}', 24, c)
        o += nums([(x + 188, y + 62), (x + 262, y + 62), (x + 312, y + 62), (x + 368, y + 62)])
        o += cap(x + 340, y + 280, 'Open one valve at a time.', 280)
        return o + legend(x + 510, y + 40, ['Threaded port', 'Mesh screen: rinse it, never leave it out', 'Rubber washer: new with every new hose', 'Hose end: by hand, then a quarter turn'], 224, 20)
    d.figure(312, draw)


@diagram('disposal-reset-and-hex', 'Look at it from below')
def _(d):
    def draw(x, y):
        o = panel(x, y, 236, 316) + head(x + 118, y + 30, 'From the side')
        o += disposal(x + 60, y + 72, 116, 170) + circle(x + 156, y + 250, 9, RED, INK, 1.8) + tube(f'M{x+118} {y+254}V{y+282}H{x+186}', 7, '#CBD5E1') + label(x + 24, y + 278, 'Hex key', 'start', 17)
        o += panel(x + 252, y, 236, 316) + head(x + 370, y + 30, 'From below')
        o += circle(x + 370, y + 170, 96, '#64748B', INK, 2.4) + circle(x + 370, y + 170, 82, '#94A3B8', '#475569', 1.6)
        X, Y = x + 370, y + 170
        o += path(f'M{X-16} {Y}L{X-8} {Y-14}H{X+8}L{X+16} {Y}L{X+8} {Y+14}H{X-8}Z', '#0F172A', INK, 1.5) + circle(X + 48, Y + 38, 14, RED, INK, 2)
        o += path(f'M{X-44} {Y-22}A50 50 0 0 1 {X+30} {Y-40}', 'none', BLU, 4) + arrow(X + 24, Y - 43, X + 42, Y - 28, BLU, 4) + arrow(X - 40, Y - 28, X - 50, Y - 8, BLU, 4)
        o += nums([(X + 78, Y + 60), (X - 34, Y + 14)])
        return o + legend(x + 512, y + 40, ['Reset button: press until it clicks. Out means tripped', 'Hex hole for a 1/4-inch wrench: turn left and right', 'Power off first. Hands stay out of the chamber'], 222, 26)
    d.figure(316, draw)


def sinkcut(x, y, w=170):
    return path(f'M{x-20} {y}H{x+w+20}M{x} {y}V{y+58}H{x+w/2-22}M{x+w} {y}V{y+58}H{x+w/2+22}', 'none', INK, 5)


@diagram('disposal-leak-map', 'Top, side or bottom')
def _(d):
    def draw(x, y):
        o = sinkcut(x + 120, y + 14, 220) + rect(x + 198, y + 66, 64, 14, '#FDE68A', INK, 1.6, 3)
        o += disposal(x + 170, y + 96, 120, 170) + tube(f'M{x+60} {y+280}V{y+150}H{x+168}', 10, DRN) + rect(x + 140, y + 140, 14, 20, GRY, INK, 1.5, 2)
        o += tube(f'M{x+292} {y+190}H{x+350}V{y+270}Q{x+350} {y+296} {x+376} {y+296}Q{x+400} {y+296} {x+400} {y+262}V{y+240}H{x+470}', 18, DRN) + circle(x + 264, y + 270, 8, RED, INK, 1.6)
        for a, b in ((184, 92), (142, 180), (306, 216), (230, 290)): o += drops(x + a, y + b, 2, BLU)
        o += nums([(x + 292, y + 78), (x + 116, y + 126), (x + 322, y + 164), (x + 196, y + 296)])
        return o + legend(x + 500, y + 20, ['Sink flange: tighten or seal again', 'Dishwasher hose: new clamp', 'Drain elbow: new gasket', 'Bottom or reset button: inner seal is worn. Replace the unit'], 234, 26)
    d.figure(326, draw)


@diagram('disposal-parts-exploded', 'From the sink down')
def _(d):
    def draw(x, y):
        cx = x + 210
        o = rect(cx - 90, y + 4, 180, 14, STL, INK, 2, 6) + rect(cx - 34, y + 16, 68, 26, STL, INK, 2, 3)
        o += rect(cx - 74, y + 54, 148, 9, '#D6B98C', INK, 1.5, 4)
        o += rect(cx - 160, y + 76, 100, 16, '#94A3B8', INK, 2, 2) + rect(cx + 60, y + 76, 100, 16, '#94A3B8', INK, 2, 2)
        o += rect(cx - 66, y + 106, 132, 10, RUB, INK, 1.5, 4) + rect(cx - 70, y + 126, 140, 12, GRY, INK, 1.8, 3)
        o += rect(cx - 84, y + 150, 168, 24, STL, INK, 2, 5) + ''.join(line(cx + s, y + 146, cx + s, y + 186, INK, 5) for s in (-62, 0, 62))
        o += path(f'M{cx-52} {y+200}Q{cx} {y+214} {cx+52} {y+200}', 'none', '#475569', 5)
        o += disposal(cx - 58, y + 236, 116, 142) + rect(cx - 84, y + 270, 28, 14, DRN, INK, 1.6, 3) + rect(cx + 56, y + 300, 40, 24, DRN, INK, 1.8, 3)
        o += nums([(cx + 112, y + 14), (cx + 96, y + 52), (cx - 180, y + 84), (cx + 96, y + 121), (cx + 108, y + 162), (cx + 76, y + 208), (cx - 104, y + 277), (cx + 118, y + 312)])
        return o + legend(x + 480, y + 4, ['Sink flange', 'Plumber’s putty', 'Sink', 'Gasket and backup ring', 'Mounting ring, three screws', 'Snap ring', 'Dishwasher inlet: plug out if used', 'Drain outlet'], 254, 14)
    d.figure(384, draw)


@diagram('disposal-clog-zones', 'Three places for a clog')
def _(d):
    def draw(x, y):
        o = path(f'M{x} {y+20}H{x+440}M{x+20} {y+20}V{y+104}H{x+80}M{x+190} {y+20}V{y+104}H{x+130}M{x+240} {y+20}V{y+104}H{x+306}M{x+420} {y+20}V{y+104}H{x+350}', 'none', INK, 5)
        o += rect(x + 23, y + 56, 164, 46, WAT, None, 0, 0) + rect(x + 243, y + 56, 174, 46, WAT, None, 0, 0)
        o += disposal(x + 60, y + 122, 90, 124) + tube(f'M{x+152} {y+196}H{x+328}', 18, WAT) + tube(f'M{x+328} {y+106}V{y+250}Q{x+328} {y+284} {x+358} {y+284}Q{x+386} {y+284} {x+386} {y+250}V{y+230}H{x+480}', 20, WAT)
        for a, b in ((104, 196), (358, 284), (452, 230)): o += circle(x + a, y + b, 13, '#78350F', INK, 1.5)
        o += rect(x + 418, y + 180, 14, 150, WALL, '#8A8371', 1.5, 0)
        o += nums([(x + 40, y + 200), (x + 316, y + 306), (x + 460, y + 194)])
        o += label(x + 104, y + 46, 'Disposal side') + label(x + 330, y + 46, 'Other bowl')
        return o + legend(x + 508, y + 24, ['Chamber: only this bowl is full. Tongs, hex wrench', 'Trap: both bowls fill. Open and clean it', 'Wall pipe: trap is clean, water stays. Hand auger'], 226, 28)
    d.figure(330, draw)


@diagram('plunge-double-sink', 'Close the other ways first')
def _(d):
    def draw(x, y):
        o = path(f'M{x} {y+90}H{x+440}M{x+20} {y+90}V{y+174}H{x+84}M{x+190} {y+90}V{y+174}H{x+126}M{x+240} {y+90}V{y+174}H{x+306}M{x+420} {y+90}V{y+174}H{x+350}', 'none', INK, 5)
        o += rect(x + 23, y + 116, 164, 56, WAT, None, 0, 0)
        o += rect(x + 98, y, 14, 126, '#B45309', INK, 1.8, 5) + path(f'M{x+58} {y+172}Q{x+62} {y+122} {x+105} {y+122}Q{x+148} {y+122} {x+152} {y+172}Z', '#DC2626', INK, 2)
        o += arrow(x + 136, y + 10, x + 136, y + 60, BLU, 5) + arrow(x + 136, y + 60, x + 136, y + 10, BLU, 5)
        o += rect(x + 296, y + 158, 64, 18, '#0F172A', INK, 1.5, 6) + arrow(x + 328, y + 110, x + 328, y + 150, RED, 5)
        o += disposal(x + 60, y + 192, 90, 116) + tube(f'M{x+8} {y+330}V{y+232}H{x+58}', 10, DRN) + rect(x - 2, y + 268, 22, 28, GRN, INK, 1.8, 3)
        o += tube(f'M{x+152} {y+262}H{x+328}V{y+180}M{x+328} {y+262}V{y+300}H{x+440}', 18, DRN)
        o += nums([(x + 70, y + 60), (x + 372, y + 144), (x + 44, y + 282)])
        return o + legend(x + 480, y + 40, ['Flat plunger, covered by 3 to 4 inches of water', 'Stopper or wet cloth, held down', 'Clamp on the dishwasher hose', 'Power off, plug out'], 254, 26)
    d.figure(336, draw)


@diagram('fridge-door-line', 'Water on its way to the door')
def _(d):
    def draw(x, y):
        o = rect(x + 60, y + 6, 340, 350, '#F1F5F9', INK, 2.4, 10) + rect(x + 74, y + 20, 140, 310, '#DBEAFE', '#64748B', 1.6, 4) + rect(x + 226, y + 20, 160, 310, '#FFFFFF', '#64748B', 1.6, 4)
        o += label(x + 146, y + 46, 'Freezer') + label(x + 306, y + 46, 'Fridge') + rect(x + 28, y + 6, 30, 350, STL, INK, 2, 6)
        o += rect(x + 22, y + 130, 14, 62, '#0F172A', INK, 1.4, 3)
        o += tube(f'M{x+470} {y+344}H{x+420}V{y+312}H{x+366}V{y+110}H{x+344}', 7, WAT) + rect(x + 404, y + 296, 34, 28, BRS, INK, 1.8, 3)
        o += rect(x + 290, y + 92, 52, 28, '#FEF9C3', INK, 1.8, 5) + tube(f'M{x+290} {y+106}H{x+262}V{y+230}', 7, WAT) + rect(x + 240, y + 232, 116, 38, WAT, INK, 1.8, 8)
        o += tube(f'M{x+262} {y+270}V{y+346}H{x+43}V{y+170}', 7, WAT)
        for b in (220, 262, 304): o += path(f'M{x+33} {y+b}h20M{x+36} {y+b-8}l14 16M{x+50} {y+b-8}l-14 16', 'none', BLU, 2.4)
        o += nums([(x + 446, y + 280), (x + 316, y + 74), (x + 298, y + 214), (x + 82, y + 262), (x + 82, y + 160)])
        return o + legend(x + 500, y + 24, ['Inlet valve: one coil for ice, one for water', 'Filter', 'Small tank behind the drawers', 'Tube in the freezer door: freezes first', 'Dispenser'], 234, 22)
    d.figure(364, draw)


@diagram('ice-maker-cycle', 'Fill, freeze, drop, repeat')
def _(d):
    def draw(x, y):
        o = rect(x + 6, y + 6, 470, 320, '#EFF6FF', '#64748B', 2, 10)
        o += tube(f'M{x+470} {y+48}H{x+330}V{y+78}', 9, WAT) + drops(x + 330, y + 96, 2, BLU)
        o += rect(x + 80, y + 104, 290, 52, GRY, INK, 2, 8) + ''.join(rect(x + 92 + k * 45, y + 110, 38, 34, WAT, '#64748B', 1.4, 5) for k in range(6)) + rect(x + 40, y + 92, 40, 78, '#FFFFFF', INK, 2, 5)
        o += path(f'M{x+76} {y+150}Q{x+60} {y+230} {x+110} {y+232}H{x+350}', 'none', '#475569', 5)
        o += rect(x + 76, y + 250, 320, 66, '#FFFFFF', INK, 2, 6)
        for k in range(8): o += rect(x + 90 + k * 37, y + 276 + (k % 2) * 6, 28, 26, WAT, '#64748B', 1.4, 4)
        o += arrow(x + 220, y + 164, x + 220, y + 244, BLU, 5)
        o += nums([(x + 362, y + 78), (x + 392, y + 130), (x + 248, y + 196), (x + 60, y + 214)])
        return o + legend(x + 500, y + 30, ['Fill: water comes through the tube for some seconds', 'Freeze: about 90 minutes at 0°F', 'Drop: heater loosens, arms push the cubes out', 'Arm: ice lifts it, and the cycle stops'], 234, 22)
    d.figure(332, draw)


@diagram('fridge-defrost-path', 'Where the melted frost goes')
def _(d):
    def draw(x, y):
        o = rect(x + 70, y + 6, 330, 356, '#F1F5F9', INK, 2.4, 10) + rect(x + 84, y + 20, 262, 96, '#DBEAFE', '#64748B', 1.6, 4) + rect(x + 84, y + 128, 262, 168, '#FFFFFF', '#64748B', 1.6, 4)
        o += label(x + 180, y + 60, 'Freezer') + label(x + 180, y + 180, 'Fridge') + rect(x + 96, y + 250, 238, 40, '#FEF9C3', '#64748B', 1.4, 4)
        for k in range(4): o += path(f'M{x+318} {y+34+k*18}h18', 'none', '#0EA5E9', 6)
        o += drops(x + 326, y + 104, 2, BLU) + tube(f'M{x+328} {y+112}H{x+370}V{y+328}', 9, WAT) + circle(x + 370, y + 176, 10, '#78350F', INK, 1.5)
        o += rect(x + 250, y + 328, 134, 20, WAT, INK, 2, 4) + circle(x + 190, y + 332, 22, '#475569', INK, 2) + arrow(x + 300, y + 322, x + 300, y + 302, '#94A3B8', 3)
        o += path(f'M{x+366} {y+130}Q{x+300} {y+120} {x+300} {y+246}', 'none', RED, 4, ' stroke-dasharray="8 6"') + drops(x + 300, y + 240, 3, RED)
        o += nums([(x + 296, y + 52), (x + 398, y + 126), (x + 398, y + 184), (x + 112, y + 236), (x + 410, y + 338)])
        return o + legend(x + 496, y + 24, ['Frost on the coil melts several times a day', 'Drain hole and tube', 'Clog: crumbs or ice', 'Then water runs into the fridge, under the drawers', 'Drip pan: warmth dries the water'], 238, 20)
    d.figure(368, draw)


@diagram('pipe-strap-types', 'Six ways to hold a pipe')
def _(d):
    def draw(x, y):
        names = [('Two-hole strap', 'On joists and walls'), ('One-hole strap', 'Light copper runs'), ('J-hook', 'PVC below joists'), ('Bell hanger', 'Copper off the wall'), ('Clevis hanger', 'Long drains, set the slope'), ('Riser clamp', 'Vertical pipes')]
        o = ''
        for i, (n, s) in enumerate(names):
            X, Y = x + (i % 3) * 250, y + (i // 3) * 218
            o += panel(X, Y, 236, 204) + head(X + 118, Y + 150, n, size=19) + label(X + 118, Y + 180, s, size=17, fill=C['ink'])
            cx, cy = X + 118, Y + 76
            pipe = circle(cx, cy, 26, COP if i in (0, 1, 3) else '#F8FAFC', INK, 2) + circle(cx, cy, 19, WAT if i in (0, 1, 3) else '#FFFFFF', INK, 1.4)
            if i != 5: o += rect(X + 30, Y + 12, 176, 18, '#D6B98C', '#8A8371', 1.5, 2)
            if i == 0: cy -= 18; o += circle(cx, cy, 26, COP, INK, 2) + circle(cx, cy, 19, WAT, INK, 1.4) + path(f'M{cx-62} {Y+32}H{cx-30}V{cy}A30 30 0 0 0 {cx+30} {cy}V{Y+32}H{cx+62}', 'none', '#B45309', 6)
            elif i == 1: cy -= 18; o += circle(cx, cy, 26, COP, INK, 2) + circle(cx, cy, 19, WAT, INK, 1.4) + path(f'M{cx-62} {Y+32}H{cx-30}V{cy}A30 30 0 0 0 {cx+28} {cy+6}', 'none', '#B45309', 6)
            elif i == 2: o += pipe + path(f'M{cx+36} {Y+16}V{cy+4}A34 34 0 0 1 {cx-32} {cy+8}', 'none', '#475569', 6)
            elif i == 3: o += pipe + rect(cx - 6, Y + 30, 12, 22, '#B45309', INK, 1.4, 2) + circle(cx, cy, 30, 'none', '#B45309', 5)
            elif i == 4: o += pipe + rect(cx - 4, Y + 30, 8, 16, GRY, INK, 1.4, 0) + path(f'M{cx-34} {Y+46}H{cx+34}V{cy+6}A34 34 0 0 1 {cx-34} {cy+6}Z', 'none', '#475569', 5)
            else: o += rect(X + 20, Y + 78, 196, 16, '#D6B98C', '#8A8371', 1.5, 2) + rect(cx - 24, Y + 10, 48, 118, '#475569', INK, 2, 3) + rect(X + 44, Y + 60, 148, 16, GRY, INK, 2, 3) + circle(X + 60, Y + 68, 5, INK) + circle(X + 176, Y + 68, 5, INK)
        return o
    d.figure(422, draw)


@diagram('wrap-thread-tape', 'Clockwise, first thread bare')
def _(d):
    def draw(x, y):
        o = rect(x, y + 70, 190, 90, GRY, INK, 2.2, 6) + path(f'M{x+190} {y+74}L{x+430} {y+86}V{y+144}L{x+190} {y+156}Z', '#CBD5E1')
        for k in range(12): o += line(x + 204 + k * 19, y + 74 + k, x + 196 + k * 19, y + 156 - k, '#475569', 2.5)
        o += path(f'M{x+196} {y+72}L{x+402} {y+83}V{y+147}L{x+196} {y+158}Z', '#FFFFFF', '#64748B', 1.6, ' fill-opacity="0.86"')
        for k in range(5): o += line(x + 236 + k * 38, y + 76 + k * 2, x + 226 + k * 38, y + 154 - k * 2, '#94A3B8', 1.6)
        o += circle(x + 300, y + 226, 34, '#FFFFFF', INK, 2) + circle(x + 300, y + 226, 14, STL, INK, 1.8) + path(f'M{x+322} {y+200}L{x+340} {y+148}', 'none', '#94A3B8', 9)
        X, Y = x + 90, y + 236
        o += circle(X, Y, 40, '#CBD5E1', INK, 2.2) + circle(X, Y, 26, '#FFFFFF', INK, 1.8) + path(f'M{X-58} {Y+10}A60 60 0 0 1 {X+46} {Y-38}', 'none', BLU, 5) + arrow(X + 38, Y - 45, X + 58, Y - 18, BLU, 5) + label(X + 50, Y + 34, 'Open end', 'start', 17)
        o += nums([(x + 446, y + 160), (x + 300, y + 54), (X, Y), (x + 90, y + 115)])
        return o + legend(x + 512, y + 30, ['First thread stays bare', 'Three to four turns, pulled tight', 'Clockwise, seen from the open end', 'Screw in by hand, then one to two turns'], 222, 24)
    d.figure(306, draw)


@diagram('shower-rough-in-dimensions', 'Heights from the finished floor')
def _(d):
    def draw(x, y):
        F = y + 420
        o = rect(x + 90, y + 6, 330, 414, '#F0FDFA', '#64748B', 2, 4) + path(f'M{x+90} {F}L{x+250} {F+14}L{x+420} {F}V{F+34}H{x+90}Z', '#D6B98C')
        o += tube(f'M{x+250} {F+18}V{F+40}', 22, DRN)
        o += tube(f'M{x+300} {y+70}V{y+216}', 8, COP) + path(f'M{x+300} {y+70}H{x+250}Q{x+232} {y+70} {x+226} {y+86}', 'none', INK, 7) + path(f'M{x+202} {y+92}L{x+246} {y+82}L{x+252} {y+98}L{x+208} {y+108}Z', STL)
        for k in range(4): o += line(x + 214 + k * 10, y + 112, x + 196 + k * 12, y + 190, '#38BDF8', 2, '6 6')
        o += circle(x + 300, y + 226, 22, STL, INK, 2.2) + rect(x + 297, y + 204, 6, 18, INK, None, 0, 2)
        o += tube(f'M{x+288} {y+246}V{y+410}', 8, HOTW) + tube(f'M{x+312} {y+246}V{y+410}', 8, WAT)
        o += line(x + 40, y + 70, x + 296, y + 70, RED, 1.8, '6 5') + line(x + 60, y + 226, x + 276, y + 226, RED, 1.8, '6 5')
        o += arrow(x + 44, y + 240, x + 44, y + 74, RED, 3) + arrow(x + 44, y + 240, x + 44, F - 4, RED, 3) + arrow(x + 72, y + 320, x + 72, y + 230, BLU, 3) + arrow(x + 72, y + 320, x + 72, F - 4, BLU, 3)
        o += nums([(x + 22, y + 160), (x + 100, y + 320), (x + 340, y + 400), (x + 340, y + 226), (x + 290, F + 40)])
        return o + legend(x + 460, y + 30, ['Shower arm: 78 to 80 inches', 'Valve: 38 to 48 inches', 'Floor falls 1/4 inch per foot', 'Mixing valve with a stop at 120°F', 'Drain and trap: 2 inches is the safe choice'], 274, 26)
    d.figure(480, draw)


@diagram('shower-pan-layers', 'What lies under the tile')
def _(d):
    def draw(x, y):
        o = rect(x, y + 210, 470, 26, '#D6B98C', '#8A8371', 1.6, 0)
        o += path(f'M{x} {y+150}L{x+205} {y+186}V{y+210}H{x}Z', '#CBD5E1') + path(f'M{x+470} {y+150}L{x+265} {y+186}V{y+210}H{x+470}Z', '#CBD5E1')
        o += path(f'M{x} {y+144}L{x+205} {y+180}M{x+470} {y+144}L{x+265} {y+180}', 'none', RED, 6)
        o += path(f'M{x} {y+98}L{x+205} {y+130}V{y+176}L{x} {y+140}Z', '#E2E8F0') + path(f'M{x+470} {y+98}L{x+265} {y+130}V{y+176}L{x+470} {y+140}Z', '#E2E8F0')
        for k in range(5):
            o += path(f'M{x+2+k*41} {y+80+k*6.4}l36 5.6v16l-36 -5.6z', '#99F6E4', '#0F766E', 1.6) + path(f'M{x+468-k*41} {y+80+k*6.4}l-36 5.6v16l36 -5.6z', '#99F6E4', '#0F766E', 1.6)
        o += rect(x + 208, y + 110, 54, 12, STL, INK, 2, 3) + rect(x + 218, y + 122, 34, 160, STL, INK, 2, 0) + rect(x + 190, y + 172, 90, 14, GRY, INK, 2, 3)
        o += arrow(x + 150, y + 160, x + 210, y + 168, BLU, 3.5) + arrow(x + 320, y + 160, x + 260, y + 168, BLU, 3.5) + arrow(x + 235, y + 130, x + 235, y + 262, BLU, 4)
        o += nums([(x + 60, y + 66), (x + 40, y + 124), (x + 400, y + 182), (x + 300, y + 200), (x + 100, y + 192), (x + 420, y + 224)])
        return o + legend(x + 500, y + 10, ['Tile and grout: let some water through', 'Mortar bed', 'Liner: keeps the ceiling dry', 'Weep holes: must stay open', 'Sloped base, 1/4 inch per foot', 'Subfloor'], 234, 18)
    d.figure(336, draw)


@diagram('pool-filter-pressure-gauge', 'Two marks on one gauge')
def _(d):
    def draw(x, y):
        import math
        o = ''; cx, cy, r = x + 190, y + 176, 150
        o += circle(cx, cy, r, '#FFFFFF', INK, 3.5) + rect(cx - 16, cy + r - 2, 32, 34, BRS, INK, 2, 3)
        ang = lambda v: math.radians(-220 + v / 40 * 260)
        pt = lambda v, q: (cx + q * math.cos(ang(v)), cy + q * math.sin(ang(v)))
        for a, b, c in ((0, 8, '#FDE68A'), (8, 20, '#86EFAC'), (20, 22, '#FDBA74'), (22, 40, '#FCA5A5')):
            (x1, y1), (x2, y2) = pt(a, 118), pt(b, 118)
            o += path(f'M{x1:.0f} {y1:.0f}A118 118 0 {1 if (b-a)/40*260>180 else 0} 1 {x2:.0f} {y2:.0f}', 'none', c, 18)
        for v in range(0, 41, 10):
            a, b = pt(v, 90); o += label(a, b + 6, str(v))
        a, b = pt(12, 100); o += path(f'M{cx} {cy}L{a:.0f} {b:.0f}', 'none', GRN, 6)
        a, b = pt(21, 100); o += path(f'M{cx} {cy}L{a:.0f} {b:.0f}', 'none', RED, 6)
        o += circle(cx, cy, 11, INK) + label(cx, cy + 66, 'psi')
        return o + legend(x + 390, y + 20, ['Green needle: 12 psi, the clean reading of this filter. Mark it on the tank', 'Red needle: 21 psi, 9 above clean. Time to wash or backwash', 'Below the clean reading: water does not reach the pump. Empty the baskets', 'Your clean number is your own. Read it right after each cleaning'], 344, 22)
    d.figure(364, draw)


@diagram('laundry-sink-washer-layout', 'One drain, two traps')
def _(d):
    def draw(x, y):
        o = washer(x + 6, y + 74, 170, 226, 30) + path(f'M{x+262} {y+96}H{x+424}L{x+412} {y+190}H{x+274}Z', '#FFFFFF') + line(x + 278, y + 190, x + 270, y + 300, GRY, 6) + line(x + 408, y + 190, x + 416, y + 300, GRY, 6)
        o += faucet(x + 300, y + 98, 60, 50) + tube(f'M{x+178} {y+250}H{x+196}V{y+44}Q{x+196} {y+28} {x+212} {y+28}Q{x+228} {y+28} {x+228} {y+44}V{y+72}', 8, DRN)
        o += tube(f'M{x+228} {y+62}V{y+290}Q{x+228} {y+312} {x+243} {y+312}Q{x+258} {y+312} {x+258} {y+294}V{y+288}H{x+446}', 15, '#F8FAFC')
        o += tube(f'M{x+342} {y+192}V{y+232}Q{x+342} {y+256} {x+360} {y+256}Q{x+378} {y+256} {x+378} {y+236}V{y+226}H{x+450}V{y+300}', 14, '#F8FAFC')
        o += tube(f'M{x+450} {y+226}V{y+4}', 12, STL) + tube(f'M{x+450} {y+282}V{y+350}H{x+200}', 18, DRN) + arrow(x + 300, y + 350, x + 220, y + 350, BLU, 4)
        o += nums([(x + 252, y + 48), (x + 243, y + 338), (x + 322, y + 256), (x + 474, y + 60), (x + 410, y + 378)])
        return o + legend(x + 510, y + 20, ['Standpipe, 2 inches, for the washer', 'Trap for the standpipe', 'Trap for the sink, 1 1/2 inches', 'Vent to the roof', 'Shared drain, 2 inches or more'], 224, 24)
    d.figure(396, draw)


@diagram('laundry-sink-pump-section', 'When the sewer pipe is higher')
def _(d):
    def draw(x, y):
        o = path(f'M{x+40} {y+130}H{x+210}L{x+198} {y+210}H{x+52}Z', '#FFFFFF') + faucet(x + 80, y + 132, 60, 48) + tube(f'M{x+125} {y+212}V{y+250}', 14, DRN)
        o += rect(x + 60, y + 250, 250, 104, '#334155', INK, 2.4, 8) + rect(x + 72, y + 262, 226, 82, '#F8FAFC', None, 0, 4) + rect(x + 72, y + 302, 226, 42, WAT, None, 0, 4)
        o += circle(x + 230, y + 316, 22, BRS, INK, 2) + path(f'M{x+150} {y+296}h34v16h-34z', '#FDE68A') + line(x + 184, y + 304, x + 212, y + 312, INK, 3)
        o += tube(f'M{x+230} {y+294}V{y+60}H{x+460}', 14, DRN) + rect(x + 216, y + 170, 28, 34, GRN, INK, 2, 4) + rect(x + 214, y + 122, 32, 22, BRS, INK, 2, 3) + line(x + 230, y + 108, x + 262, y + 108, RED, 7)
        o += tube(f'M{x+286} {y+252}V{y+8}', 11, STL) + tube(f'M{x+470} {y+30}V{y+350}', 24, DRN)
        o += arrow(x + 330, y + 38, x + 420, y + 38, BLU, 4)
        o += nums([(x + 42, y + 300), (x + 166, y + 276), (x + 262, y + 330), (x + 198, y + 186), (x + 198, y + 120), (x + 314, y + 150), (x + 436, y + 88)])
        return o + legend(x + 514, y + 12, ['Pump box', 'Float switch', 'Pump', 'Check valve', 'Shutoff valve', 'Vent for the box', 'House drain, higher than the sink'], 220, 18)
    d.figure(366, draw)
