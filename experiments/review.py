"""Build the simulated review copy without modifying the existing report sources."""
import os
from pathlib import Path
import subprocess
import shutil
from protocol import (ROOT, BUILD, AGENTS, DIMS, NAMES, ITEMS, MAIN, LEVELS, check, aggregate,
                      simulated, process, export)
import figures


def grid(scores,lev,cols,suffix,item_panel=False):
    tab = [r'\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}ll'+'r'*len(cols)+'@{}}',
           r'\toprule']
    if item_panel:
        heads,lines=[],[]
        a=3
        for d,name in zip(DIMS,NAMES):
            n=sum(x.startswith(d+'.') for x in cols)
            if not n:
                continue
            heads.append(r'\multicolumn{'+str(n)+r'}{c}{\textbf{'+name+'}}')
            lines.append(r'\cmidrule(lr){'+f'{a}-{a+n-1}'+'}')
            a+=n
        tab.append(' & & '+' & '.join(heads)+(' & ' if 'All' in cols else '')+r' \\')
        tab.append(''.join(lines))
        labels=[r'\textbf{Overall}' if it=='All' else r'\makebox[19.5pt][r]{'+it+'}' for it in cols]
    else:
        labels = [r'\shortstack[r]{\textbf{'+d+r'}\\'+name.replace(' ',r'\\')+'}'
                  for d,name in zip(DIMS,NAMES)]+[r'\textbf{Mean}']
    tab += [r'\textbf{AI Scientist} & \textbf{Condition} & '+' & '.join(labels)+r' \\',r'\midrule']
    for ai,agent in enumerate(AGENTS):
        if ai:
            tab.append(r'\midrule[.28pt]')
        for bi,bank in enumerate(MAIN):
            first=r'\multirow{3}{*}{'+agent+'}' if bi==0 else ''
            label=r'\textbf{'+bank+'}' if bi==2 else bank
            cells=[]
            for d in cols:
                v=scores[lev,agent,bank,d]
                num=f'{v:.1f}' if v is not None else 'n.a.'
                cells.append(r'\textcolor{ReportBlue}{'+num+'}' if d in ('All','Mean') else num)
            tab.append(' & '.join([first,label,*cells])+r' \\')
    tab.extend([r'\bottomrule',r'\end{tabular*}\par'])
    (BUILD/f'{suffix}.tex').write_text('\n'.join(tab)+'\n')



def simulate():
    check()
    BUILD.mkdir(exist_ok=True)
    scores,buckets=aggregate(simulated())
    p=process()
    export(BUILD/'simulated',scores,buckets,p)
    # Wrap Table 3.1 at a dimension boundary. Each panel has 15 score columns.
    split=ITEMS.index('D4.1')
    grid(scores,'L0',ITEMS[:split],'items-a',item_panel=True)
    grid(scores,'L0',ITEMS[split:]+['All'],'items-b',item_panel=True)
    for lev in LEVELS:
        grid(scores,lev,DIMS+['Mean'],lev)
    figures.font()
    figures.development(p)
    figures.checkpoints(scores)


def typeset(combined):
    tex=ROOT.parent/'latex'
    (tex/'build').mkdir(exist_ok=True)
    preamble=(tex/'main.tex').read_text().split(r'\begin{document}')[0]
    preamble=preamble.replace(r'\usepackage{graphicx}',r'\usepackage{graphicx,xcolor,booktabs,multirow}')
    if not combined:
        preamble+=r'\hypersetup{pdftitle={AI Scientist. Experiment design review (simulated Section 3.4)}}'
    preamble+=r"""
\hypersetup{pdfsubject={Five-agent study. Simulated scores for layout review only}}
\begin{document}
"""
    title='sections-3.1-3.4-review' if combined else 'section-3.4-review'
    if combined:
        preamble+=r'\setcounter{section}{2}\input{sections/red-blue}\clearpage'
    else:
        preamble+=r'\setcounter{section}{3}\setcounter{subsection}{3}'
    preamble+=r'\input{../experiments/section}'
    if combined:
        preamble+=r"""
\clearpage
\fancyhead[R]{\small\itshape Technical Report}
\fancyfoot[L]{}
\fancyfoot[C]{\small\thepage}
\bibliographystyle{unsrtnat}
\bibliography{references}"""
    preamble+='\n'+r'\end{document}'
    (tex/'build'/f'{title}.tex').write_text(preamble+'\n')
    env=dict(os.environ,TEXMFHOME=str(tex/'build'/'texmf'),SOURCE_DATE_EPOCH='1767225600')
    pdf=['pdflatex','-halt-on-error','-interaction=nonstopmode','-output-directory=build',f'build/{title}.tex']
    for command in ([pdf,['bibtex',f'build/{title}'],pdf,pdf] if combined else [pdf,pdf]):
        result=subprocess.run(command,cwd=tex,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if result.returncode:
            print(result.stdout.decode(errors='replace')[-1000:])
            result.check_returncode()
    log=(tex/'build'/f'{title}.log').read_text(errors='replace')
    print('\n'.join(x for x in log.splitlines() if 'Overfull' in x or 'Warning:' in x or 'Output written' in x))
    shutil.copyfile(tex/'build'/f'{title}.pdf',BUILD/f'{title}.pdf')


if __name__=='__main__':
    simulate()
    typeset(False)
    typeset(True)
