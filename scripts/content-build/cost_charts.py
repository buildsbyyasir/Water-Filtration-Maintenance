"""Draw one range-bar chart per cost guide from CHARTS in source/new-pages/costs.py.
Writes source/diagrams/cost-<slug>.svg (800 px wide so it stays readable on phones).
Numbers come only from that file (published, named sources)."""
import html, importlib.util, math, os, textwrap

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
NAVY, BLUE, INK, MUTED, LINE, BG = '#0C2C55', '#1F6FB2', '#1E293B', '#475569', '#CBD5E1', '#F4F8FB'


def esc(t):
    return html.escape(t, quote=False)


def money(v):
    return f'${v:,.0f}'


def nice_max(v):
    """Axis maximum and tick count that give round tick labels."""
    step = 10 ** int(math.log10(v))
    for m, ticks in ((1, 5), (2, 4), (4, 4), (5, 5), (8, 4), (10, 5)):
        if m * step >= v:
            return m * step, ticks
    return 10 * step, 5


def draw(m, slug, c):
    rows = c['rows']
    W, top, rowh = m.CHART_W, m.CHART_TOP, m.CHART_ROW
    H = m.chart_height(len(rows))
    left, right = 32, W - 32
    vmax, nt = nice_max(max(r[2] for r in rows) * 1.02)
    x = lambda v: left + (right - left) * v / vmax
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d" font-family="Inter, Arial, sans-serif">',
         f'<title id="t">{esc(c["title"])}</title>',
         '<desc id="d">' + esc('; '.join(f'{r[0]}: {money(r[1])} to {money(r[2])}' for r in rows)) + '</desc>',
         f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<rect width="{W}" height="96" fill="{NAVY}"/>']
    for i, l in enumerate(textwrap.wrap(c['title'], 46)[:2]):
        s.append(f'<text x="32" y="{44 + i*32}" font-size="27" font-weight="800" fill="#FFFFFF">{esc(l)}</text>')
    if len(textwrap.wrap(c['title'], 46)) == 1:
        s.append(f'<text x="32" y="78" font-size="17" fill="#BAE6FD">Published national ranges · 2026</text>')
    for i in range(nt + 1):
        v = vmax * i / nt
        s.append(f'<line x1="{x(v):.1f}" y1="{top-14}" x2="{x(v):.1f}" y2="{top + rowh*len(rows) - 20}" stroke="{LINE}" stroke-width="1.5"/>')
        s.append(f'<text x="{x(v):.1f}" y="{top-22}" font-size="17" text-anchor="{"start" if i == 0 else ("end" if i == nt else "middle")}" fill="{MUTED}">{money(v)}</text>')
    for i, (label, lo, hi) in enumerate(rows):
        y = top + i * rowh
        s.append(f'<text x="{left}" y="{y+22}" font-size="21" fill="{INK}">{esc(label)}</text>')
        bx, bw = x(lo), max(x(hi) - x(lo), 8)
        s.append(f'<rect x="{bx:.1f}" y="{y+34}" width="{bw:.1f}" height="28" rx="14" fill="{BLUE}"/>')
        txt = f'{money(lo)} – {money(hi)}'
        if x(hi) + 12 + len(txt) * 12 < W:
            s.append(f'<text x="{x(hi)+12:.1f}" y="{y+56}" font-size="21" font-weight="700" fill="{NAVY}">{txt}</text>')
        elif bx - 12 - len(txt) * 12 > 0:
            s.append(f'<text x="{bx-12:.1f}" y="{y+56}" font-size="21" font-weight="700" text-anchor="end" fill="{NAVY}">{txt}</text>')
        else:
            s.append(f'<text x="{bx+bw/2:.1f}" y="{y+55}" font-size="20" font-weight="700" text-anchor="middle" fill="#FFFFFF">{txt}</text>')
    foot = 'Sources: ' + c['sources'] + '. Checked Dec 14, 2026. Ranges as published; local quotes vary. Not a quote from WaterFiltrationMaintenance.com.'
    for i, l in enumerate(textwrap.wrap(foot, 84)[:3]):
        s.append(f'<text x="32" y="{H-66+i*22}" font-size="16" fill="{MUTED}">{esc(l)}</text>')
    s.append('</svg>')
    open(os.path.join(ROOT, 'source', 'diagrams', f'cost-{slug}.svg'), 'w').write('\n'.join(s))


def main():
    spec = importlib.util.spec_from_file_location('costs', os.path.join(ROOT, 'source', 'new-pages', 'costs.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for slug, c in m.CHARTS.items():
        draw(m, slug, c)
    print('cost charts', len(m.CHARTS))


if __name__ == '__main__':
    main()
