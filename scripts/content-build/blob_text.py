import glob, json, re

# Alt text and captions for the base images that were replaced. The earlier text described
# labels on the old drawings, so it is rewritten here to match the pictures now on the site.
_BLOBS = __import__('json').load(open('source/image-blobs.json'))
_NOTE = 'Illustration, not a photo of a real installation or test.'
ALT = {
 'activated-carbon-media': 'Granular activated carbon pouring from a metal scoop into a glass beaker',
 'boiling-water-pot': 'Pot of water at a rolling boil on a gas stove',
 'concrete-septic-tank': 'Precast concrete septic tank with two access lids in an open excavation',
 'countertop-water-filter': 'Labeled cutaway of a countertop water filter connected to a kitchen faucet with a diverter valve',
 'distribution-box': 'Labeled open septic distribution box with inlet pipe, outlet pipes, drain field lines and a level on top',
 'drain-field-lawn': 'Open mowed lawn behind a house, the usual cover over a septic drain field',
 'faucet-mount-filter': 'Faucet-mounted water filter on a chrome kitchen faucet filling a glass',
 'french-drain-trench': 'French drain trench lined with filter fabric, with gravel and a black perforated pipe',
 'gravity-water-filter': 'Stainless steel gravity water filter on a kitchen counter beside a glass of water',
 'hardness-test-strip': 'Water test strip with colored pads held beside a glass of tap water',
 'low-pressure-shower': 'Showerhead giving a thin, weak spray in a tiled shower',
 'portable-softener-rv': 'Portable water softener tank connected by hoses to an RV water inlet at a campsite',
 'refrigerator-filter-change': 'Hand fitting a white water filter cartridge inside a refrigerator',
 'rust-stained-sink': 'Orange iron staining in a white sink basin below the faucet',
 'rv-hose-water-filter': 'Blue inline hose water filter with brass hose fittings on grass in front of an RV',
 'scale-on-faucet': 'White limescale crust on a chrome faucet aerator',
 'septic-risers-lids': 'Two green septic tank riser lids at ground level in a lawn',
 'sewer-cleanout': 'White sewer cleanout cap standing in a lawn beside a house foundation',
 'shower-filter': 'Inline shower filter fitted between the shower arm and the showerhead',
 'sink-p-trap': 'Hands removing the P-trap under a sink over a bucket',
 'softener-control-valve': 'Water softener control valve with display and buttons on top of a resin tank',
 'submersible-well-pump': 'Stainless steel submersible well pump with its power cable on a workbench',
 'sump-pump-pit': 'Submersible sump pump in a basement pit with float switch, discharge pipe and check valve',
 'tankless-water-heater': 'Wall-mounted tankless water heater with service valves and vent in a garage',
 'under-sink-ro-system': 'Under-sink reverse osmosis system with filter housings, storage tank and drinking water faucet',
 'water-softener-and-brine-tank': 'Labeled water softener with resin tank, control valve, brine line, brine tank, bypass valve and drain line',
 'well-pressure-gauge': 'Round water pressure gauge on a brass plumbing fitting',
 'well-pressure-tank-switch': 'Blue well pressure tank with a pressure gauge and pressure switch on the tank tee',
 'well-water-sample-bottle': 'Gloved hands filling a clear water sample bottle at a faucet',
 'wellhead-sanitary-cap': 'Steel well casing with a bolted sanitary well cap and electrical conduit in a grassy yard',
 'whole-house-filter-housings': 'Two whole-house filter housings with bypass pipe, shutoff valves and pressure gauges',
 'tds-meter': 'Hand dipping a pen-style TDS meter into a glass of tap water, display blank',
 'uv-system': 'Labeled whole-house UV system: sediment pre-filter, stainless UV chamber and controller on a copper water line',
 'water-heater-expansion-tank': 'Labeled tank water heater with an expansion tank on the cold supply and a relief valve with a discharge pipe',
 'rainwater-tank-first-flush': 'Labeled rainwater system: gutter and downspout, first-flush diverter, covered storage tank and outlet valve',
 'filter-cartridge-replacement': 'Labeled illustration of hands swapping a sediment cartridge in a whole-house filter',
}


def retext(text):
    for name, alt in ALT.items():
        src = _BLOBS[name]
        if src not in text:
            continue
        a = json.dumps(alt)[1:-1]
        cap = json.dumps(alt + '. ' + _NOTE)[1:-1]
        s = re.escape(src)
        text = re.sub(r'("src": "%s", "alt": ")(?:[^"\\]|\\.)*(")' % s, lambda m: m[1] + a + m[2], text)
        text = re.sub(r'("src": "%s", "alt": "(?:[^"\\]|\\.)*", "caption": ")(?:[^"\\]|\\.)*(")' % s, lambda m: m[1] + cap + m[2], text)
        text = re.sub(r'("imgSrc": "%s", "imgAlt": ")(?:[^"\\]|\\.)*(", "imgCap": ")(?:[^"\\]|\\.)*(")' % s,
                      lambda m: m[1] + a + m[2] + cap + m[3], text)
        text = re.sub(r'(<img src="%s" alt=")[^"]*(")' % s, lambda m: m[1] + alt + m[2], text)
        text = re.sub(r'(<img src="%s"[^>]*><figcaption[^>]*>)[^<]*(</figcaption>)' % s, lambda m: m[1] + alt + '. ' + _NOTE + m[2], text)
    return text


def apply_all():
    n = 0
    for f in glob.glob('source/canvas/*.dc.html'):
        old = open(f).read()
        new = retext(old)
        if new != old:
            open(f, 'w').write(new)
            n += 1
    print('image text updated in', n, 'pages')


if __name__ == '__main__':
    apply_all()
