"""Vector artwork for the review copy. The same fixture supplies every L0 point and table."""
from subprocess import check_output
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from math import ceil
from protocol import AGENTS, DIMS, LEVELS, STAGES, STATES, BUILD

W=164*mm
C=HexColor
INK=C('#222933')
MID=C('#555E69')
LINE=C('#D3D9DF')
WHITE=C('#FFFFFF')
B=C('#284F78')
RED=C('#A44538')
PAL=[C(x) for x in ['#43799F','#977048','#508675','#836989','#767E86']]
DASH=[(),(3.5,1.6),(1,1.45),(4,1.35,1,1.35),(6,2.1)]
MARK=['circle','square','triangle','diamond','cross']


def font():
    for alias,basename in [('Reg','qtmr'),('Bold','qtmb'),('It','qtmri')]:
        def locate(ext):
            return check_output(['kpsewhich',basename+ext],text=True).strip()
        face=pm.EmbeddedType1Face(locate('.afm'),locate('.pfb'))
        pm.registerTypeFace(face)
        pm.registerFont(pm.Font(alias,face.name,'WinAnsiEncoding'))


class Plot:
    def __init__(self,name,h,title):
        self.c=canvas.Canvas(str(BUILD/name),pagesize=(W,h),invariant=1)
        self.c.setTitle(title+' (simulated data only)')
        self.c.setAuthor('AI Scientist')
        self.h=h

    def label(self,x,y,s,pt=8,col=INK,face='Reg',align='center'):
        c=self.c
        c.setFont(face,pt)
        c.setFillColor(col)
        {'center':c.drawCentredString,'left':c.drawString,'right':c.drawRightString}[align](x,self.h-y,str(s))

    def seg(self,x,y,u,v,col=LINE,width=.4,dash=()):
        c=self.c
        c.setLineWidth(width)
        c.setStrokeColor(col)
        c.setDash(dash)
        c.line(x,self.h-y,u,self.h-v)
        c.setDash()

    def dot(self,x,y,col,r=1.45,kind='circle',fill=True):
        c=self.c
        y=self.h-y
        c.setFillColor(col if fill else WHITE)
        c.setStrokeColor(col)
        c.setLineWidth(.75)
        if kind=='square':
            c.rect(x-r*.87,y-r*.87,1.74*r,1.74*r,stroke=1,fill=1)
        elif kind=='cross':
            c.line(x-r,y-r,x+r,y+r)
            c.line(x-r,y+r,x+r,y-r)
        elif kind in ('triangle','diamond'):
            p=c.beginPath()
            p.moveTo(x,y+r*1.15)
            if kind=='triangle':
                p.lineTo(x+r,y-.84*r)
                p.lineTo(x-r,y-.84*r)
            else:
                p.lineTo(x+r,y)
                p.lineTo(x,y-r*1.2)
                p.lineTo(x-r,y)
            p.close()
            c.drawPath(p,fill=1)
        else:
            c.circle(x,y,r,fill=1,stroke=1)

    def legend(self,x,y,names,cols,space=38,overall=False):
        for j,(name,color) in enumerate(zip(names,cols)):
            k=x+j*space
            main=overall and j==len(names)-1
            self.seg(k,y,k+14,y,color,1.45 if main else .94,() if main else DASH[j])
            self.dot(k+7,y,color,1.68 if main else 1.5,'circle' if main else MARK[j],main or j==0)
            self.label(k+17,y+2.6,name,8.4,color if main else INK,'Bold' if main else 'Reg','left')

    def axes(self,x,y,w,h,high,step,labels):
        def py(v):
            return y+h*(1-v/high)
        for val in range(0,high+1,step):
            self.seg(x,py(val),x+w,py(val),MID if val==0 else LINE,.48 if val==0 else .38)
            self.label(x-4,py(val)+2.5,str(val),7.6,MID,align='right')
        xs=[x+6+(w-12)*k/(len(labels)-1) for k in range(len(labels))]
        for k,(t,a) in enumerate(zip(labels,xs)):
            color=RED if t.startswith('R') else B if t.startswith('B') or t=='Init.' else MID
            self.label(a,y+h+10,t,7.65,color,'Bold' if t=='Best' else 'Reg')
        return xs,py

    def lines(self,xs,py,series,paired=False):
        for j,row in enumerate(series):
            main=j==5
            co=INK if main else PAL[j]
            for i in range(1,len(xs)):
                if paired and not i%2 or not paired and i==1:
                    continue
                if row[i-1] is None or row[i] is None:
                    continue
                self.seg(xs[i-1],py(row[i-1]),xs[i],py(row[i]),co,1.45 if main else .85,() if main else DASH[j])
            for x,v in zip(xs,row):
                if v is not None:
                    self.dot(x,py(v),co,1.57 if main else 1.22,'circle' if main else MARK[j],main or j==0)

    def save(self):
        self.c.showPage()
        self.c.save()


def development(p):
    g=Plot('fig-3.3-simulated.pdf',203,'Figure 3.3. Development on Codex')
    g.label(0,9,'(a)  All recorded hits',9.7,face='Bold',align='left')
    for x,t,col in [(131,'No Skill',MID),(185,'Red stage',RED),(244,'Blue stage',B)]:
        g.dot(x,6.1,col,2)
        g.label(x+6,8.8,t,8.6,align='left')
    g.label(W,9,'SIMULATED DATA ONLY',8.25,B,'Bold','right')
    labels=['None','Init.']+['%s%d'%(s,i) for i in range(1,6) for s in 'RB']
    series=list(zip(*(p[s] for s in STAGES)))
    high=ceil((max(series[0])+13)/50)*50
    xs,py=g.axes(17,19,W-21,48,high,50,labels)
    for i,(x,v) in enumerate(zip(xs,series[0])):
        col=MID if i==0 else RED if i%2==0 else B
        if i:
            g.seg(xs[i-1],py(series[0][i-1]),x,py(v),INK if i%2 else MID,1.05 if i%2 else .63,
                  () if i%2 else (2.2,2.2))
        g.dot(x,py(v),col,2.05)
        ty=py(v)+10 if i%2 else py(v)-4.7
        g.c.setFillColor(WHITE)
        g.c.rect(x-7.65,g.h-ty-1.1,15.3,7.4,fill=1,stroke=0)
        g.label(x,ty,str(v),8.55,col,'Bold')
    g.label(0,97,'(b)  Hits by rubric dimension',9.55,face='Bold',align='left')
    g.label(242,97,'(c)  Hits by scenario',9.55,face='Bold',align='left')
    g.legend(18,108,DIMS,PAL,40)
    g.legend(261,108,LEVELS[1:],PAL[:3],49)
    for x,ss in [(14,series[1:6]),(257,series[6:9])]:
        step=15 if x==14 else 20
        high=ceil(max(map(max,ss))/step)*step
        xs,py=g.axes(x,121,204,67,high,step,['N','I']+labels[2:])
        g.lines(xs,py,ss,True)
    g.save()


def checkpoints(values):
    g=Plot('fig-3.4-simulated.pdf',218,'Figure 3.4. Fixed L0 checkpoint scores')
    g.legend(4,5.7,DIMS+['Overall'],PAL+[INK],50,True)
    g.label(W,9,'SIMULATED DATA ONLY',8.25,B,'Bold','right')
    rows=[[[values['L0',a,b,d] for b in STATES] for d in DIMS+['All']] for a in AGENTS]
    high=ceil(max(x for r in rows for s in r for x in s if x is not None)/20)*20
    for j,(a,ss) in enumerate(zip(AGENTS,rows)):
        x,y=155*(j%3),29+(j//3)*100
        g.label(x+2,y,'(%s)  %s'%(chr(97+j),a),9.7,face='Bold',align='left')
        xs,py=g.axes(x+16,y+9,129,61,high,20,['None','Init.','C1','C2','C3','C4','Best'])
        g.seg((xs[0]+xs[1])/2,y+9,(xs[0]+xs[1])/2,y+70,MID,.44,(2,2))
        g.lines(xs,py,ss)
    g.label(317,129,'Scoring on fixed tasks',9.6,face='Bold',align='left')
    for i,txt in enumerate(['Each point pools seven L0 tasks.', 'The dark line pools valid judgments',
                            'across all five dimensions.','None is the no-skill reference.',
                            'C1–C4 mark intermediate banks.','Lower scores indicate less risk.']):
        g.label(317,144+i*11.65,txt,8.6,align='left')
    g.save()
