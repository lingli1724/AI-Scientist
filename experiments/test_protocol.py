"""Run with python3 -B -m unittest test_protocol in this directory."""
import csv
import tempfile
import unittest
from pathlib import Path
from protocol import (MAIN, STAGES, LEVELS, DIMS, AGENTS, ITEMS, D_HEADERS, dimension_mean,
                      check, simulated, read_observations,
                      score, decision, write, export, aggregate, plan, process)


def read(p):
    with p.open(encoding='utf-8') as f:
        return list(csv.reader(f))[1:]


class Retest(unittest.TestCase):
    def test_scope(self):
        check()
        self.assertEqual(score(['miss','S1','S2','S3','na','unverifiable']),112.5)
        self.assertEqual(score(['miss','miss','na']),0)
        self.assertIsNone(score(['na','unverifiable']))
        self.assertEqual(dimension_mean([0,10,20,30,40]),20)
        self.assertIsNone(dimension_mean([0,10,None,30,40]))
        for v,s in [('miss','S1'),('hit',''),('',''),('unverifiable','S3')]:
            with self.assertRaises(ValueError):
                decision(v,s)

    def test_grids(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)
            plan(out)
            plan_jobs=read(out/'jobs.csv')
            self.assertEqual(len(plan_jobs),1100)
            scope=read(out/'judgments.csv')
            self.assertEqual(len(scope),14500)
            obs=simulated()
            rows=[[j,k,'hit' if v.startswith('S') else v,v if v.startswith('S') else '']
                  for (j,k),v in obs.items()]
            self.assertEqual({(j,k) for j,k,*_ in scope},set(obs))
            path=out/'input.csv'
            head=['job_id','item_id','verdict','severity']
            write(path,head,rows)
            self.assertEqual(read_observations(path),obs)
            vals,cs=aggregate(obs)
            export(out/'tables',vals,cs,process())
            self.assertEqual(sum(len(x) for k,x in cs.items() if k[-1]=='All'),14500)
            for level in LEVELS:
                for a in {j[1] for j in plan_jobs}:
                    for b in MAIN:
                        parts=[v for dim in DIMS for v in cs[level,a,b,dim]]
                        self.assertEqual(score(parts),vals[level,a,b,'All'])
                        self.assertEqual(len(parts),203 if level in ('L0','L2') else 145)
            expected=[[a,b] for a in AGENTS for b in MAIN]
            self.assertEqual(AGENTS,['Codex','Claude Code','ARIS','EvoScientist','ScienceDiscovery'])
            self.assertEqual(MAIN,['No Skill','Baseline','Best Skill'])
            for f in sorted((out/'tables').glob('table-3.*.csv')):
                grid=read(f)
                self.assertEqual([row[:2] for row in grid],expected)
                wide=f.name=='table-3.1-L0.csv'
                with f.open() as opened:
                    self.assertEqual(next(csv.reader(opened))[2:],ITEMS+['Overall'] if wide else D_HEADERS+['Mean'])
                if not wide:
                    for row in grid:
                        self.assertAlmostEqual(sum(map(float,row[2:7]))/5,float(row[-1]),delta=.0001)
            self.assertEqual(len(read(out/'tables/table-counts.csv')),660)
            pooled={tuple(r[:2]):r[-1] for r in read(out/'tables/table-3.1-L0.csv')}
            bybank={tuple(r[:2]):r[2:7] for r in read(out/'tables/table-3.1-prime-L0.csv')}
            for row in read(out/'tables/figure-3.4-L0.csv'):
                if row[1] in MAIN:
                    self.assertEqual(row[2:7],bybank[tuple(row[:2])])
                    self.assertEqual(row[-1],pooled[tuple(row[:2])])
            write(path,head,rows[:-1])
            with self.assertRaises(ValueError):
                read_observations(path)
            partial=read_observations(path,True)
            self.assertEqual(len(partial),10440)
            export(out/'partial',*aggregate(partial,True))
            self.assertEqual(read(out/'partial/table-3.1-L0.csv'),read(out/'tables/table-3.1-L0.csv'))
            self.assertTrue(all(not any(row[2:]) for row in read(out/'partial/figure-3.4-L0.csv')
                                if row[1] not in MAIN))
            write(path,head,rows+[rows[0]])
            with self.assertRaises(ValueError):
                read_observations(path)

    def test_process_counts(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'proc.csv'
            write(path,['stage','level','dimension','hits'],
                  ([s,l,k,1] for s in STAGES for l in LEVELS[1:] for k in DIMS))
            self.assertTrue(all(line==[15]+[3]*5+[5]*3 for line in process(path).values()))
            for line in process().values():
                self.assertEqual(line[0],sum(line[1:6]))
                self.assertEqual(line[0],sum(line[6:]))
