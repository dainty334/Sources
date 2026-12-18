# Draws the Chapter III flowcharts. Each part is described once below and saved twice in attachments/:
# a .png for the Word file and an editable .drawio file, so the two always match.
#
# Usage (from the vault root): python tools/build-flowcharts.py
import os
from xml.sax.saxutils import quoteattr
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'attachments')
S = 4  # pixels per drawing unit
SIZE = {'start': (96, 34), 'proc': (146, 44), 'group': (146, 44), 'dec': (156, 76), 'circ': (28, 28), 'pent': (42, 44)}
STYLE = {
    'start': 'rounded=1;arcSize=50;', 'proc': 'rounded=0;', 'group': 'shape=process;size=0.06;', 'dec': 'rhombus;',
    'circ': 'ellipse;', 'pent': 'shape=offPageConnector;size=0.4;',
}


def font(units, bold=False):
    return ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf', int(units * S))


class Chart:
    def __init__(self, name, title, width, height):
        self.name, self.title, self.w, self.h = name, title, width, height
        self.nodes, self.edges, self.notes = {}, [], []

    # One symbol: kind, centre and text. `note` is small text beside a connector: (text, dx, dy).
    def n(self, key, kind, x, y, text, note=None):
        self.nodes[key] = (kind, x, y, text)
        if note:
            self.notes.append((note[0], x + note[1], y + note[2]))

    def point(self, key, side):
        kind, x, y, _ = self.nodes[key]
        w, h = SIZE[kind]
        off = 0
        if isinstance(side, tuple):
            side, off = side
        return {'L': (x - w / 2, y + off), 'R': (x + w / 2, y + off), 'T': (x + off, y - h / 2), 'B': (x + off, y + h / 2)}[side]

    # One arrow. `dst` is a symbol, or an (x, y) point on another line.
    def e(self, src, a, dst, b=None, via=(), label=None, at=None):
        end = dst if isinstance(dst, tuple) else self.point(dst, b)
        self.edges.append((src, dst, [self.point(src, a), *via, end], label, at))

    def png(self):
        im = Image.new('RGB', (self.w * S, self.h * S), 'white')
        d = ImageDraw.Draw(im)
        lw = int(1.3 * S)

        def write(x, y, text, f, bg=None):
            box = d.multiline_textbbox((x * S, y * S), text, font=f, anchor='mm', align='center', spacing=2 * S)
            if bg:
                d.rectangle([box[0] - 4, box[1] - 4, box[2] + 4, box[3] + 4], fill=bg)
            d.multiline_text((x * S, y * S), text, font=f, fill='black', anchor='mm', align='center', spacing=2 * S)
            return box

        for src, dst, pts, label, at in self.edges:
            p = [(x * S, y * S) for x, y in pts]
            d.line(p, fill='black', width=lw)
            (x0, y0), (x1, y1) = p[-2], p[-1]
            a, r = 8 * S, 3.6 * S
            if abs(x1 - x0) > abs(y1 - y0):
                k = 1 if x1 > x0 else -1
                d.polygon([(x1, y1), (x1 - k * a, y1 - r), (x1 - k * a, y1 + r)], fill='black')
            else:
                k = 1 if y1 > y0 else -1
                d.polygon([(x1, y1), (x1 - r, y1 - k * a), (x1 + r, y1 - k * a)], fill='black')
        for key, (kind, x, y, text) in self.nodes.items():
            self.shape(d, kind, x, y, lw)
            size = {'circ': 14, 'pent': 15}.get(kind, 14)
            f = font(size, kind in ('circ', 'pent'))
            box = write(x, y - (4 if kind == 'pent' else 0), text, f)
            w, h = SIZE[kind]
            tw, th = (box[2] - box[0]) / S, (box[3] - box[1]) / S
            if kind == 'dec':  # a diamond narrows, so its text needs spare room
                assert tw / w + th / h <= 1.02, f'{self.name}: "{text}" overflows its diamond {tw:.0f}x{th:.0f}'
            else:
                assert tw <= w - 4 and th <= h - 2, f'{self.name}: "{text}" overflows {tw:.0f}x{th:.0f}'
        for src, dst, pts, label, at in self.edges:
            if label:
                write(*at, label, font(13), 'white')
        for text, x, y in self.notes:
            write(x, y, text, font(12.5))
        self.legend(d, write, lw)
        im.save(os.path.join(OUT, self.name + '.png'), dpi=(400, 400))

    def shape(self, d, kind, x, y, lw, scale=1.0):
        w, h = (v * scale for v in SIZE[kind])
        l, t, r, b = ((x - w / 2) * S, (y - h / 2) * S, (x + w / 2) * S, (y + h / 2) * S)
        if kind == 'start':
            d.rounded_rectangle([l, t, r, b], radius=h / 2 * S, fill='white', outline='black', width=lw)
        elif kind in ('proc', 'group'):
            d.rectangle([l, t, r, b], fill='white', outline='black', width=lw)
            if kind == 'group':
                for q in (l + 8 * S * scale, r - 8 * S * scale):
                    d.line([(q, t), (q, b)], fill='black', width=lw)
        elif kind == 'circ':
            d.ellipse([l, t, r, b], fill='white', outline='black', width=lw)
        else:
            if kind == 'dec':
                pts = [(x * S, t), (r, y * S), (x * S, b), (l, y * S)]
            else:
                m = t + (b - t) * 0.6
                pts = [(l, t), (r, t), (r, m), (x * S, b), (l, m)]
            d.polygon(pts, fill='white')
            d.line(pts + [pts[0], pts[1]], fill='black', width=lw, joint='curve')

    LEGEND = [('start', 'Start or end', .42), ('proc', 'Process', .3), ('dec', 'Decision', .3),
              ('group', 'Group of steps', .3), ('circ', 'Connector in this part', .75), ('pent', 'Connector to another part', .5)]

    def legend(self, d, write, lw):
        top = self.h - 58
        d.rectangle([4 * S, top * S, (self.w - 4) * S, (self.h - 3) * S], outline='gray', width=S // 2 + 1)
        col = (self.w - 8) / 3
        for i, (kind, text, scale) in enumerate(self.LEGEND):
            x, y = 4 + col * (i % 3) + 32, top + 15 + 26 * (i // 3)
            self.shape(d, kind, x, y, int(S), scale)
            d.text(((x + 29) * S, y * S), text, font=font(12.5), fill='black', anchor='lm')

    def drawio(self):
        out, ids = [], {k: f'n{i}' for i, k in enumerate(self.nodes)}

        def vertex(id_, text, style, x, y, w, h):
            v = quoteattr(text)
            out.append(f'<mxCell id="{id_}" value={v} style="{style}html=0;whiteSpace=wrap;fontFamily=Arial;fontColor=#000000;" vertex="1" parent="1">'
                       f'<mxGeometry x="{x - w / 2:g}" y="{y - h / 2:g}" width="{w:g}" height="{h:g}" as="geometry"/></mxCell>')

        for k, (kind, x, y, text) in self.nodes.items():
            vertex(ids[k], text, STYLE[kind] + 'fillColor=#FFFFFF;strokeColor=#000000;fontSize=13;', x, y, *SIZE[kind])
        for i, (src, dst, pts, label, at) in enumerate(self.edges):
            def rel(key, p):
                kind, x, y, _ = self.nodes[key]
                w, h = SIZE[kind]
                return (p[0] - x) / w + .5, (p[1] - y) / h + .5
            ex, ey = rel(src, pts[0])
            style = f'edgeStyle=none;rounded=0;endArrow=block;endFill=1;strokeColor=#000000;exitX={ex:g};exitY={ey:g};exitPerimeter=0;'
            attr, extra = '', ''
            if isinstance(dst, tuple):
                extra = f'<mxPoint x="{dst[0]:g}" y="{dst[1]:g}" as="targetPoint"/>'
            else:
                nx, ny = rel(dst, pts[-1])
                style += f'entryX={nx:g};entryY={ny:g};entryPerimeter=0;'
                attr = f' target="{ids[dst]}"'
            way = ''.join(f'<mxPoint x="{x:g}" y="{y:g}"/>' for x, y in pts[1:-1])
            out.append(f'<mxCell id="e{i}" style="{style}" edge="1" parent="1" source="{ids[src]}"{attr}><mxGeometry relative="1" as="geometry">'
                       f'{extra}<Array as="points">{way}</Array></mxGeometry></mxCell>')
            if label:
                vertex(f'l{i}', label, 'text;align=center;verticalAlign=middle;fillColor=#FFFFFF;strokeColor=none;fontSize=12;', *at, max(map(len, label.split('\n'))) * 6.6 + 4, 16 * (label.count('\n') + 1))
        for i, (text, x, y) in enumerate(self.notes):
            vertex(f't{i}', text, 'text;align=center;verticalAlign=middle;strokeColor=none;fillColor=none;fontSize=12;', x, y, max(map(len, text.split('\n'))) * 6.8 + 6, 16 * (text.count('\n') + 1))
        col = (self.w - 8) / 3
        for i, (kind, text, scale) in enumerate(self.LEGEND):
            x, y = 36 + col * (i % 3), self.h - 43 + 26 * (i // 3)
            w, h = SIZE[kind]
            vertex(f'g{i}', '', STYLE[kind] + 'fillColor=#FFFFFF;strokeColor=#000000;', x, y, w * scale, h * scale)
            vertex(f'h{i}', text, 'text;align=left;verticalAlign=middle;strokeColor=none;fillColor=none;fontSize=12;', x + 109, y, 160, 18)
        xml = (f'<mxfile host="app.diagrams.net"><diagram name={quoteattr(self.title)}><mxGraphModel grid="1" gridSize="5" page="1" '
               f'pageWidth="{self.w}" pageHeight="{self.h}"><root><mxCell id="0"/><mxCell id="1" parent="0"/>' + ''.join(out)
               + '</root></mxGraphModel></diagram></mxfile>')
        with open(os.path.join(OUT, self.name + '.drawio'), 'w', encoding='utf8', newline='\n') as f:
            f.write(xml)


charts = []


def chart(number, title, w, h):
    c = Chart(f'chapter-iii-flowchart-img{number:02d}', f'Part {number} {title}', w, h)
    charts.append(c)
    return c


# ---- Part 1: Startup -------------------------------------------------------
c = chart(1, 'Startup', 640, 812)
c.n('start', 'start', 320, 22, 'Start')
c.n('read', 'dec', 320, 98, 'Save file\nreadable?')
c.n('new', 'proc', 530, 98, 'Use the starting\nvalues')
c.n('load', 'proc', 320, 178, 'Load saved data')
c.n('menu', 'proc', 320, 246, 'Show the\nStart-up Menu')
c.n('F', 'pent', 80, 236, 'F', ('From Part 2', 0, -32))
c.n('in1', 'circ', 170, 258, '1')
c.n('back', 'dec', 320, 330, 'Back button\npressed?')
c.n('msg', 'proc', 530, 330, 'Show the\nexit message')
c.n('exit', 'dec', 530, 412, 'Exit\nchosen?')
c.n('out1', 'circ', 420, 412, '1')
c.n('save', 'proc', 530, 498, 'Save data')
c.n('end', 'start', 530, 560, 'End')
c.n('nick', 'dec', 320, 430, 'Nickname\nsaved?')
c.n('A1', 'pent', 320, 518, 'A', ('To Part 2', 0, 32))
c.n('wel', 'proc', 112, 430, 'Show the\nWelcome screen')
c.n('wback', 'dec', 112, 512, 'Back button\npressed?')
c.n('out1b', 'circ', 236, 512, '1')
c.n('enter', 'proc', 112, 594, 'Enter nickname and\nchoose buddy')
c.e('start', 'B', 'read', 'T')
c.e('read', 'R', 'new', 'L', label='No', at=(426, 88))
c.e('read', 'B', 'load', 'T', label='Yes', at=(340, 146))
c.e('load', 'B', 'menu', 'T')
c.e('new', 'B', 'menu', 'R', via=[(530, 246)])
c.e('F', ('R', 0), 'menu', ('L', -10))
c.e('in1', 'R', 'menu', ('L', 12))
c.e('menu', 'B', 'back', 'T')
c.e('back', 'R', 'msg', 'L', label='Yes', at=(426, 320))
c.e('msg', 'B', 'exit', 'T')
c.e('exit', 'L', 'out1', 'R', label='No', at=(443, 396))
c.e('exit', 'B', 'save', 'T', label='Yes', at=(550, 462))
c.e('save', 'B', 'end', 'T')
c.e('back', 'B', 'nick', 'T', label='No', at=(338, 380))
c.e('nick', 'B', 'A1', 'T', label='Yes', at=(340, 480))
c.e('nick', 'L', 'wel', 'R', label='No', at=(214, 420))
c.e('wel', 'B', 'wback', 'T')
c.e('wback', 'R', 'out1b', 'L', label='Yes', at=(206, 500))
c.e('wback', 'B', 'enter', 'T', label='No', at=(130, 561))
# Part 1, last steps: the valid nickname leads to the lessons and then to the Main Menu.
c.n('valid', 'dec', 320, 650, 'Nickname\nvalid?')
c.n('prof', 'proc', 530, 650, 'Save the profile')
c.n('less', 'group', 530, 718, 'View the picture\nlessons')
c.n('A2', 'pent', 370, 718, 'A', ('To Part 2', -60, 0))
c.e('enter', ('R', 0), 'valid', 'T', via=[(320, 594)])
c.e('valid', 'L', 'enter', 'B', via=[(112, 650)], label='No', at=(200, 640))
c.e('valid', 'R', 'prof', 'L', label='Yes', at=(426, 640))
c.e('prof', 'B', 'less', 'T')
c.e('less', 'L', 'A2', 'R')

# ---- Part 2: Main Menu -----------------------------------------------------
m = chart(2, 'Main Menu', 640, 738)
m.n('A', 'pent', 130, 30, 'A', ('From Parts\n1 and 3', -66, 0))
m.n('menu', 'proc', 320, 30, 'Show the Main Menu')
m.n('pick', 'dec', 320, 118, 'Option\nchosen?')
rows = {'Play': 186, 'How to Play': 248, 'Trophies': 310, 'Profile': 372, 'Settings': 434, 'Back': 496, 'Exit': 570}
m.n('B', 'pent', 264, rows['Play'], 'B', ('To Part 3', 60, 0))
m.n('how', 'group', 264, rows['How to Play'], 'View the picture\nlessons')
m.n('tro', 'proc', 264, rows['Trophies'], 'View trophies\nand records')
m.n('pro', 'proc', 264, rows['Profile'], 'View or change\nthe profile')
m.n('psave', 'proc', 462, rows['Profile'], 'Save any change')
m.n('set', 'proc', 264, rows['Settings'], 'View or change\nthe settings')
m.n('ssave', 'proc', 462, rows['Settings'], 'Save any change')
m.n('F', 'pent', 264, rows['Back'], 'F', ('To Part 1', 60, 0))
m.n('msg', 'proc', 264, rows['Exit'], 'Show the\nexit message')
m.n('exit', 'dec', 462, rows['Exit'], 'Exit\nchosen?')
m.n('save', 'proc', 264, 644, 'Save data')
m.n('end', 'start', 120, 644, 'End')
m.e('A', 'R', 'menu', 'L')
m.e('menu', 'B', 'pick', 'T')
first = {'Play': 'B', 'How to Play': 'how', 'Trophies': 'tro', 'Profile': 'pro', 'Settings': 'set', 'Back': 'F', 'Exit': 'msg'}
for label, y in rows.items():
    m.e('pick', 'L', first[label], 'L', via=[(50, 118), (50, y)], label=label, at=(102, y - 9))
for k, y in (('how', 248), ('tro', 310), ('psave', 372), ('ssave', 434)):
    m.e(k, 'R', 'menu', 'R', via=[(600, y), (600, 30)])
m.e('pro', 'R', 'psave', 'L')
m.e('set', 'R', 'ssave', 'L')
m.e('msg', 'R', 'exit', 'L')
m.e('exit', 'T', 'menu', 'R', via=[(462, 505), (600, 505), (600, 30)], label='No', at=(480, 517))
m.e('exit', 'B', 'save', 'R', via=[(462, 644)], label='Yes', at=(400, 634))
m.e('save', 'L', 'end', 'R')

# ---- Part 3: Selection -----------------------------------------------------
s = chart(3, 'Selection', 640, 850)
names = [('ep', 'Episode', 108), ('di', 'Difficulty', 410), ('le', 'Level', 586)]
s.n('B', 'pent', 320, 30, 'B', ('From Part 2', 66, 0))
for k, name, y in names:
    s.n(k, 'proc', 320, y, f'Show {name} Select')
    s.n(k + 'd', 'dec', 320, y + 88, "Learner's\nchoice?")
    s.n(k + 'h', 'proc', 100, y + 88, 'Show how to\nopen it')
    s.e(k, 'B', k + 'd', 'T')
    s.e(k + 'd', 'L', k + 'h', 'R', label='Locked', at=(208, y + 78))
    s.e(k + 'h', 'T', k, 'L', via=[(100, y)])
s.n('A', 'pent', 540, 196, 'A', ('To Part 2', 0, 33))
s.n('o1', 'circ', 540, 498, '1')
s.n('o2', 'circ', 540, 674, '2')
s.n('i1', 'circ', 540, 108, '1')
s.n('i2', 'circ', 540, 410, '2')
s.n('D', 'pent', 540, 586, 'D', ('From Parts\n4 and 5', 64, -2))
s.n('C', 'pent', 320, 768, 'C', ('To Part 4', 60, 0))
# Episode 1, Division Words (D-038): Words Select and its three Words levels, then back to
# Episode Select. The other four episodes go on to Difficulty Select.
s.n('wq', 'dec', 320, 306, 'Division\nWords?')
s.n('wl', 'group', 525, 306, 'Play the Division\nWords levels')
s.n('o3', 'circ', 525, 370, '3')
s.n('i3', 'circ', 450, 62, '3')
s.e('B', 'B', 'ep', 'T')
s.e('epd', 'R', 'A', 'L', label='Back', at=(455, 186))
s.e('did', 'R', 'o1', 'L', label='Back', at=(455, 488))
s.e('led', 'R', 'o2', 'L', label='Back', at=(455, 664))
s.e('i1', 'L', 'ep', 'R')
s.e('i2', 'L', 'di', 'R')
s.e('D', 'L', 'le', 'R')
s.e('epd', 'B', 'wq', 'T', label='Open', at=(342, 252))
s.e('wq', 'B', 'di', 'T', label='No', at=(338, 366))
s.e('wq', 'R', 'wl', 'L', label='Yes', at=(424, 296))
s.e('wl', 'B', 'o3', 'T')
s.e('i3', 'L', 'ep', ('T', 50), via=[(370, 62)])
s.e('did', 'B', 'le', 'T', label='Open', at=(342, 550))
s.e('led', 'B', 'C', 'T', label='Open', at=(342, 726))

# ---- Part 4: Playing a Level -----------------------------------------------
p = chart(4, 'Playing a Level', 660, 782)
p.n('C', 'pent', 360, 28, 'C', ('From Parts\n3 and 5', 66, 0))
p.n('load', 'proc', 360, 96, 'Load and shuffle\nthe 10 items')
p.n('i2', 'circ', 220, 96, '2')
p.n('show', 'proc', 360, 164, 'Show an item, the\nbubbles, and timer')
p.n('i1', 'circ', 220, 164, '1')
p.n('i3', 'circ', 480, 204, '3')
p.n('act', 'dec', 360, 262, 'What happens\nnext?')
p.n('pause', 'proc', 110, 262, 'Pause and show the\nPaused card')
p.n('sett', 'proc', 110, 180, 'Show the settings\non the card')  # Settings on the Paused card (D-040).
p.n('card', 'dec', 110, 350, "Learner's\nchoice?")
p.n('o2', 'circ', 252, 350, '2')
p.n('resume', 'proc', 124, 440, 'Show the item with\nthe time left')
p.n('o3', 'circ', 124, 500, '3')
p.n('D2', 'pent', 28, 520, 'D', ('To Part 3', 8, 33))
p.n('time', 'dec', 360, 368, 'Tapped\nin time?')
p.n('up', 'proc', 566, 368, 'Show "Time\'s up!" and\nthe correct answer')
p.n('right', 'dec', 360, 466, 'Answer\ncorrect?')
p.n('wrong', 'proc', 566, 466, 'Show red bubble and\nthe correct answer')
p.n('good', 'proc', 360, 552, 'Show green bubble\nand add points')
p.n('how', 'proc', 566, 560, 'Show the worked\nsolution, if on')  # After a miss, until Next is tapped (D-039).
p.n('done', 'dec', 360, 634, 'All 10 items\ndone?')
p.n('o1', 'circ', 230, 634, '1')
p.n('E', 'pent', 490, 690, 'E', ('To Part 5', 60, 0))
p.e('C', 'B', 'load', 'T')
p.e('i2', 'R', 'load', 'L')
p.e('load', 'B', 'show', 'T')
p.e('i1', 'R', 'show', 'L')
p.e('show', 'B', 'act', 'T')
p.e('i3', 'L', (360, 204))
p.e('act', 'L', 'pause', 'R', label='Pause, Back,\nor leaves', at=(234, 243))
p.e('card', 'L', 'sett', 'L', via=[(16, 350), (16, 180)], label='Settings', at=(48, 300))
p.e('sett', 'B', 'pause', 'T', label='Back', at=(132, 221))
p.e('pause', 'B', 'card', 'T')
p.e('card', 'R', 'o2', 'L', label='Restart', at=(213, 339))
p.e('card', 'B', 'resume', ('T', -14), label='Resume', at=(144, 399))
p.e('resume', 'B', 'o3', 'T')
p.e('card', 'L', 'D2', 'T', via=[(28, 350)], label='Levels', at=(30, 400))
p.e('act', 'B', 'time', 'T', label='Taps a bubble\nor time ends', at=(424, 315))
p.e('time', 'R', 'up', 'L', label='No', at=(465, 358))
p.e('time', 'B', 'right', 'T', label='Yes', at=(380, 417))
p.e('right', 'R', 'wrong', 'L', label='No', at=(465, 456))
p.e('right', 'B', 'good', 'T', label='Yes', at=(380, 515))
p.e('good', 'B', 'done', 'T')
p.e('up', 'R', 'how', 'R', via=[(652, 368), (652, 560)])
p.e('wrong', 'B', 'how', 'T')
p.e('how', 'B', 'done', ('R', 0), via=[(566, 634)])
p.e('done', 'L', 'o1', 'R', label='No', at=(263, 624))
p.e('done', 'B', 'E', 'L', via=[(360, 690)], label='Yes', at=(400, 681))

# ---- Part 5: Completion and Saving -----------------------------------------
q = chart(5, 'Completion and Saving', 640, 640)
q.n('E', 'pent', 320, 28, 'E', ('From Part 4', 68, 0))
q.n('calc', 'proc', 320, 98, 'Compute stars, score,\nand time')
q.n('star', 'dec', 320, 182, 'At least\none star?')
q.n('open', 'proc', 110, 240, 'Mark the level as\npassed')
q.n('save', 'proc', 320, 296, 'Save best results,\nrecords, and trophies')
q.n('show', 'proc', 320, 366, 'Show Level End and\nany new trophy')
q.n('pick', 'dec', 320, 450, "Learner's\nchoice?")
q.n('next', 'proc', 110, 450, 'Go to the next level')
q.n('C1', 'pent', 110, 530, 'C', ('To Part 4', 60, 0))
q.n('C2', 'pent', 540, 450, 'C', ('To Part 4', 0, 33))
q.n('D', 'pent', 320, 544, 'D', ('To Part 3', 60, 0))
q.e('E', 'B', 'calc', 'T')
q.e('calc', 'B', 'star', 'T')
q.e('star', 'L', 'open', 'T', via=[(110, 182)], label='Yes', at=(180, 172))
q.e('open', 'B', 'save', 'L', via=[(110, 296)])
q.e('star', 'B', 'save', 'T', label='No', at=(338, 246))
q.e('save', 'B', 'show', 'T')
q.e('show', 'B', 'pick', 'T')
q.e('pick', 'L', 'next', 'R', label='Next\nLevel', at=(213, 431))
q.e('next', 'B', 'C1', 'T')
q.e('pick', 'R', 'C2', 'L', label='Play again', at=(455, 440))
q.e('pick', 'B', 'D', 'T', label='Levels or Back', at=(376, 506))

for each in charts:
    each.png()
    each.drawio()
    print(each.name, each.w, each.h)
