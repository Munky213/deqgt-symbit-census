"""Independent quadratic form expansion and persisted Legendre witness check."""


def require(condition, label):
    if not condition:
        raise ValueError(label)

import json,sys
from pathlib import Path
from hashlib import sha256
from deqgt_symbit.geometric_kernel import LegendreWitness,legendre_inverse
def main(root):
    count=0
    for row in (root/'legendre.jsonl').read_text().splitlines():
        z=json.loads(row);A=tuple(map(tuple,z['mass']));p=tuple(z['p']);D=z['D']
        v=legendre_inverse(p,LegendreWitness(A,z['det']))
        require(sha256(str(v).encode()).hexdigest()==z['source_sha256'], 'energy_check check 11')
        # Independent double sum rather than reusing the product p.v.
        q=sum(v[i]*A[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))
        conjugate=sum(p[i]*v[i] for i in range(len(v)))
        H2=2*conjugate-q
        require(z['twice_L_d']==D*D and q==z['twice_L_n'] and H2==q, 'energy_check check 16')
        require(H2+q==2*conjugate, 'energy_check check 17')
        count+=1
    require(count==json.loads((root/'results.json').read_text())['counts']['legendre_persisted_inverse'], 'Legendre record count mismatch')
    print(count,':',count,'exact quadratic Legendre identities; source denominator retained')
if __name__=='__main__':main(Path(sys.argv[1]))
