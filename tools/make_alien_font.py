"""Draws the site's invented alphabet and saves it as a font. Needs fonttools, brotli and shapely. Only needed if you change the letters."""
import math, sys
from shapely.geometry import LineString, Point
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
W = 62  # stroke
def arc(x, y, r, a, b, n=28): return LineString([(x + r * math.cos(math.radians(a + (b - a) * i / n)), y + r * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]).buffer(W / 2, cap_style=1)
ring = lambda x, y, r: arc(x, y, r, 0, 360, 48)
bar = lambda *p: LineString(p).buffer(W / 2, cap_style=1, join_style=1)
dot = lambda x, y, r=52: Point(x, y).buffer(r)
G = {  # vowels are rings, consonants are hooks and stems; dots change the sound
 'a': [ring(250, 250, 170), dot(250, 250)], 'e': [ring(250, 250, 170), bar((250, 250), (250, 640))], 'i': [ring(250, 230, 120), dot(250, 520)], 'o': [ring(250, 330, 230)], 'u': [arc(250, 270, 190, 180, 360), dot(250, 300)],
 'b': [bar((110, 0), (110, 660)), arc(110, 200, 180, -90, 90)], 'c': [arc(270, 330, 200, 60, 300)], 'd': [bar((390, 0), (390, 660)), arc(390, 460, 180, 90, 270)], 'f': [arc(250, 480, 170, 0, 180), bar((250, 650), (250, 0))], 'g': [arc(250, 250, 190, 0, 270), dot(250, 560)],
 'h': [bar((110, 0), (110, 660)), bar((390, 0), (390, 330)), arc(250, 330, 140, 0, 180)], 'j': [bar((330, 660), (330, 150)), arc(200, 150, 130, 180, 360), dot(130, 520)], 'k': [bar((110, 0), (110, 660)), dot(330, 160), dot(330, 500)], 'l': [bar((140, 660), (140, 170)), arc(280, 170, 140, 180, 340)],
 'm': [arc(150, 260, 110, 0, 180), arc(370, 260, 110, 0, 180), bar((260, 260), (260, 0))], 'n': [arc(250, 250, 170, 0, 180), bar((80, 250), (80, 0)), dot(420, 40)], 'p': [bar((110, -100), (110, 520)), arc(110, 340, 180, -90, 90), dot(420, 620)], 'q': [ring(230, 370, 150), bar((380, 370), (380, -80))], 'r': [bar((120, 0), (120, 500)), arc(280, 340, 160, 20, 180)],
 's': [arc(250, 470, 130, 0, 270), arc(250, 210, 130, 180, 450)], 't': [bar((250, 0), (250, 660)), arc(250, 470, 170, 200, 340)], 'v': [bar((90, 520), (250, 40), (410, 520)), dot(250, 560)], 'w': [arc(150, 260, 110, 180, 360), arc(370, 260, 110, 180, 360), bar((260, 260), (260, 520))],
 'x': [arc(60, 270, 190, -70, 70), arc(440, 270, 190, 110, 250)], 'y': [arc(250, 460, 170, 180, 360), bar((250, 290), (250, -80)), dot(250, 600)], 'z': [bar((90, 520), (400, 520)), arc(250, 200, 180, 90, 270 + 60)]}
order = ['.notdef', 'space'] + list(G); cmap = {32: 'space'}; glyphs = {}; adv = {}
for n in ('.notdef', 'space'): glyphs[n] = TTGlyphPen(None).glyph(); adv[n] = (280, 0)
for k, parts in G.items():
    s = unary_union(parts).simplify(1.2); pen = TTGlyphPen(None)
    for g in (s.geoms if s.geom_type == 'MultiPolygon' else [s]):
        g = orient(g, -1)
        for r in [g.exterior, *g.interiors]:
            c = [(round(x), round(y)) for x, y in r.coords][:-1]; pen.moveTo(c[0]); [pen.lineTo(q) for q in c[1:]]; pen.closePath()
    b = s.bounds; glyphs[k] = pen.glyph(); adv[k] = (round(b[2] + 55), round(b[0])); cmap[ord(k)] = k; cmap[ord(k.upper())] = k
fb = FontBuilder(1000, isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs); fb.setupHorizontalMetrics(adv); fb.setupHorizontalHeader(ascent=800, descent=-200); fb.setupNameTable(dict(familyName='Arrival', styleName='Regular')); fb.setupOS2(sTypoAscender=800, usWinAscent=800, usWinDescent=200); fb.setupPost()
fb.font.flavor = 'woff2'; fb.save(sys.argv[1] if len(sys.argv) > 1 else 'fonts/arrival.woff2')
