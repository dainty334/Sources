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


class Fig:
    """A drawing made of boxes, lines and text, saved as a .png and as an editable .drawio file."""

    def __init__(self, name, w, h):
        self.name, self.w, self.h = name, w, h
        self.boxes, self.lines, self.texts = [], [], []

    # A box by its centre and size; `bold` and `round` set its look.
    def box(self, text, x, y, w, h, bold=False, round=False, size=13):
        self.boxes.append((text, x, y, w, h, bold, round, size))

    # A line through the given points; `arrow` puts an arrowhead at the last point.
    def line(self, pts, arrow=False, width=1.0):
        self.lines.append((pts, arrow, width))

    # Free text; `anchor` follows PIL ('lm' = left middle, 'mm' = centre).
    def text(self, text, x, y, size=12, bold=False, anchor='lm'):
        self.texts.append((text, x, y, size, bold, anchor))

    def save(self):
        im = Image.new('RGB', (self.w * S, self.h * S), 'white')
        d = ImageDraw.Draw(im)
        for pts, arrow, width in self.lines:
            lw = int((S // 2 + 2) * width)
            d.line([(x * S, y * S) for x, y in pts], fill='black', width=lw, joint='curve')
            if arrow:
                (x1, y1), (x2, y2) = pts[-2], pts[-1]
                ang = math.atan2(y2 - y1, x2 - x1)
                tip, size = (x2 * S, y2 * S), 12 * S
                d.polygon([tip, (tip[0] - size * math.cos(ang - 0.45), tip[1] - size * math.sin(ang - 0.45)),
                           (tip[0] - size * math.cos(ang + 0.45), tip[1] - size * math.sin(ang + 0.45))], fill='black')
        for text, x, y, w, h, bold, round_, size in self.boxes:
            rect = [(x - w / 2) * S, (y - h / 2) * S, (x + w / 2) * S, (y + h / 2) * S]
            if round_:
                d.rounded_rectangle(rect, radius=10 * S, fill='white', outline='black', width=S // 2 + 2)
            else:
                d.rectangle(rect, fill='white', outline='black', width=S // 2 + 2)
            d.multiline_text((x * S, y * S), text, font=font(size, bold), fill='black', anchor='mm', align='center', spacing=2 * S)
        for text, x, y, size, bold, anchor in self.texts:
            align = 'left' if anchor[0] == 'l' else 'center'
            d.multiline_text((x * S, y * S), text, font=font(size, bold), fill='black', anchor=anchor, align=align, spacing=2 * S)
        im.save(os.path.join(OUT, self.name + '.png'), dpi=(400, 400))

        cells = []
        for i, (text, x, y, w, h, bold, round_, size) in enumerate(self.boxes):
            style = ('rounded=1;arcSize=20;' if round_ else 'rounded=0;') + f'fontStyle={1 if bold else 0};fontSize={size};'
            cells.append(f'<mxCell id="b{i}" value={quoteattr(text)} style="{style}whiteSpace=wrap;html=0;fontFamily=Arial;'
                         f'fillColor=#FFFFFF;strokeColor=#000000;fontColor=#000000;" vertex="1" parent="1">'
                         f'<mxGeometry x="{x - w / 2:g}" y="{y - h / 2:g}" width="{w:g}" height="{h:g}" as="geometry"/></mxCell>')
        for i, (pts, arrow, width) in enumerate(self.lines):
            mids = ''.join(f'<mxPoint x="{px:g}" y="{py:g}"/>' for px, py in pts[1:-1])
            cells.append(f'<mxCell id="l{i}" style="endArrow={"block;endFill=1" if arrow else "none"};strokeColor=#000000;'
                         f'strokeWidth={width:g};rounded=0;" edge="1" parent="1"><mxGeometry relative="1" as="geometry">'
                         f'<mxPoint x="{pts[0][0]:g}" y="{pts[0][1]:g}" as="sourcePoint"/>'
                         f'<mxPoint x="{pts[-1][0]:g}" y="{pts[-1][1]:g}" as="targetPoint"/>'
                         + (f'<Array as="points">{mids}</Array>' if mids else '') + '</mxGeometry></mxCell>')
        for i, (text, x, y, size, bold, anchor) in enumerate(self.texts):
            left = anchor[0] == 'l'
            w = 220
            cells.append(f'<mxCell id="t{i}" value={quoteattr(text)} style="text;html=0;align={"left" if left else "center"};'
                         f'verticalAlign=middle;whiteSpace=wrap;fontFamily=Arial;fontSize={size};fontStyle={1 if bold else 0};'
                         f'fontColor=#000000;" vertex="1" parent="1"><mxGeometry x="{x if left else x - w / 2:g}" y="{y - 20:g}" '
                         f'width="{w}" height="40" as="geometry"/></mxCell>')
        xml = ('<mxfile><diagram name="' + self.name + '"><mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
               + ''.join(cells) + '</root></mxGraphModel></diagram></mxfile>\n')
        with open(os.path.join(OUT, self.name + '.drawio'), 'w', encoding='utf-8') as f:
            f.write(xml)


def fishbone(name, problem, bones, w=900, h=540):
    """Cause-and-effect diagram: the problem at the right, one slanted bone per category, causes on short ribs."""
    f = Fig(name, w, h)
    spine_y, head_x = h / 2, w - 165
    f.line([(30, spine_y), (head_x - 4, spine_y)], arrow=True, width=1.6)
    f.box(problem, head_x + 78, spine_y, 150, 110, bold=True)
    for i, (category, causes) in enumerate(bones):
        top = i % 2 == 0  # categories alternate above and below the spine
        end_x = 330 + 300 * (i // 2)  # where the bone meets the spine
        start = (end_x - 150, 62 if top else h - 62)
        f.line([start, (end_x, spine_y - 3 if top else spine_y + 3)], arrow=True, width=1.2)
        f.box(category, start[0], start[1] + (-22 if top else 22), 130, 32, bold=True, round=True, size=14)
        for j, cause in enumerate(causes):
            t = 0.28 + 0.36 * j  # how far along the bone the rib sits
            bx, by = start[0] + (end_x - start[0]) * t, start[1] + ((spine_y if top else spine_y) - start[1]) * t
            f.line([(bx - 170, by), (bx, by)], arrow=True, width=0.8)
            f.text(cause, bx - 168, by - 15, size=11.5)
    f.save()


def tree(name, root, branches, w=760, row=31, box=(158, 25)):
    """Functional decomposition: the root at the left, each level of functions in a column to its right.
    A first child sits on its parent's row, so the drawing stays short."""
    bw, bh = box
    cols = [95, 290, 485, 670]
    nodes = []  # (depth, text, parent index, row number)
    cursor = [0]

    def walk(items, depth, parent):
        for i, item in enumerate(items):
            text, kids = (item, []) if isinstance(item, str) else item
            if i == 0 and parent >= 0:
                r = nodes[parent][3]  # first child: same row as the parent
            else:
                r = cursor[0]
            cursor[0] = max(cursor[0], r + 1)
            nodes.append((depth, text, parent, r))
            walk(kids, depth + 1, len(nodes) - 1)

    walk(branches, 1, -1)
    h = int(row * cursor[0] + 30)
    f = Fig(name, w, h)

    def y(r):
        return 22 + row * r

    ry = (y(0) + y(max(n[3] for n in nodes if n[0] == 1))) / 2
    f.box(root, cols[0], ry, bw - 40, 40, bold=True, round=True, size=15)
    for depth, text, parent, r in nodes:
        x = cols[depth]
        if parent < 0:
            px, py = cols[0] + (bw - 40) / 2, ry
        else:
            px, py = cols[nodes[parent][0]] + bw / 2, y(nodes[parent][3])
        mid = x - bw / 2 - 14
        f.line([(px, py), (mid, py), (mid, y(r)), (x - bw / 2, y(r))], width=0.8)
        f.box(text, x, y(r), bw, bh, bold=depth == 1, size=12)
    f.save()


# Figure 9: the five steps repeated in each sprint (Chapter IV opening).
cycle('chapter-iv-img01-agile-sprint-cycle', ['Plan', 'Design', 'Develop', 'Test', 'Review'],
      'Repeated in\neach sprint\n(Sprints 1 to 6)')


# Figure 10: causes of slow recall of basic division facts (Chapter IV, Fishbone Diagram).
fishbone('chapter-iv-img02-fishbone', 'Grade 4 learners\nrecall basic\ndivision facts\nslowly', [
    ('Method', ['Repeated drills without\ngame elements', 'Answers checked only\nafter work is handed in']),
    ('People', ['Learners count on\ntheir fingers', 'Learners may lose interest\nin repeated drills']),
    ('Materials', ['Textbook and worksheets\nare the main materials', 'Worksheets cannot mark\nan answer as it is written']),
    ('Environment', ['Few chances for engaging\npractice outside class']),
])

# Figure 11: the functions of DiviRush (Chapter IV, Functional Decomposition Diagram).
tree('chapter-iv-img03-functional-decomposition', 'DiviRush', [
    ('Start-up Menu', ['Tap to Start']),
    ('Profile', ['Welcome screen', 'Profile screen']),
    ('Play', ['Episode Select',
              ('Division Words', ['Words Select', 'Words levels']),
              ('Fact episodes', ['Difficulty Select', 'Level Select', 'Play screen', 'Paused card', 'Level End'])]),
    ('How to Play', ['Eight picture lessons', 'Try it! item']),
    ('Trophies', ['Trophies tab', 'Records tab']),
    ('Settings', ['Music and sound', 'Vibration', 'Vinculum', 'Show solution']),
    ('Exit', ['Leave DiviRush? card', 'Save and close']),
])
