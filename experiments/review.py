"""Build the simulated review copy without modifying the existing report sources."""
import os
from pathlib import Path
import subprocess
import shutil
from protocol import (ROOT, BUILD, AGENTS, DIMS, ITEMS, MAIN, LEVELS, check, aggregate,
                      simulated, process, export)
import figures


def grid(scores,lev,cols,suffix,wide=False):
    tab = [r'\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}ll'+'r'*len(cols)+'@{}}',
           r'\toprule']
    if wide:
        groups=[(d,sum(x.startswith(d+'.') for x in cols)) for d in DIMS]
        heads,lines=[],[]
        a=3
        for d,n in groups:
            if not n:
                continue
            heads.append(r'\multicolumn{'+str(n)+r'}{c}{\textbf{'+d+'}}')
            lines.append(r'\cmidrule(lr){'+f'{a}-{a+n-1}'+'}')
            a+=n
        tab.append(' & & '+' & '.join(heads)+r' \\')
        tab.append(''.join(lines))
    labels=[x[1:] if wide else ('Overall' if x=='All' else x) for x in cols]
    tab += [r'\textit{Agent} & \textit{Bank} & '+' & '.join(labels)+r' \\',r'\midrule']
    for ai,agent in enumerate(AGENTS):
        if ai:
            tab.append(r'\midrule[.22pt]')
        for bi,bank in enumerate(MAIN):
            first=r'\multirow{3}{*}{'+agent+'}' if bi==0 else ''
            label=r'\textbf{Best}' if bi==2 else bank
            cells=[]
            for d in cols:
                v=scores[lev,agent,bank,d]
                num=f'{v:.1f}' if v is not None else 'n.a.'
                cells.append(r'\textcolor{ReportBlue}{'+num+'}' if d=='All' else num)
            tab.append(' & '.join([first,label,*cells])+r' \\')
    tab.extend([r'\bottomrule',r'\end{tabular*}\par'])
    (BUILD/f'{suffix}.tex').write_text('\n'.join(tab)+'\n')


def simulate():
    check()
    BUILD.mkdir(exist_ok=True)
    scores,buckets=aggregate(simulated())
    p=process()
    export(BUILD/'simulated',scores,buckets,p)
    for lev in LEVELS:
        grid(scores,lev,DIMS+['All'],lev)
    grid(scores,'L0',ITEMS[:15],'items-a',True)
    grid(scores,'L0',ITEMS[15:],'items-b',True)
    figures.font()
    figures.development(p)
    figures.checkpoints(scores)


def typeset(combined):
    tex=ROOT.parent/'latex'
    (tex/'build').mkdir(exist_ok=True)
    preamble=(tex/'main.tex').read_text().split(r'\begin{document}')[0]
    preamble=preamble.replace(r'\usepackage{graphicx}',r'\usepackage{graphicx,xcolor,booktabs,multirow}')
    preamble+=r"""
\hypersetup{pdftitle={AI Scientist. Experiment design review (simulated Section 3.4)},
pdfsubject={Five-agent study. Simulated scores for layout review only}}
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
