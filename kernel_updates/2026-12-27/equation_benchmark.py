"""Deterministic geometry/equality census; private episode material not used."""


def require(condition, label):
    if not condition:
        raise ValueError(label)

import json,os,sys
from pathlib import Path
from random import Random
from hashlib import sha256
from dataclasses import asdict
from deqgt_symbit.equation_kernel import *
from deqgt_symbit.errors import Refusal
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def state(x):return EquationState(tuple(x['left']),tuple(x['right']),x['denominator'],x['scale'])
def witness(x):return EquationWitness(x['kind'],tuple(x['move']))
def main(root):
    root.mkdir(parents=True,exist_ok=True);rng=Random(20261227);source=[];records=[];counts={}
    for i in range(4096):
        D=1+rng.randrange(1000);scale=1+rng.randrange(100)
        left=(-rng.randrange(1,5000),rng.randrange(1,5000),rng.randrange(1,5000))
        right=(rng.randrange(1,5000),rng.randrange(1,5000),rng.randrange(1,5000))
        inputs=[(EquationState(left,right,D,scale),restore),(EquationState(tuple(rng.randrange(1,5000) for _ in range(3)),tuple(rng.randrange(1,5000) for _ in range(3)),D,scale),balance)]
        if i<2048:
            a=1+rng.randrange(1000);x=1+rng.randrange(1000);b=x*x+2*a*x
            inputs.append((EquationState((0,2*a*D,D),(b*D,0,0),D,scale),complete_square))
        for s,fn in inputs:
            result=fn(s);t,w=result[:2]
            require(undo(t,w)==s and t.residual()==s.residual(), 'equation_benchmark check 24')
            if fn is complete_square:
                root_value=result[2];require(s.left[1]*root_value+s.left[2]*root_value**2==s.right[0], 'equation_benchmark check 26')
            index=len(source)+1
            source.append(canonical({'id':index,**asdict(s)}))
            records.append(canonical({'id':index,'transformed':asdict(t),'witness':asdict(w)}))
            counts[w.kind]=counts.get(w.kind,0)+1
    for filename,rows in [('equation_source.jsonl',source),('equation_forward.jsonl',records)]:
        with (root/filename).open('w') as f:
            f.write('\n'.join(rows)+'\n');f.flush();os.fsync(f.fileno())
    recovered=[]
    for i,line in enumerate((root/'equation_forward.jsonl').read_text().splitlines(),1):
        z=json.loads(line);require(z['id']==i, 'equation_benchmark check 36')
        recovered.append(canonical({'id':i,**asdict(undo(state(z['transformed']),witness(z['witness'])))}))
    out=('\n'.join(recovered)+'\n').encode()
    require(out==(root/'equation_source.jsonl').read_bytes(), 'equation_benchmark check 39')
    (root/'equation_recovered.jsonl').write_bytes(out)
    historic=EquationState((0,10,1),(39,0,0));t,w,x=complete_square(historic)
    require(x==3 and t.left==(25,10,1) and t.right==(64,0,0), 'equation_benchmark check 42')
    result={'seed':20261227,'counts':counts,'persisted_source_inverse':len(recovered),'source_sha256':sha256(out).hexdigest(),'historical_example_root':x}
    (root/'equation_results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main(Path(sys.argv[1]))
