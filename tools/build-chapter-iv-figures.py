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


class Uml(Fig):
    """Fig with the UML shapes Chapter IV needs: ellipses, diamonds, start and end dots, actors,
    class boxes, dashed lines and labelled arrows."""

    def __init__(self, name, w, h):
        super().__init__(name, w, h)
        self.shapes = []  # (kind, x, y, w, h, text)
        self.dashes = []  # (points, arrow)
        self.labels = []  # (text, x, y, size, anchor)

    def ellipse(self, text, x, y, w, h):
        self.shapes.append(('ellipse', x, y, w, h, text))

    def diamond(self, x, y, text='', w=30, h=30):
        self.shapes.append(('diamond', x, y, w, h, text))

    def dot(self, x, y, final=False):
        self.shapes.append(('end' if final else 'start', x, y, 20, 20, ''))

    def actor(self, x, y, text):
        self.shapes.append(('actor', x, y, 30, 70, text))

    def dash(self, pts, arrow=False):
        self.dashes.append((pts, arrow))

    def label(self, text, x, y, size=11, anchor='mm'):
        self.labels.append((text, x, y, size, anchor))

    # A class box: name on top, then the fields, then the functions, each part under a line.
    def uml_class(self, x, y, w, name, fields, funcs, size=10.5):
        line_h = size * 1.32
        parts = [(name, 1, True), ('\n'.join(fields), max(1, len(fields)), False), ('\n'.join(funcs), max(1, len(funcs)), False)]
        total = sum(n * line_h + 8 for _, n, _ in parts)
        top = y - total / 2
        for text, n, bold in parts:
            hh = n * line_h + 8
            self.shapes.append(('class', x, top + hh / 2, w, hh, (text, bold, size)))
            top += hh
        return y - total / 2, y + total / 2  # top and bottom, for connecting lines

    def entity(self, x, y, w, name, attrs, size=10.5):
        """Entity box for the entity relationship diagram: the name on top, its attributes below."""
        line_h = size * 1.32
        head, body = line_h + 8, len(attrs) * line_h + 8
        top = y - (head + body) / 2
        self.shapes.append(('class', x, top + head / 2, w, head, (name, True, size)))
        self.shapes.append(('class', x, top + head + body / 2, w, body, ('\n'.join(attrs), False, size)))
        return top, top + head + body  # top and bottom, for connecting lines

    def save(self):
        super().save()  # boxes, lines and text first (written again below with the UML shapes on top)
        im = Image.open(os.path.join(OUT, self.name + '.png'))
        d = ImageDraw.Draw(im)
        lw = S // 2 + 2

        def arrowhead(p1, p2, open_=False):
            ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
            tip, size = (p2[0] * S, p2[1] * S), 11 * S
            a = (tip[0] - size * math.cos(ang - 0.45), tip[1] - size * math.sin(ang - 0.45))
            b = (tip[0] - size * math.cos(ang + 0.45), tip[1] - size * math.sin(ang + 0.45))
            if open_:
                d.line([a, tip, b], fill='black', width=lw)
            else:
                d.polygon([tip, a, b], fill='black')

        for pts, arrow in self.dashes:
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                length = math.hypot(x2 - x1, y2 - y1)
                steps = max(1, int(length / 9))
                for k in range(0, steps, 2):
                    a, b = k / steps, min(1, (k + 1) / steps)
                    d.line([((x1 + (x2 - x1) * a) * S, (y1 + (y2 - y1) * a) * S),
                            ((x1 + (x2 - x1) * b) * S, (y1 + (y2 - y1) * b) * S)], fill='black', width=lw - 1)
            if arrow:
                arrowhead(pts[-2], pts[-1], open_=True)
        for kind, x, y, w, h, text in self.shapes:
            l, t, r, b = (x - w / 2) * S, (y - h / 2) * S, (x + w / 2) * S, (y + h / 2) * S
            if kind == 'ellipse':
                d.ellipse([l, t, r, b], fill='white', outline='black', width=lw)
                d.multiline_text((x * S, y * S), text, font=font(11.5), fill='black', anchor='mm', align='center', spacing=2 * S)
            elif kind == 'diamond':
                pts = [(x * S, t), (r, y * S), (x * S, b), (l, y * S)]
                d.polygon(pts, fill='white')
                d.line(pts + [pts[0], pts[1]], fill='black', width=lw, joint='curve')
                if text:
                    d.text((x * S, y * S), text, font=font(9), fill='black', anchor='mm')
            elif kind == 'start':
                d.ellipse([l, t, r, b], fill='black')
            elif kind == 'end':
                d.ellipse([l, t, r, b], fill='white', outline='black', width=lw)
                g = 5 * S
                d.ellipse([l + g, t + g, r - g, b - g], fill='black')
            elif kind == 'actor':
                hx, hy = x * S, (y - 26) * S
                d.ellipse([hx - 9 * S, hy - 9 * S, hx + 9 * S, hy + 9 * S], outline='black', width=lw)
                d.line([(hx, hy + 9 * S), (hx, (y + 8) * S)], fill='black', width=lw)
                d.line([((x - 16) * S, (y - 6) * S), ((x + 16) * S, (y - 6) * S)], fill='black', width=lw)
                d.line([((x - 13) * S, (y + 30) * S), (hx, (y + 8) * S), ((x + 13) * S, (y + 30) * S)], fill='black', width=lw)
                d.text((hx, (y + 44) * S), text, font=font(12, True), fill='black', anchor='mm')
            elif kind == 'class':
                body, bold, size = text
                d.rectangle([l, t, r, b], fill='white', outline='black', width=lw)
                if bold:
                    d.text((x * S, y * S), body, font=font(size + 1.5, True), fill='black', anchor='mm')
                elif body:
                    d.multiline_text((l + 5 * S, y * S), body, font=font(size), fill='black', anchor='lm', spacing=int(size * .32 * S))
        for text, x, y, size, anchor in self.labels:
            box = d.multiline_textbbox((x * S, y * S), text, font=font(size), anchor=anchor, spacing=2 * S)
            d.rectangle([box[0] - S, box[1] - S, box[2] + S, box[3] + S], fill='white')  # keeps lines from crossing the words
            d.multiline_text((x * S, y * S), text, font=font(size), fill='black', anchor=anchor,
                             align='left' if anchor[0] == 'l' else 'center', spacing=2 * S)
        im.save(os.path.join(OUT, self.name + '.png'), dpi=(400, 400))

        # Add the UML shapes to the .drawio file that Fig.save wrote.
        path = os.path.join(OUT, self.name + '.drawio')
        xml = open(path, encoding='utf-8').read()
        cells = []
        styles = {'ellipse': 'ellipse;', 'diamond': 'rhombus;', 'start': 'ellipse;fillColor=#000000;',
                  'end': 'ellipse;shape=doubleEllipse;fillColor=#000000;', 'actor': 'shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;'}
        for i, (kind, x, y, w, h, text) in enumerate(self.shapes):
            if kind == 'class':
                body, bold, size = text
                style = f'rounded=0;align={"center" if bold else "left"};spacingLeft=5;fontStyle={1 if bold else 0};fontSize={size};fillColor=#FFFFFF;'
                value = body
            else:
                style = styles[kind] + ('' if 'fillColor' in styles[kind] else 'fillColor=#FFFFFF;') + 'fontSize=11;'
                value = text
            cells.append(f'<mxCell id="u{i}" value={quoteattr(value)} style="{style}whiteSpace=wrap;html=0;fontFamily=Arial;'
                         f'strokeColor=#000000;fontColor=#000000;" vertex="1" parent="1">'
                         f'<mxGeometry x="{x - w / 2:g}" y="{y - h / 2:g}" width="{w:g}" height="{h:g}" as="geometry"/></mxCell>')
        for i, (pts, arrow) in enumerate(self.dashes):
            mids = ''.join(f'<mxPoint x="{px:g}" y="{py:g}"/>' for px, py in pts[1:-1])
            cells.append(f'<mxCell id="d{i}" style="dashed=1;endArrow={"open" if arrow else "none"};strokeColor=#000000;" edge="1" parent="1">'
                         f'<mxGeometry relative="1" as="geometry"><mxPoint x="{pts[0][0]:g}" y="{pts[0][1]:g}" as="sourcePoint"/>'
                         f'<mxPoint x="{pts[-1][0]:g}" y="{pts[-1][1]:g}" as="targetPoint"/>'
                         + (f'<Array as="points">{mids}</Array>' if mids else '') + '</mxGeometry></mxCell>')
        for i, (text, x, y, size, anchor) in enumerate(self.labels):
            left = anchor[0] == 'l'
            cells.append(f'<mxCell id="q{i}" value={quoteattr(text)} style="text;html=0;align={"left" if left else "center"};verticalAlign=middle;'
                         f'whiteSpace=wrap;fontFamily=Arial;fontSize={size};fontColor=#000000;" vertex="1" parent="1">'
                         f'<mxGeometry x="{x if left else x - 110:g}" y="{y - 16:g}" width="220" height="32" as="geometry"/></mxCell>')
        xml = xml.replace('</root>', ''.join(cells) + '</root>')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(xml)


def sequence(name, heads, messages, w=None, gap=34, top=40):
    """Sequence diagram: one lifeline per head; each message is (from, to, text, kind) with kind
    'call' (solid arrow), 'back' (dashed return) or 'self' (a loop on one lifeline)."""
    col = 150
    w = w or col * len(heads) + 20
    h = int(top + 60 + gap * len(messages) + 40)
    f = Uml(name, w, h)
    xs = {k: 85 + col * i for i, (k, _) in enumerate(heads)}
    for k, text in heads:
        if k == 'learner':
            f.actor(xs[k], top + 10, text)
        else:
            f.box(text, xs[k], top + 12, 132, 36, bold=True, size=11.5)
        f.dash([(xs[k], top + 32 if k != 'learner' else top + 64), (xs[k], h - 20)])
    y = top + 92
    for src, dst, text, kind in messages:
        x1, x2 = xs[src], xs[dst]
        if kind == 'self':
            f.line([(x1, y - 6), (x1 + 34, y - 6), (x1 + 34, y + 8), (x1 + 3, y + 8)], arrow=True, width=0.8)
            f.label(text, x1 + 40, y + 1, size=10, anchor='lm')
        else:
            pts = [(x1, y), (x2 + (-3 if x2 > x1 else 3), y)]
            if kind == 'back':
                f.dash(pts, arrow=True)
            else:
                f.line(pts, arrow=True, width=0.8)
            f.label(text, (x1 + x2) / 2, y - 10, size=10)
        y += gap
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


def frame(f, x1, y1, x2, y2, text):
    """A UML frame (for example a loop) drawn as four lines with its name at the top left."""
    f.line([(x1, y1), (x2, y1), (x2, y2), (x1, y2), (x1, y1)], width=0.7)
    f.line([(x1, y1 + 18), (x1 + 112, y1 + 18), (x1 + 120, y1 + 10), (x1 + 120, y1)], width=0.7)
    f.label(text, x1 + 4, y1 + 9, size=9.5, anchor='lm')


def activity(name, w, h, nodes, edges):
    """UML activity diagram. nodes: key -> (kind, x, y, text) with kind start, end, act or dec.
    edges: (from, side, to, side, via points, label, label position)."""
    f = Uml(name, w, h)
    size = {'start': (20, 20), 'end': (20, 20), 'act': (170, 40), 'dec': (34, 34)}

    def point(key, side):
        kind, x, y, _ = nodes[key]
        bw, bh = size[kind]
        return {'top': (x, y - bh / 2), 'bottom': (x, y + bh / 2), 'left': (x - bw / 2, y), 'right': (x + bw / 2, y)}[side]

    for a, sa, b, sb, via, label, at in edges:
        pts = [point(a, sa)] + list(via) + [point(b, sb)]
        f.line(pts, arrow=True, width=0.8)
        if label:
            lx, ly = at if at else (pts[0][0] + 8, pts[0][1] + 10)
            f.label(label, lx, ly, size=10, anchor='lm')
    for key, (kind, x, y, text) in nodes.items():
        if kind in ('start', 'end'):
            f.dot(x, y, final=kind == 'end')
        elif kind == 'act':
            f.box(text, x, y, *size['act'], round=True, size=11.5)
        else:
            f.diamond(x, y)
            if text:
                f.label(text, x - 22, y - 20, size=10.5, anchor='rm')  # the question sits above-left of its diamond
    f.save()


# Figure 12: what the learner can do in DiviRush (Object Modeling, Use Case Diagram).
uc = Uml('chapter-iv-img04-use-case', 700, 560)
cases = ['Create a profile', 'Change the profile', 'View the How to Play lessons', 'Play a Words level',
         'Play a fact level', 'See how to solve a missed item', 'Pause a level', 'View trophies and records',
         'Change the settings', 'Exit the game']
uc.line([(230, 20), (680, 20), (680, 540), (230, 540), (230, 20)], width=1.0)
uc.label('DiviRush', 455, 38, size=14)
uc.actor(90, 270, 'Learner')
for i, text in enumerate(cases):
    y = 78 + 49 * i
    uc.line([(110, 262), (330, y)], width=0.7)
    uc.ellipse(text, 455, y, 250, 38)
uc.save()

# Figure 13: the main GDScript classes and how they connect (Object Modeling, Class Diagram).
cd = Uml('chapter-iv-img05-class-diagram', 950, 830)
X = [130, 365, 600, 830]
R = [70, 235, 405, 575, 740]
links = [((480, R[0]), (X[0], R[1])), ((480, R[0]), (480, R[1])), ((480, R[0]), (X[3], R[0])),
         ((480, R[1]), (X[3], R[1])), ((480, R[1]), (X[1], R[2])), ((480, R[1]), (X[2], R[2])), ((480, R[1]), (X[3], R[2])),
         ((X[0], R[1]), (X[0], R[2])), ((X[0], R[2]), (X[0], R[3])), ((X[0], R[3]), (X[0], R[4])),
         ((X[1], R[3]), (X[0], R[4])), ((X[1], R[4]), (X[0], R[4])), ((X[1], R[3]), (X[2], R[4])),
         ((X[2], R[3]), (X[3], R[4])), ((X[3], R[3]), (X[2], R[2]))]
for a, b in links:
    cd.line([a, b], width=0.7)
cd.uml_class(480, R[0], 200, 'ScreenBase', ['(one script per screen)'], ['add_header()', 'show_hint()', 'go_back()'])
cd.uml_class(X[3], R[0], 200, 'Audio', [], ['play_music()', 'play_sfx()'])
cd.uml_class(X[0], R[1], 200, 'Game', ['episodes', 'episode, difficulty, level'], ['go_to()', 'level_data()', 'quit_game()'])
cd.uml_class(480, R[1], 200, 'Save', ['progress, records', 'profile, settings'], ['record_result()', 'record_words()', 'save_now()'])
cd.uml_class(X[3], R[1], 200, 'SaveStore', ['path'], ['save()', 'load_into()'])
cd.uml_class(X[0], R[2], 200, 'EpisodeData', ['number, title', 'levels'], [])
cd.uml_class(X[1], R[2], 200, 'Progress', ['bests', 'words_best'], ['is_passed()', 'record_words()'])
cd.uml_class(X[2], R[2], 200, 'Records', ['levels_played', 'correct_total, best_streak', 'trophies'], ['add_play()'])
cd.uml_class(X[3], R[2], 200, 'Profile', ['nickname, buddy', 'featured'], ['is_valid()'])
cd.uml_class(X[0], R[3], 200, 'LevelData', ['number, label', 'items'], [])
cd.uml_class(X[1], R[3], 200, 'LevelRun', ['items, difficulty', 'score, correct_count', 'streak'], ['submit_answer()', 'time_out()', 'stars()'])
cd.uml_class(X[2], R[3], 200, 'WordsRun', ['questions, index', 'correct_count'], ['submit()', 'passed()'])
cd.uml_class(X[3], R[3], 200, 'Trophies', [], ['award()', 'is_goal_met()'])
cd.uml_class(X[0], R[4], 200, 'DivisionItem', ['dividend, divisor', 'quotient, hidden'], ['correct_answer()', 'wrong_for()'])
cd.uml_class(X[1], R[4], 200, 'WorkedSolution', [], ['for_item()'])
cd.uml_class(X[3], R[4], 200, 'WordsQuestions', ['PASS_MARK = 4'], ['for_difficulty()'])
cd.uml_class(X[2], R[4], 200, 'StarRules', [], ['stars_for()', 'is_pass()'])
cd.save()

# Figure 14: starting the game and making a profile (Object Modeling, Sequence Diagram 1).
sequence('chapter-iv-img06-sequence-startup', [('learner', 'Learner'), ('start', 'Start-up Menu'), ('save', 'Save'),
         ('welcome', 'Welcome screen'), ('lessons', 'How to Play'), ('menu', 'Main Menu')], [
    ('learner', 'start', 'Open the game', 'call'),
    ('start', 'save', 'Load the saved data', 'call'),
    ('save', 'start', 'Progress, settings, profile', 'back'),
    ('learner', 'start', 'Tap to Start', 'call'),
    ('start', 'start', 'Is a nickname saved?', 'self'),
    ('start', 'menu', '[Nickname saved] Open the Main Menu', 'call'),
    ('start', 'welcome', '[No nickname] Open Welcome', 'call'),
    ('learner', 'welcome', 'Enter nickname, choose buddy', 'call'),
    ('welcome', 'save', 'Save the profile', 'call'),
    ('welcome', 'lessons', 'Open the lessons', 'call'),
    ('lessons', 'menu', 'Open the Main Menu', 'call'),
])

# Figure 15: playing a fact level (Object Modeling, Sequence Diagram 2), with the 10 items in a loop frame.
seq_fact = [
    ('learner', 'play', 'Start a level', 'call'),
    ('play', 'run', 'New run: 10 shuffled items', 'call'),
    ('run', 'play', 'Item and answer choices', 'back'),
    ('play', 'play', 'Start the timer', 'self'),
    ('learner', 'play', 'Tap a bubble', 'call'),
    ('play', 'run', 'submit_answer()', 'call'),
    ('run', 'play', 'Right or wrong, points', 'back'),
    ('play', 'learner', 'Feedback or solution card', 'back'),
    ('play', 'save', 'record_result()', 'call'),
    ('save', 'save', 'Save bests, award trophies', 'self'),
    ('save', 'play', 'New best, new trophies', 'back'),
    ('play', 'end', 'Show the result', 'call'),
    ('end', 'learner', 'Stars, score, time', 'back'),
]
_old_save = Uml.save


def _with_frame(x1, i1, i2, x2, text, top=40, gap=34):
    """Wraps Uml.save once so the next saved figure gets a loop frame around messages i1 to i2."""
    def patched(self):
        y1, y2 = top + 92 + gap * i1 - 26, top + 92 + gap * i2 + 14
        frame(self, x1, y1, x2, y2, text)
        Uml.save = _old_save
        _old_save(self)
    Uml.save = patched


_with_frame(20, 2, 7, 600, 'loop [10 items]')
sequence('chapter-iv-img07-sequence-fact-level', [('learner', 'Learner'), ('play', 'Play screen'), ('run', 'LevelRun'),
         ('save', 'Save'), ('end', 'Level End')], seq_fact)

# Figure 16: playing a Words level (Object Modeling, Sequence Diagram 3).
_with_frame(20, 2, 6, 450, 'loop [5 questions]')
sequence('chapter-iv-img08-sequence-words-level', [('learner', 'Learner'), ('words', 'Words screen'), ('run', 'WordsRun'),
         ('save', 'Save')], w=760, messages=[
    ('learner', 'words', 'Start a Words level', 'call'),
    ('words', 'run', 'New run: 5 shuffled questions', 'call'),
    ('run', 'words', 'Question and choices', 'back'),
    ('learner', 'words', 'Tap an answer', 'call'),
    ('words', 'run', 'submit()', 'call'),
    ('run', 'words', 'Right or wrong', 'back'),
    ('words', 'learner', 'Green and red buttons', 'back'),
    ('words', 'save', 'record_words()', 'call'),
    ('save', 'save', 'Save the best, award trophies', 'self'),
    ('save', 'words', 'Passed, new trophies', 'back'),
    ('words', 'learner', '"4 of 5 right"', 'back'),
])

# Figure 17: using DiviRush from start to exit (Object Modeling, Activity Diagram 1).
activity('chapter-iv-img09-activity-app', 580, 750, {
    's': ('start', 290, 25, ''), 'open': ('act', 290, 75, 'Open DiviRush'), 'su': ('act', 290, 140, 'Show the Start-up Menu'),
    'd1': ('dec', 290, 205, 'Nickname saved?'), 'wel': ('act', 470, 265, 'Enter nickname\nand buddy'),
    'les': ('act', 470, 330, 'View the lessons'), 'menu': ('act', 290, 400, 'Show the Main Menu'),
    'd2': ('dec', 290, 465, 'Choice?'), 'play': ('act', 110, 540, 'Play a level'),
    'oth': ('act', 290, 540, 'View lessons, trophies,\nsettings or profile'), 'ex': ('act', 470, 540, 'Tap Exit'),
    'd3': ('dec', 470, 605, 'Exit?'), 'sv': ('act', 470, 665, 'Save the data'), 'e': ('end', 470, 722, ''),
}, [
    ('s', 'bottom', 'open', 'top', [], None, None), ('open', 'bottom', 'su', 'top', [], None, None),
    ('su', 'bottom', 'd1', 'top', [], None, None),
    ('d1', 'right', 'wel', 'top', [(470, 205)], 'No', (320, 195)), ('wel', 'bottom', 'les', 'top', [], None, None),
    ('les', 'bottom', 'menu', 'right', [(470, 400)], None, None),
    ('d1', 'bottom', 'menu', 'top', [], 'Yes', (298, 240)), ('menu', 'bottom', 'd2', 'top', [], None, None),
    ('d2', 'left', 'play', 'top', [(110, 465)], 'Play', (130, 455)), ('d2', 'bottom', 'oth', 'top', [], 'Other', (298, 500)),
    ('d2', 'right', 'ex', 'top', [(470, 465)], 'Exit', (410, 455)),
    ('play', 'left', 'menu', 'left', [(8, 540), (8, 392), (205, 392)], None, None),
    ('oth', 'bottom', 'menu', 'left', [(290, 585), (16, 585), (16, 408), (205, 408)], None, None),
    ('ex', 'bottom', 'd3', 'top', [], None, None),
    ('d3', 'right', 'menu', 'right', [(572, 605), (572, 400)], 'No (Stay)', (495, 595)),
    ('d3', 'bottom', 'sv', 'top', [], 'Yes', (478, 628)), ('sv', 'bottom', 'e', 'top', [], None, None),
])

# Figure 18: one play of a fact level (Object Modeling, Activity Diagram 2).
activity('chapter-iv-img10-activity-fact-level', 600, 810, {
    's': ('start', 300, 25, ''), 'ch': ('act', 300, 75, 'Choose episode,\ndifficulty and level'),
    'show': ('act', 300, 140, 'Show an item and\nstart the timer'), 'dt': ('dec', 300, 205, 'Tapped in time?'),
    'to': ('act', 480, 270, 'Time out: count\nas wrong'), 'dc': ('dec', 300, 270, 'Correct?'),
    'pts': ('act', 112, 335, 'Add the points'), 'grn': ('act', 300, 335, 'Show the correct\nanswer in green'),
    'ds': ('dec', 300, 400, 'Show solution on?'), 'sol': ('act', 480, 400, 'Show the How to\nsolve it card'),
    'm': ('dec', 300, 465, ''), 'dm': ('dec', 300, 530, '10 items done?'),
    'cnt': ('act', 300, 595, 'Count the stars and\nsave the bests'), 'dp': ('dec', 300, 660, '8 or more correct?'),
    'nx': ('act', 480, 660, 'Open the next level'), 'le': ('act', 300, 725, 'Show Level End'), 'e': ('end', 300, 785, ''),
}, [
    ('s', 'bottom', 'ch', 'top', [], None, None), ('ch', 'bottom', 'show', 'top', [], None, None),
    ('show', 'bottom', 'dt', 'top', [], None, None),
    ('dt', 'right', 'to', 'top', [(480, 205)], 'No', (330, 195)), ('dt', 'bottom', 'dc', 'top', [], 'Yes', (308, 240)),
    ('dc', 'left', 'pts', 'top', [(112, 270)], 'Yes', (180, 260)), ('dc', 'bottom', 'grn', 'top', [], 'No', (308, 302)),
    ('to', 'bottom', 'grn', 'right', [(480, 335)], None, None),
    ('grn', 'bottom', 'ds', 'top', [], None, None),
    ('ds', 'right', 'sol', 'left', [], 'Yes', (325, 390)), ('ds', 'bottom', 'm', 'top', [], 'No', (308, 432)),
    ('sol', 'bottom', 'm', 'right', [(480, 465)], None, None),
    ('pts', 'bottom', 'm', 'left', [(112, 465)], None, None),
    ('m', 'bottom', 'dm', 'top', [], None, None),
    ('dm', 'left', 'show', 'left', [(12, 530), (12, 140)], 'No', (60, 520)),
    ('dm', 'bottom', 'cnt', 'top', [], 'Yes', (308, 562)), ('cnt', 'bottom', 'dp', 'top', [], None, None),
    ('dp', 'right', 'nx', 'left', [], 'Yes', (325, 650)), ('dp', 'bottom', 'le', 'top', [], 'No', (308, 692)),
    ('nx', 'bottom', 'le', 'right', [(480, 725)], None, None), ('le', 'bottom', 'e', 'top', [], None, None),
])

# Figure 19: one play of a Words level (Object Modeling, Activity Diagram 3).
activity('chapter-iv-img11-activity-words-level', 580, 745, {
    's': ('start', 290, 25, ''), 'ch': ('act', 290, 75, 'Choose a Words level'), 'q': ('act', 290, 140, 'Show a question'),
    'tap': ('act', 290, 200, 'Tap an answer'), 'dc': ('dec', 290, 265, 'Correct?'),
    'ok': ('act', 118, 330, 'Turn it green and\ncount one right'), 'no': ('act', 470, 330, 'Turn it red and\nshow the right one'),
    'm': ('dec', 290, 395, ''), 'dd': ('dec', 290, 460, '5 questions done?'), 'sv': ('act', 290, 525, 'Save the best result'),
    'dp': ('dec', 290, 590, '4 or more right?'), 'nx': ('act', 470, 590, 'Open the next Words\nlevel or Episode 2'),
    'res': ('act', 290, 655, 'Show the result'), 'e': ('end', 290, 715, ''),
}, [
    ('s', 'bottom', 'ch', 'top', [], None, None), ('ch', 'bottom', 'q', 'top', [], None, None),
    ('q', 'bottom', 'tap', 'top', [], None, None), ('tap', 'bottom', 'dc', 'top', [], None, None),
    ('dc', 'left', 'ok', 'top', [(118, 265)], 'Yes', (170, 255)), ('dc', 'right', 'no', 'top', [(470, 265)], 'No', (380, 255)),
    ('ok', 'bottom', 'm', 'left', [(118, 395)], None, None), ('no', 'bottom', 'm', 'right', [(470, 395)], None, None),
    ('m', 'bottom', 'dd', 'top', [], None, None),
    ('dd', 'left', 'q', 'left', [(14, 460), (14, 140)], 'No', (55, 450)),
    ('dd', 'bottom', 'sv', 'top', [], 'Yes', (298, 492)), ('sv', 'bottom', 'dp', 'top', [], None, None),
    ('dp', 'right', 'nx', 'left', [], 'Yes', (315, 580)), ('dp', 'bottom', 'res', 'top', [], 'No', (298, 622)),
    ('nx', 'bottom', 'res', 'right', [(470, 655)], None, None), ('res', 'bottom', 'e', 'top', [], None, None),
])


# Figure 20: the saved data in user://save.cfg and how its parts connect (Design, Data Design).
er = Uml('chapter-iv-img12-entity-relationship', 950, 490)
_, sb = er.entity(475, 45, 210, 'Save File (save.cfg)', ['version = 6'])
kids = [(100, 'Profile', ['nickname', 'buddy', 'featured'], '1'),
        (288, 'Settings', ['music, sfx, vibration', 'vinculum, solution'], '1'),
        (475, 'Records', ['levels_played', 'correct_total', 'best_streak', 'seconds_played', 'failed_levels',
                          'comebacks', 'days_played, last_day', 'run_streak', 'best_run_streak'], '1'),
        (662, 'Level Best', ['level key (e1_easy_l3)', 'stars', 'score', 'time'], '0..60'),
        (850, 'Words Best', ['difficulty key (easy)', 'most right (0 to 5)'], '0..3')]
bus = sb + 35
er.line([(475, sb), (475, bus)], width=0.7)
er.line([(100, bus), (850, bus)], width=0.7)
er.label('1', 485, sb + 12, size=10, anchor='lm')
row = 245
for x, name, attrs, many in kids:
    top, bottom = er.entity(x, row, 172, name, attrs)
    if x != 475:
        er.line([(x, bus), (x, top)], width=0.7)
    er.label(many, x + 8, top - 10, size=10, anchor='lm')
    if name == 'Records':
        rb = bottom
er.line([(475, bus), (475, row - 80)], width=0.7)
tt, _ = er.entity(475, 425, 210, 'Trophy Earned', ['trophy id (first_star)', 'date earned'])
er.line([(475, rb), (475, tt)], width=0.7)
er.label('1', 485, rb + 12, size=10, anchor='lm')
er.label('0..29', 485, tt - 10, size=10, anchor='lm')
er.save()


# Figure 41: where the parts of DiviRush are built and where they run (Development, Deployment Diagram).
def node3d(f, x, y, w, h, title, d=12):
    """A UML node: a box with a top and a side drawn as if seen in 3D, and its name at the top left."""
    f.box('', x, y, w, h)
    l, t, r, b = x - w / 2, y - h / 2, x + w / 2, y + h / 2
    f.line([(l, t), (l + d, t - d), (r + d, t - d), (r, t)], width=1.0)
    f.line([(r + d, t - d), (r + d, b - d), (r, b)], width=1.0)
    f.text(title, l + 10, t + 16, size=12, bold=True)


dep = Uml('chapter-iv-img13-deployment', 950, 470)
node3d(dep, 215, 250, 380, 390, '«device» Development Computer (Windows 11)')
dep.box('Godot Engine 4.7.2', 215, 115, 320, 42)
dep.box('DiviRush project: scenes, GDScript\nfiles, item bank, art, sound', 215, 185, 320, 56)
dep.box('GUT 9.7.1 unit tests', 215, 255, 320, 42)
dep.box('OpenJDK 17 and Android SDK\n(Build-Tools 36)', 215, 325, 320, 50)
dep.box('«artifact» DiviRush.apk\n(about 65 MB, signed)', 215, 405, 320, 50, bold=True)
node3d(dep, 725, 250, 400, 390, '«device» Android Phone or Tablet (Android 7.0 or later)')
dep.box('«app» DiviRush\n(com.divirush.game, version 0.1.0)', 725, 115, 340, 50, bold=True)
dep.box('Godot runtime with the Compatibility\nrenderer (OpenGL ES 3.0)', 725, 190, 340, 50)
dep.box('Game scenes, GDScript files,\nitem bank, art and sound', 725, 260, 340, 50)
dep.box('Touchscreen, speaker and vibration', 725, 325, 340, 42)
dep.box('«file» user://save.cfg\n(the app\'s private folder)', 725, 400, 340, 50)
dep.dash([(375, 405), (523, 405)], arrow=True)  # the APK is installed on the phone or tablet
dep.label('installs on', 449, 393, size=10.5)
dep.save()
