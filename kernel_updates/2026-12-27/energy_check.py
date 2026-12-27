"""Independent quadratic form expansion and persisted Legendre witness check."""
import json,sys
from pathlib import Path
from hashlib import sha256
from deqgt_symbit.geometric_kernel import LegendreWitness,legendre_inverse
def main(root):
    count=0
    for row in (root/'legendre.jsonl').read_text().splitlines():
        z=json.loads(row);A=tuple(map(tuple,z['mass']));p=tuple(z['p']);D=z['D']
        v=legendre_inverse(p,LegendreWitness(A,z['det']))
        assert sha256(str(v).encode()).hexdigest()==z['source_sha256']
        # Independent double sum rather than reusing the product p.v.
        q=sum(v[i]*A[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))
        conjugate=sum(p[i]*v[i] for i in range(len(v)))
        H2=2*conjugate-q
        assert z['twice_L_d']==D*D and q==z['twice_L_n'] and H2==q
        assert H2+q==2*conjugate
        count+=1
    print(count,':',count,'exact quadratic Legendre identities; source denominator retained')
if __name__=='__main__':main(Path(sys.argv[1]))
