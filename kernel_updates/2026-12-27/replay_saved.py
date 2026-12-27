"""Read persisted evidence, compare to independent source, verify trusted head."""
import json,sys,hashlib
from pathlib import Path
from benchmark import read_chain
from deqgt_symbit.geometric_kernel import legendre_inverse,LegendreWitness,sylvester_residual
def main(root):
    m=json.loads((root/'results.json').read_text())
    s=(root/'source.bin').read_bytes();assert hashlib.sha256(s).hexdigest()==m['source_file_sha256']
    src=[];pos=0
    while pos<len(s):
        n=int.from_bytes(s[pos:pos+4],'big');pos+=4
        assert n>0 and pos+n<=len(s)
        src.append(s[pos:pos+n]);pos+=n
    assert len(src)==m['unique_geometric_records']
    for mode in ('adaptive','dense'):
        head=bytes.fromhex((root/(mode+'_head.txt')).read_text().strip())
        out=read_chain(root/(mode+'.bin'),head,len(src),mode=='adaptive')
        assert out==src
        print(mode,len(src),':',len(src),'byte-identical source records')
    count=0
    for i,row in enumerate((root/'legendre.jsonl').read_text().splitlines(),1):
        z=json.loads(row); assert i==z['id']
        v=legendre_inverse(z['p'],LegendreWitness(tuple(map(tuple,z['mass'])),z['det']))
        assert hashlib.sha256(str(v).encode()).hexdigest()==z['source_sha256'];count+=1
    assert count==m['counts']['legendre_persisted_inverse']
    print('Legendre',count,':',count,'recovered from persisted conjugate records')
    A=json.loads((root/'sylvester_matrices.json').read_text())
    assert all(sylvester_residual(x)==0 for x in A)
    print('Sylvester',len(A),':',len(A),'zero residual')
if __name__=='__main__':main(Path(sys.argv[1]))
