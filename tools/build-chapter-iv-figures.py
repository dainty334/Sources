# Draws the Chapter IV figures. Each figure is described once below and saved twice in attachments/:
# a .png for the Word file and an editable .drawio file, so the two always match.
#
# Usage (from the vault root): python tools/build-chapter-iv-figures.py
import math
import os
from xml.sax.saxutils import quoteattr
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'attachments')
S = 4  # pixels per drawing unit


def font(units, bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf', int(units * S))


def cycle(name, steps, centre, w=560, h=470, r=165, box=(132, 50)):
    """A ring of rounded boxes joined by clockwise arrows, with a label in the middle."""
    cx, cy = w / 2, h / 2
    bw, bh = box
    n = len(steps)
    pos = [(cx + r * math.sin(2 * math.pi * i / n), cy - r * math.cos(2 * math.pi * i / n)) for i in range(n)]

    im = Image.new('RGB', (w * S, h * S), 'white')
    d = ImageDraw.Draw(im)
    lw = S // 2 + 2

    # Arrows along the ring from each box to the next, drawn first so the boxes sit on top.
    pad = 7  # space left between an arrow and a box edge

    def outside(p):
        return all(abs(p[0] - x) > bw / 2 + pad or abs(p[1] - y) > bh / 2 + pad for x, y in pos)

    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        arc = [(cx + r * math.sin(a0 + (a1 - a0) * t / 400), cy - r * math.cos(a0 + (a1 - a0) * t / 400)) for t in range(401)]
        pts = [p for p in arc if outside(p)]  # keep only the part of the ring between the two boxes
        d.line([(x * S, y * S) for x, y in pts], fill='black', width=lw, joint='curve')
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        ang = math.atan2(y2 - y1, x2 - x1)
        tip, size = (x2 * S, y2 * S), 12 * S
        d.polygon([tip, (tip[0] - size * math.cos(ang - 0.45), tip[1] - size * math.sin(ang - 0.45)),
                   (tip[0] - size * math.cos(ang + 0.45), tip[1] - size * math.sin(ang + 0.45))], fill='black')

    for (x, y), text in zip(pos, steps):
        d.rounded_rectangle([(x - bw / 2) * S, (y - bh / 2) * S, (x + bw / 2) * S, (y + bh / 2) * S],
                            radius=12 * S, fill='white', outline='black', width=lw)
        d.text((x * S, y * S), text, font=font(17, True), fill='black', anchor='mm')
    d.multiline_text((cx * S, cy * S), centre, font=font(15), fill='black', anchor='mm', align='center', spacing=4 * S)
    im.save(os.path.join(OUT, name + '.png'), dpi=(400, 400))

    # The same drawing as an editable draw.io file.
    cells = []
    for i, ((x, y), text) in enumerate(zip(pos, steps)):
        cells.append(f'<mxCell id="b{i}" value={quoteattr(text)} style="rounded=1;arcSize=24;whiteSpace=wrap;html=0;fontFamily=Arial;'
                     f'fontStyle=1;fontSize=17;fillColor=#FFFFFF;strokeColor=#000000;fontColor=#000000;" vertex="1" parent="1">'
                     f'<mxGeometry x="{x - bw / 2:g}" y="{y - bh / 2:g}" width="{bw}" height="{bh}" as="geometry"/></mxCell>')
    for i in range(n):
        cells.append(f'<mxCell id="e{i}" style="curved=1;endArrow=block;endFill=1;strokeColor=#000000;" edge="1" parent="1" '
                     f'source="b{i}" target="b{(i + 1) % n}"><mxGeometry relative="1" as="geometry"/></mxCell>')
    cells.append(f'<mxCell id="c" value={quoteattr(centre)} style="text;html=0;align=center;verticalAlign=middle;whiteSpace=wrap;'
                 f'fontFamily=Arial;fontSize=15;fontColor=#000000;" vertex="1" parent="1">'
                 f'<mxGeometry x="{cx - 90:g}" y="{cy - 40:g}" width="180" height="80" as="geometry"/></mxCell>')
    xml = ('<mxfile><diagram name="' + name + '"><mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
           + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>\n')
    with open(os.path.join(OUT, name + '.drawio'), 'w', encoding='utf-8') as f:
        f.write(xml)


# Figure 9: the five steps repeated in each sprint (Chapter IV opening).
cycle('chapter-iv-img01-agile-sprint-cycle', ['Plan', 'Design', 'Develop', 'Test', 'Review'],
      'Repeated in\neach sprint\n(Sprints 1 to 6)')
