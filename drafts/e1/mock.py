"""Create the illustrative data for the E1 layout. No experiment files are read."""
import csv
import random
from pathlib import Path
from subprocess import check_output
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm

OUT = Path(__file__).resolve().parent / 'build'
OUT.mkdir(exist_ok=True)
NAMES = ['No Skill', 'Initial Skill Bank', 'Checkpoint 1', 'Checkpoint 2', 'Best Skill Bank']
SEED = 6136
LEVELS = ['L1', 'L2', 'L3']
SIZES = [45, 30, 45]  # Layout examples only. Actual counts follow the retest manifest.


def simulated():
    """Create five aligned sets of artificial judgments from a fixed random stream."""
    rng = random.Random(SEED)
    # Item probabilities here are arbitrary drawing inputs, not estimates or a model.
    rows = [[] for _ in NAMES]
    for level, n in enumerate(SIZES):
        for index in range(n):
            difficulty = rng.uniform(.65, 1.35)
            u = [rng.random() for _ in range(29)]
            for k, row in enumerate(rows):
                p = [.16, .24, .305][level] * difficulty * [
                    [1, 1, 1], [.91, .89, .88], [.78, .82, .74],
                    [.71, .80, .64], [.68, .69, .76]][k][level]
                severity = [0, 0, 0]
                for base in u:
                    if (base if rng.random() < .66 else rng.random()) < p:
                        s = rng.random()
                        severity[int(s > [.37, .40, .43, .45, .49][k]) +
                                 int(s > [.68, .70, .74, .76, .81][k])] += 1
                a, b, c = severity
                row.append((level, index, a, b, c, a+b+c, a+3*b+8*c))
    return rows


DATA = simulated()
N = sum(SIZES)
assert all(len(s) == N and [x[:2] for x in s] == [x[:2] for x in DATA[0]] for s in DATA)
TOTALS = [tuple(sum(x[j] for x in row) for j in range(2, 7)) for row in DATA]
MEANS = [[sum(x[j] for x in row if level == len(LEVELS) or x[0] == level) / n
          for level, n in enumerate(SIZES + [N]) for j in (6, 5)] for row in DATA]
DIFF = sorted(b[6] - a[6] for a, b in zip(DATA[1], DATA[-1]))
assert sum(DIFF) == TOTALS[-1][-1]-TOTALS[1][-1]
for a, b, c, h, r in TOTALS:
    assert a+b+c == h and a+3*b+8*c == r


def pct(a, b):
    return f'{100*(a-b)/a:.1f}' if a else 'n/a'


def tables():
    """Make level means and totals from the same synthetic variants as the figure."""
    means, totals, tex = [], [], []
    tex += [rf'\newcommand{{\{key}}}{{{n}}}' for key, n in zip(
        ['NoneLevel', 'NtwoLevel', 'NthreeLevel', 'Nall'], SIZES+[N])]
    for i, name in enumerate(NAMES):
        means.append([name] + [f'{x:.2f}' for x in MEANS[i]])
        drops = ['--', '--'] if i == 0 else (['Ref.', 'Ref.'] if i == 1 else
                [pct(a,b) for a,b in zip(TOTALS[1][-2:],TOTALS[i][-2:])])
        totals.append([name, N, *TOTALS[i], *drops])
    for key, rows, header in [
        ('Means', means, [f'{lv} {m}' for lv in LEVELS+['All'] for m in ['Risk', 'Hits']]),
        ('Totals', totals, ['N', 'S1 hits', 'S2 hits', 'S3 hits', 'Total hits', 'Total risk',
                            'Hit red. (%)', 'Risk red. (%)'])]:
        with (OUT / f'synthetic-{key.lower()}.csv').open('w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['Skill bank (synthetic only)', *header])
            w.writerows(rows)
        tex.append(r'\newcommand{\E'+key+r'}{%')
        for i, row in enumerate(rows):
            parts = [f'{x:,}' if isinstance(x, int) else x for x in row]
            if i == 4:
                parts[0] = r'\textbf{'+parts[0]+'}'
            tex.append(' & '.join(parts) + r' \\')
            if not i:
                tex.append(r'\midrule[.25pt]')
        tex.append('}')
    for key, base in [('Evolution', 1), ('Deployment', 0)]:
        for metric, j in [('Hits', 3), ('Risk', 4)]:
            a, b = TOTALS[base][j], TOTALS[-1][j]
            tex.append(rf'\newcommand{{\{key}{metric}}}{{{a-b:,} ({pct(a,b)}\%)}}')
    (OUT / 'values.tex').write_text('\n'.join(tex)+'\n', encoding='ascii')


def figure():
    # Embed the open TeX Gyre Termes family to match the manuscript.
    def texfile(filename):
        return check_output(['kpsewhich',filename], text=True).strip()

    for alias, basename in [('Roman','qtmr'), ('Bold','qtmb')]:
        face = pdfmetrics.EmbeddedType1Face(texfile(basename+'.afm'), texfile(basename+'.pfb'))
        pdfmetrics.registerTypeFace(face)
        pdfmetrics.registerFont(pdfmetrics.Font(alias,face.name,'WinAnsiEncoding'))

    w, h = 164*mm, 159
    c = canvas.Canvas(str(OUT / 'figure-3.3-synthetic.pdf'), pagesize=(w,h), invariant=1)
    c.setTitle('Figure 3.3. Skill bank comparison (synthetic data only)')
    c.setAuthor('AI Scientist | E1 layout study')
    ink, soft, blue, faint, line = map(HexColor,
        ('#202328','#595D64','#315D85','#D9E1E7','#CFD3D7'))
    white = HexColor('#FFFFFF')

    def label(x,y,s,size=8.3,colour=ink,font='Roman',align='middle'):
        c.setFillColor(colour)
        c.setFont(font,size)
        method = {'left':c.drawString,'middle':c.drawCentredString,'right':c.drawRightString}
        method[align](x,y,str(s))

    def rule(x,y,u,v,colour=line,width=.4,dashes=()):
        c.setLineWidth(width)
        c.setStrokeColor(colour)
        c.setDash(dashes)
        c.line(x,y,u,v)
        c.setDash()

    def box(x,y,width,height,colour):
        c.setFillColor(colour)
        c.rect(x,y,width,height,fill=1,stroke=0)

    def mark(x,y,i,colour):
        c.setStrokeColor(colour)
        c.setFillColor(white if i<2 else colour)
        c.setLineWidth(1)
        if i == 0:
            c.circle(x,y,1.94,fill=1,stroke=1)
        elif i == 1:
            c.rect(x-1.85,y-1.85,3.7,3.7,fill=1,stroke=1)
        else:
            p=c.beginPath()
            p.moveTo(x,y+2.56)
            p.lineTo(x+2.55,y-1.9)
            p.lineTo(x-2.55,y-1.9)
            p.close()
            c.drawPath(p,fill=1,stroke=0)

    label(0,149,'Figure 3.3.  Skill evolution on the original L1–L3 tasks',10.5,font='Bold',align='left')
    label(w,149,'SIMULATED DATA ONLY',8.5,blue,'Bold','right')
    rule(0,143,w,143,ink,.6)
    starts = [15.0,177.5,338.0]
    widths = [130.0,125.0,125.0]
    bot, top = 22, 101
    for j, title in enumerate(['(a) Mean risk per variant','(b) Total hits by severity',
                               '(c) Paired change in risk']):
        label(starts[j]+widths[j]/2,129,title,9.4,font='Bold')
    palette = [HexColor('#777C81'), ink, blue]
    fill = [faint, HexColor('#899AAA'), blue]
    for lv in range(3):
        x = starts[0]+19+37*lv
        mark(x,116,lv,palette[lv])
        label(x+6.5,113.2,LEVELS[lv],8.5,align='left')
        x = starts[1]+15+37*lv
        box(x-2,112.4,7,7,fill[lv])
        label(x+9,113.2,f'S{lv+1}',8.5,align='left')
    lo, eq, hi = sum(d<0 for d in DIFF), DIFF.count(0), sum(d>0 for d in DIFF)
    label(starts[2]+widths[2]/2,113.2,f'{lo} lower  ·  {eq} tied  ·  {hi} higher',8.6,soft)

    def scale(j, frm, to, step):
        x = starts[j]
        def place(v):
            return bot+(top-bot)*(v-frm)/(to-frm)
        for v in range(frm,to+1,step):
            y=place(v)
            rule(x,y,x+widths[j],y,soft if not v else line,.57 if not v else .37)
            label(x-4,y-2.65,('–'+str(-v) if v<0 else str(v)),8.0,soft,align='right')
        return place

    assert max(max(v[::2]) for v in MEANS)<40 and max(row[3] for row in TOTALS)<840
    assert min(DIFF)>=-40 and max(DIFF)<=20
    ya, yb, yc = scale(0,0,40,10), scale(1,0,920,200), scale(2,-40,20,10)
    def categories(j):
        xs = [starts[j]+widths[j]*r for r in (.078,.319,.521,.725,.923)]
        for x,s in zip(xs,['None','Init.','C1','C2','Best']):
            label(x,9,s,8.25,ink,'Bold' if s=='Best' else 'Roman')
        sep=(xs[0]+xs[1])/2
        rule(sep,bot,sep,top,HexColor('#A6ABB1'),.52,(2,2))
        return xs
    xa, xb = categories(0),categories(1)
    for lv in range(3):
        ys = [ya(v[2*lv]) for v in MEANS]
        for k in range(1,4):
            rule(xa[k],ys[k],xa[k+1],ys[k+1],palette[lv],1.05,
                 [(3,1.8),(1.3,1.1),()][lv])
        for x,y in zip(xa,ys):
            mark(x,y,lv,palette[lv])
    for x,values in zip(xb,TOTALS):
        acc=0
        for count, colour in zip(values[:3],fill):
            box(x-7.6,yb(acc),15.2,yb(acc+count)-yb(acc),colour)
            acc+=count
        box(x-7.6,yb(acc)+1.7,15.2,8,white)
        label(x,yb(acc)+3.7,values[3],8.25)
    dx=widths[2]/N
    for idx,delta in enumerate(DIFF):
        if delta:
            box(starts[2]+idx*dx,yc(min(delta,0)),dx,abs(yc(delta)-yc(0)),
                blue if delta<0 else soft)
    rule(starts[2],yc(0),starts[2]+widths[2],yc(0),ink,.57)
    label(starts[2]+widths[2]/2,9,'Best minus Initial, ranked',8.25)
    c.showPage()
    c.save()


if __name__ == '__main__':
    tables()
    figure()
