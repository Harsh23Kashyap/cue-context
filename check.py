"""Independent conditional-risk calculation; does not import the enumerator."""
import json
from fractions import Fraction as Q
from pathlib import Path
rows=json.loads(Path('results/worlds.json').read_text())
for row in rows:
    v={k:Q(x) for k,x in row['parameters'].items()}
    p=v['prevalence'];s=v['sensitivity'];t=v['specificity'];q=v['attribution'];u=v['unrelated_reaction'];a=v['clarification_accuracy'];F=v['false_positive_cost'];M=v['miss_cost'];C=v['question_cost']
    sensitivity=q*s+(1-q)*u; false_alarm=q*(1-t)+(1-q)*u
    expected={name:{'fp':Q(0),'fn':Q(0),'questions':Q(0)} for name in ['cue','immediate','always','adaptive']}
    for reaction in (0,1):
        yes=p*(sensitivity if reaction else 1-sensitivity)
        no=(1-p)*(false_alarm if reaction else 1-false_alarm)
        total=yes+no
        immediate_failure=no*F<=yes*M
        after_fp=after_fn=Q(0)
        for answer in (0,1):
            y=yes*(a if answer else 1-a); n=no*(1-a if answer else a)
            if n*F<=y*M:after_fp+=n
            else:after_fn+=y
        ask_cost=after_fp*F+after_fn*M+total*C
        immediate_cost=min(no*F,yes*M)
        for name in expected:
            asked=name=='always' or (name=='adaptive' and ask_cost<immediate_cost)
            if asked:
                expected[name]['fp']+=after_fp;expected[name]['fn']+=after_fn;expected[name]['questions']+=total
            elif reaction if name=='cue' else immediate_failure: expected[name]['fp']+=no
            else:expected[name]['fn']+=yes
    for name,m in expected.items():
        m['loss']=m['fp']*F+m['fn']*M+m['questions']*C
        assert m=={k:Q(x) for k,x in row['policies'][name].items()},(row['id'],name)
assert len(rows)==15552,len(rows)
print(f'Independent rational checker passed {len(rows)} worlds, all four policies and four metrics.')
