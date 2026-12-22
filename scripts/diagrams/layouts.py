"""Labeled pictures: draws the two property layouts and puts crisp labels on pictures made without lettering.
Usage: python3 scripts/diagrams/layouts.py <folder with uv.png heater.png rain.png tds.png faucet.png>"""
import io, os, sys, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
from lib import C, rect, circle, text, tw, arrow
import art
from art import house, pipe_h, pipe_v, septic
from specs_main import tube, pump, BLUE, toilet
from PIL import Image
from playwright.sync_api import sync_playwright

OUT = os.path.join(lib.__file__.rsplit('/', 3)[0], 'source', 'images')


def label(x, y, s, tx=None, ty=None, size=25):
    w = tw(s, size, True) + 34
    o = ''
    if tx is not None:
        o += f'<path d="M{x} {y} L{tx} {ty}" stroke="#fff" stroke-width="7"/><path d="M{x} {y} L{tx} {ty}" stroke="#111827" stroke-width="3"/><circle cx="{tx}" cy="{ty}" r="8" fill="#fff" stroke="#111827" stroke-width="3"/>'
    return o + f'<rect x="{x-w/2:.0f}" y="{y-24}" width="{w:.0f}" height="48" rx="12" fill="#fff" stroke="#111827" stroke-width="2.5"/>' + text(x, y + 9, s, size, 700, '#111827', 'middle')


def field(x0, x1, y, n=3):
    o = ''
    for k in range(n):
        yy = y + k * 62
        o += f'<rect x="{x0}" y="{yy-20}" width="{x1-x0}" height="44" rx="6" fill="url(#gravel)"/>' + pipe_h(x0 - 10, yy, x1 - x0, 20, '#F1F5F9')
        o += ''.join(circle(x0 + 20 + i * 34, yy + 3, 3, '#1F2937') for i in range(int((x1 - x0 - 30) // 34)))
    return o


def layout_well(W, H):
    g = 330
    o = f'<rect width="{W}" height="{g}" fill="url(#sky)"/><rect y="{g}" width="{W}" height="{H-g}" fill="url(#soil)"/><rect y="{H-120}" width="{W}" height="120" fill="url(#aquifer)"/><rect y="{g}" width="{W}" height="{H-g}" fill="url(#deep)"/>'
    o += house(430, 90, 300, 240, plain=False) + lib._grass(__import__('re').match(r'(\d+) (\d+) (\d+)', f'0 {g} {W}'))
    wx = 150
    o += f'<rect x="{wx-38}" y="{g+6}" width="76" height="130" fill="url(#concV)"/>' + rect(wx - 22, g - 66, 44, H - g + 30, '#CBD5E1', C['ink'], 2, 2) + rect(wx - 32, g - 84, 64, 24, '#475569', C['ink'], 2, 7)
    o += f'<rect x="{wx-14}" y="{g-52}" width="28" height="{H-g+10}" fill="#EEF3F7"/><rect x="{wx-14}" y="{H-150}" width="28" height="110" fill="url(#wat)"/>'
    o += pipe_v(wx, g + 70, H - g - 160, 10, '#38A9E4') + pump(wx, H - 104, 24, 62) + tube([(wx + 6, g + 70), (470, g + 70), (470, g - 2)], BLUE, 16)
    s, L = septic(850, g + 74, 300, 190, 0.13, 0.22, 0.2)
    o += tube([(690, g - 2), (690, L['inlet_y'] - 14), (800, L['inlet_y'])], '#F1F5F9', 22)
    o += s
    for k in (0.18, 0.70):
        rx = 850 + 300 * k
        o += rect(rx + 4, g - 2, 52, 44, '#16A34A', C['ink'], 1.8, 2) + f'<path d="M{rx-2:.0f} {g}q32 -16 64 0z" fill="url(#greenH)" stroke="#334155" stroke-width="1.6"/>'
    y = L['outlet_y']
    o += rect(1196, y - 26, 46, 54, '#D6D3D1', C['ink'], 2, 5) + tube([(1242, y), (1262, y), (1262, y + 124)], '#F1F5F9', 18) + field(1270, W - 20, y, 3)
    o += arrow(230, g + 100, 400, g + 100, C['sky'], 6) + arrow(712, g + 72, 790, g + 82, '#B45309', 6)
    o += label(300, 200, 'Private well', wx + 6, g - 40) + label(580, 60, 'House') + label(1000, g + 172, 'Septic tank') + label(1390, g + 268, 'Drain field', 1390, y + 124) + label(330, g + 170, 'Water line to the house', 330, g + 72) + label(990, g - 70, 'Secured lids', 940, g - 4) + label(410, H - 60, 'Groundwater')
    return o


def layout_septic(W, H):
    g = 400
    o = f'<rect width="{W}" height="{g}" fill="url(#sky)"/><rect y="{g}" width="{W}" height="{H-g}" fill="url(#soil)"/><rect y="{H-90}" width="{W}" height="90" fill="url(#aquifer)"/><rect y="{g}" width="{W}" height="{H-g}" fill="url(#deep)"/>'
    o += house(70, 90, 380, 312, plain=False) + lib._grass(__import__('re').match(r'(\d+) (\d+) (\d+)', f'0 {g} {W}'))
    s, L = septic(520, g + 96, 360, 220, 0.13, 0.22, 0.2, filt=True)
    o += tube([(330, g - 2), (330, L['inlet_y'] - 16), (470, L['inlet_y'])], '#F1F5F9', 22)
    o += s
    for k in (0.18, 0.70):
        rx = 520 + 360 * k
        o += rect(rx + 4, g - 2, 52, 66, '#16A34A', C['ink'], 1.8, 2) + f'<path d="M{rx-2:.0f} {g}q32 -16 64 0z" fill="url(#greenH)" stroke="#334155" stroke-width="1.6"/>'
    y = L['outlet_y']
    o += rect(948, y - 30, 56, 62, '#D6D3D1', C['ink'], 2, 5) + tube([(1004, y), (1030, y), (1030, y + 124)], '#F1F5F9', 20) + field(1040, W - 24, y, 3)
    o += ''.join(arrow(1110 + k * 120, y + 156, 1110 + k * 120, y + 212, C['green'], 6) for k in range(4))
    o += label(200, g + 150, 'House sewer', 330, g + 70) + label(700, g + 218, 'Septic tank') + label(976, g + 20, 'Distribution box', 976, y - 14) + label(1290, g + 60, 'Drain field trenches', 1290, y - 8) + label(700, g - 60, 'Risers and lids', 618, g - 4) + label(960, H - 150, 'Soil treats the water', 1108, y + 186)
    return o


SKY = '<linearGradient id="sky" x2="0" y2="1"><stop offset="0" stop-color="#A9D3F0"/><stop offset="1" stop-color="#EAF6FD"/></linearGradient>'
PH = {
    'uv': ('uv-system', [(365, 100, 'Sediment pre-filter', 362, 420), (610, 800, 'UV chamber', 770, 620), (1318, 400, 'Controller', 1316, 250)]),
    'heater': ('water-heater-expansion-tank', [(270, 400, 'Expansion tank', 500, 410), (330, 180, 'Cold supply', 620, 64), (1140, 250, 'Relief valve', 900, 286), (1140, 560, 'Discharge pipe', 898, 560), (1130, 160, 'Hot outlet', 1000, 64), (760, 560, 'Water heater')]),
    'rain': ('rainwater-tank-first-flush', [(720, 90, 'Gutter', 640, 60), (225, 330, 'Downspout', 424, 360), (225, 560, 'First-flush diverter', 484, 520), (1250, 460, 'Covered storage tank', 1040, 470), (1290, 690, 'Outlet valve', 1036, 716)]),
    'tds': ('tds-meter', []), 'faucet': ('faucet-mount-filter', []),
}


def save(im, name):
    im = im.convert('RGB')
    im.save(f'{OUT}/{name}.webp', quality=84, method=6)
    im.resize((768, round(768 * im.height / im.width)), Image.LANCZOS).save(f'{OUT}/{name}-768.webp', quality=80, method=6)


def main(folder):
    with sync_playwright() as p:
        b = p.chromium.launch()

        def shot(body, W, H, bg=''):
            pg = b.new_page(viewport={'width': W, 'height': H})
            pg.set_content(f'<style>body{{margin:0}}svg{{display:block}}text{{font-family:Inter}}</style><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{SKY}</defs>{art.defs_for(body)}{bg}{body}</svg>')
            pg.wait_for_timeout(200)
            im = Image.open(io.BytesIO(pg.screenshot()))
            pg.close()
            return im
        save(shot(layout_well(1536, 768), 1536, 768), 'private-well-and-septic-system-layout-diagram')
        save(shot(layout_septic(1536, 864), 1536, 864), 'house-septic-drain-field-diagram')
        for k, (name, labs) in PH.items() if folder else ():
            data = base64.b64encode(open(f'{folder}/{k}.png', 'rb').read()).decode()
            save(shot(''.join(label(*l) for l in labs), 1536, 864, f'<image href="data:image/png;base64,{data}" width="1536" height="864"/>'), name)


main(sys.argv[1] if len(sys.argv) > 1 else '')
