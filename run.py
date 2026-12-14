"""Enumerate the frozen binary decision model with rational probabilities."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

GRID = [['.01','.05','.2','.5'],['.6','.8','.95'],['.6','.8','.95'],['.25','.5','.75','1'],['.1','.5','.9'],['.7','.9','1'],['1','5'],['1','5'],['.01','.1','.5']]
KEYS = ['prevalence','sensitivity','specificity','attribution','unrelated_reaction','clarification_accuracy','false_positive_cost','miss_cost','question_cost']

def compute(values):
    p,s,t,q,u,a,F,M,C=map(Q,values)
    events=[]
    for y,r,z in product(range(2),repeat=3):
        reaction=q*(s if y else 1-t)+(1-q)*u
        mass=(p if y else 1-p)*(reaction if r else 1-reaction)*(a if z==y else 1-a)
        events.append((y,r,z,mass))
    assert sum(e[3] for e in events)==1
    immediate={}; clarified={}; ask={}
    for r in range(2):
        group=[e for e in events if e[1]==r]
        risks=[sum(e[3]*(M if e[0] else 0) for e in group),sum(e[3]*(F if not e[0] else 0) for e in group)]
        immediate[r]=int(risks[1]<=risks[0])
        after=Q(0)
        for z in range(2):
            subset=[e for e in group if e[2]==z]
            costs=[sum(e[3]*(M if e[0] else 0) for e in subset),sum(e[3]*(F if not e[0] else 0) for e in subset)]
            clarified[r,z]=int(costs[1]<=costs[0]); after+=min(costs)
        ask[r]=after+C*sum(e[3] for e in group)<min(risks)
    output={}
    for policy in ['cue','immediate','always','adaptive']:
        fp=fn=questions=Q(0)
        for y,r,z,mass in events:
            requested=policy=='always' or (policy=='adaptive' and ask[r])
            action=r if policy=='cue' else clarified[r,z] if requested else immediate[r]
            fp+=mass*(action==1 and y==0); fn+=mass*(action==0 and y==1); questions+=mass*requested
        output[policy]={k:str(v) for k,v in {'fp':fp,'fn':fn,'questions':questions,'loss':fp*F+fn*M+questions*C}.items()}
    return output

def main():
    rows=[{'id':i, 'parameters':dict(zip(KEYS,v)), 'policies':compute(v)} for i,v in enumerate(product(*GRID))]
    deltas=[Q(r['policies']['adaptive']['loss'])-Q(r['policies']['immediate']['loss']) for r in rows]
    summary={'worlds':len(rows),'adaptive_vs_immediate':{'strict_gains':sum(d<0 for d in deltas),'ties':sum(d==0 for d in deltas),'losses':sum(d>0 for d in deltas),'mean_loss_delta':str(sum(deltas)/len(deltas))},'interpretation':'Finite authored oracle model. Non-inferiority follows from the adaptive action set. No human accuracy or deployment benefit established.'}
    Path('results').mkdir(exist_ok=True)
    Path('results/worlds.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')
    Path('results/summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
