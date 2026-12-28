"""Read persisted evidence, compare to independent source, verify trusted head."""


def require(condition, label):
    if not condition:
        raise ValueError(label)

import json,sys,hashlib
from pathlib import Path
from benchmark import read_chain
from deqgt_symbit.geometric_kernel import legendre_inverse,LegendreWitness,sylvester_residual
def main(root):
    m=json.loads((root/'results.json').read_text())
    s=(root/'source.bin').read_bytes();require(hashlib.sha256(s).hexdigest()==m['source_file_sha256'], 'replay_saved check 8')
    src=[];pos=0
    while pos<len(s):
        n=int.from_bytes(s[pos:pos+4],'big');pos+=4
        require(n>0 and pos+n<=len(s), 'replay_saved check 12')
        src.append(s[pos:pos+n]);pos+=n
    require(len(src)==m['unique_geometric_records'], 'replay_saved check 14')
    for mode in ('adaptive','dense'):
        head=bytes.fromhex((root/(mode+'_head.txt')).read_text().strip())
        out=read_chain(root/(mode+'.bin'),head,len(src),mode=='adaptive')
        require(out==src, 'replay_saved check 18')
        print(mode,len(src),':',len(src),'byte-identical source records')
    count=0
    for i,row in enumerate((root/'legendre.jsonl').read_text().splitlines(),1):
        z=json.loads(row); require(i==z['id'], 'replay_saved check 22')
        v=legendre_inverse(z['p'],LegendreWitness(tuple(map(tuple,z['mass'])),z['det']))
        require(hashlib.sha256(str(v).encode()).hexdigest()==z['source_sha256'], 'replay_saved check 24');count+=1
    require(count==m['counts']['legendre_persisted_inverse'], 'replay_saved check 25')
    print('Legendre',count,':',count,'recovered from persisted conjugate records')
    A=json.loads((root/'sylvester_matrices.json').read_text())
    require(len(A)==m['counts']['sylvester_identity'], 'Sylvester record count mismatch')
    require(all(sylvester_residual(x)==0 for x in A), 'replay_saved check 28')
    print('Sylvester',len(A),':',len(A),'zero residual')
if __name__=='__main__':main(Path(sys.argv[1]))
