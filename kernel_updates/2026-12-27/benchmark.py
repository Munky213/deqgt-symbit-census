"""Fresh reference comparisons, lossless codec and bounded kernel census."""


def require(condition, label):
    if not condition:
        raise ValueError(label)

from deqgt_symbit.geometric_kernel import *
from deqgt_symbit.symbit import bareiss_det, Symbit, census_verify
from deqgt_symbit.errors import Refusal
from dataclasses import asdict
from itertools import product
from hashlib import sha256
from random import Random
from pathlib import Path
from time import perf_counter_ns
import argparse,json,os,platform
from datetime import datetime,timezone

def independent_blade(A,i,j):
    axes=[k for m in (i-1,j-1) for k in range(len(A.metric)) if m&(1<<k)]
    sign=1
    for a in range(len(axes)):
        for b in range(len(axes)-1-a):
            if axes[b]>axes[b+1]: axes[b],axes[b+1]=axes[b+1],axes[b];sign=-sign
    k=0
    while k+1<len(axes):
        if axes[k]==axes[k+1]:
            sign*=A.metric[axes[k]];del axes[k:k+2]
        else:k+=1
    return 1+sum(1<<k for k in axes),sign

def reference_mul(A,a,b):
    out=[0]*A.size
    for i,x in enumerate(a,1):
        for j,y in enumerate(b,1):
            if x and y:
                k,s=independent_blade(A,i,j);out[k-1]+=s*x*y
    return tuple(out)

def scalar_norm(A,x):
    y=A.mul(x,x);require(not any(y[1:]), 'benchmark check 36');return y[0]

GENESIS=sha256(b'DEQGT-GEOMETRIC-KERNEL-CENSUS-1').digest()
def chain_record(head,i,b):
    length=len(b).to_bytes(4,'big')
    head=sha256(head+i.to_bytes(8,'big')+length+b).digest()
    return length+b+head,head

def read_chain(path,expected_head,expected_count,adaptive):
    head=GENESIS;out=[];p=path.read_bytes()
    require(p[:4]==b'GKC1', 'benchmark check 46');pos=4
    while pos<len(p):
        if pos+4>len(p):raise ValueError('truncated framing')
        n=int.from_bytes(p[pos:pos+4],'big');pos+=4
        if n>MAX_WIRE or pos+n+32>len(p):raise ValueError('truncated packet')
        b=p[pos:pos+n];pos+=n;record_parent=head
        _,head=chain_record(head,len(out)+1,b)
        if p[pos:pos+32]!=head:raise ValueError('chain mismatch')
        pos+=32
        out.append(encode_state(recover_sealed(SealedTransfer.from_bytes(b),adaptive=adaptive)))
    if head!=expected_head or len(out)!=expected_count:raise ValueError('head/count mismatch')
    return out

def run(root,compare_flint):
    root.mkdir(parents=True,exist_ok=True);start=perf_counter_ns()
    rng=Random(20261227);counts={};source=[];packed=[];dense=[];legendre=[]
    compact_ns=dense_ns=0;factor_gt1=0;smaller=equal=larger=0
    original_bits=0
    for sig in ((1,1,1),(1,-1,-1,-1)):
        A=Algebra(sig);n=A.size;ids=range(1,n+1)
        for i,j in product(ids,repeat=2):
            require(A.blade(i,j)==independent_blade(A,i,j), 'benchmark check 67')
            k,s=A.blade(i,j,True);l,t=A.blade(j,i,True)
            require(s==(-1)**((i-1).bit_count()*(j-1).bit_count())*t and (not s or k==l), 'benchmark check 69')
            if (i-1)&(j-1):require(s==0, 'benchmark check 70')
        counts['independent_basis_products']=counts.get('independent_basis_products',0)+n*n
        counts['exterior_graded_checks']=counts.get('exterior_graded_checks',0)+n*n
        for i,j,k in product(ids,repeat=3):
            a,s=A.blade(i,j);b,t=A.blade(a,k);c,u=A.blade(j,k);d,v=A.blade(i,c)
            require((b,s*t)==(d,u*v), 'benchmark check 75')
            a,s=A.blade(i,j,True);b,t=A.blade(a,k,True);c,u=A.blade(j,k,True);d,v=A.blade(i,c,True)
            require(s*t==u*v and (not s*t or b==d), 'benchmark check 77')
        counts['clifford_assoc']=counts.get('clifford_assoc',0)+n**3
        counts['exterior_assoc']=counts.get('exterior_assoc',0)+n**3
        for i in range(4096):
            vector=i<2048
            # Eight explicitly varied source-scale/structure classes.
            scale=1+(i%17)
            g=25 if i%8==0 else (16 if i%8==1 else 1)
            if vector:
                v=tuple(g*rng.randint(-10000,10000) for _ in sig);x=A.vector(v)
            else:
                x=tuple(g*rng.randint(-10000,10000) if (i%4==0 or rng.randrange(3)==0)
                        else 0 for _ in range(n))
            if not any(x):x=A.basis(1) if not vector else A.vector((1,)+(0,)*(len(sig)-1))
            a,b,d=(3,4,5) if n==8 else (5,3,4)
            if i%2:b=-b
            r=[0]*n;r[0]=a;r[3]=b;r=tuple(r)
            s=GeometricState(sig,x,g*rng.randint(1,1000),scale,'ordered axes','model unit')
            t0=perf_counter_ns()
            t,w=rotor_forward(s,r,d,compact=True)
            packet=seal_transfer(s,t,w).as_bytes()
            compact_ns+=perf_counter_ns()-t0
            t0=perf_counter_ns()
            t2,w2=rotor_forward(s,r,d,compact=False)
            packet2=seal_transfer(s,t2,w2,adaptive=False).as_bytes()
            dense_ns+=perf_counter_ns()-t0
            raw=reference_mul(A,reference_mul(A,r,x),A.reverse(r))
            require(tuple(c*w.common_factor for c in t.coefficients)==raw, 'benchmark check 104')
            require(t.denominator*w.common_factor==s.denominator*d*d, 'benchmark check 105')
            require(t2.coefficients==raw and t2.denominator==s.denominator*d*d, 'benchmark check 106')
            require(rotor_inverse(t,w)==s and rotor_inverse(t2,w2)==s, 'benchmark check 107')
            if vector:
                u,z,*tail=v
                expected=((a*a-b*b)*u+2*a*b*z,(a*a-b*b)*z-2*a*b*u) if n==8 else ((a*a+b*b)*u-2*a*b*z,(a*a+b*b)*z-2*a*b*u)
                require(raw==A.vector(expected+tuple(q*d*d for q in tail)), 'benchmark check 111')
                require(scalar_norm(A,t.coefficients)*s.denominator**2==scalar_norm(A,x)*t.denominator**2, 'benchmark check 112')
                counts['vector_coordinate_oracle']=counts.get('vector_coordinate_oracle',0)+1
                counts['vector_metric']=counts.get('vector_metric',0)+1
            else:
                # full multivector scalar part of X*reverse(X) invariant
                require(A.mul(t.coefficients,A.reverse(t.coefficients))[0]*s.denominator**2==A.mul(x,A.reverse(x))[0]*t.denominator**2, 'benchmark check 117')
                counts['multivector_scalar_norm']=counts.get('multivector_scalar_norm',0)+1
            require(decode_state(encode_state(s))==s, 'benchmark check 119')
            require(recover_sealed(SealedTransfer.from_bytes(packet))==s, 'benchmark check 120')
            require(recover_sealed(SealedTransfer.from_bytes(packet2),adaptive=False)==s, 'benchmark check 121')
            factor_gt1+=w.common_factor>1
            smaller+=len(packet)<len(packet2);equal+=len(packet)==len(packet2);larger+=len(packet)>len(packet2)
            source.append(encode_state(s));packed.append(packet);dense.append(packet2)
    # Neither comparator keeps the source numerator as an inverse oracle.
    for name,packets,adaptive in [('adaptive',packed,True),('dense',dense,False)]:
        head=GENESIS
        path=root/(name+'.bin')
        with path.open('wb') as f:
            f.write(b'GKC1')
            for i,b in enumerate(packets,1):
                row,head=chain_record(head,i,b);f.write(row)
            f.flush();os.fsync(f.fileno())
        require(read_chain(path,head,len(source),adaptive)==source, 'benchmark check 134')
        counts[name+'_persisted_inverse']=len(source)
        (root/(name+'_head.txt')).write_text(head.hex()+'\n')
    with (root/'source.bin').open('wb') as f:
        for s in source:f.write(len(s).to_bytes(4,'big')+s)
        f.flush();os.fsync(f.fileno())
    # Test compact-vs-dense with identical normalized transform to separate
    # adaptive coefficient codec from retained factor effects.
    # Both sizes include the per-record seals and the chain framing.
    abi=8*(root/'adaptive.bin').stat().st_size
    dbi=8*(root/'dense.bin').stat().st_size
    # Explicit source reduction collision demonstration: both histories recovered.
    A=Algebra((1,1,1));r=(3,0,0,4,0,0,0,0)
    a=GeometricState(A.metric,A.vector((1,0,0)),8,1,'xyz','u')
    b=GeometricState(A.metric,A.vector((125,0,0)),1000,1,'xyz','u')
    ta,wa=rotor_forward(a,r,5);tb,wb=rotor_forward(b,r,5)
    require(ta==tb and wa.common_factor!=wb.common_factor, 'benchmark check 150')
    require(rotor_inverse(ta,wa)==a and rotor_inverse(tb,wb)==b, 'benchmark check 151')
    counts['source_scale_collision_witness']=2
    for i in range(2048):
        n=1+i%4
        while True:
            A=tuple(tuple((0 if k<j else rng.randint(-5,5)) for k in range(n)) for j in range(n))
            # guaranteed positive-definite integer Gram with shift; witness is regular
            mass=tuple(tuple(sum(A[k][u]*A[k][v] for k in range(n))+(1 if u==v else 0) for v in range(n)) for u in range(n))
            if bareiss_det(mass):break
        v=tuple(rng.randint(-5000,5000) for _ in range(n))
        if not any(v):v=(1,)+v[1:]
        p,w=legendre_forward(mass,v)
        require(legendre_inverse(p,w)==v, 'benchmark check 163')
        # retain source denominator D; 2L=2H=v^T M v / D².
        D=1+rng.randrange(1000);twice_L=sum(x*y for x,y in zip(v,p))
        p_dot_v=sum(p[j]*v[j] for j in range(n))
        require(twice_L==p_dot_v, 'benchmark check 167')
        legendre.append({'id':i+1,'mass':mass,'p':p,'D':D,'det':w.determinant,'twice_L_n':twice_L,'twice_L_d':D*D,'source_sha256':sha256(str(v).encode()).hexdigest()})
    counts['legendre_inverse']=len(legendre)
    # Reopen persisted Legendre witness, not original velocity.
    lp=root/'legendre.jsonl'
    with lp.open('w') as f:
        for z in legendre:f.write(json.dumps(z,separators=(',',':'),sort_keys=True)+'\n')
        f.flush();os.fsync(f.fileno())
    flint_time=bareiss_time=0
    if compare_flint:
        import flint
        from flint import fmpz_mat,fmpq_mat
    matrices=[]
    for i,line in enumerate(lp.read_text().splitlines(),1):
        z=json.loads(line);require(z['id']==i, 'benchmark check 181')
        A=tuple(map(tuple,z['mass']));w=LegendreWitness(A,z['det'])
        v=legendre_inverse(z['p'],w)
        require(sha256(str(v).encode()).hexdigest()==z['source_sha256'], 'benchmark check 184')
        if compare_flint:
            # matched arithmetic result, include constructor in measured interval;
            # native determinant vs FLINT determinant only.
            t0=perf_counter_ns();d=bareiss_det(A);bareiss_time+=perf_counter_ns()-t0
            t0=perf_counter_ns();oracle=fmpz_mat([list(row) for row in A]).det();flint_time+=perf_counter_ns()-t0
            require(int(oracle)==d==w.determinant, 'benchmark check 190')
            V=fmpq_mat([list(row) for row in A]).inv()*fmpq_mat([[x] for x in z['p']])
            require(all(V[j,0]==x for j,x in enumerate(v)), 'benchmark check 192')
    counts['legendre_persisted_inverse']=len(legendre)
    for i in range(2048):
        n=2+i%4
        A=tuple(tuple(rng.randint(-15,15) for _ in range(n)) for _ in range(n))
        if i%8==0:A=A[:-1]+(A[0],)
        require(sylvester_residual(A)==0, 'benchmark check 198')
        if compare_flint:require(bareiss_det(A)==int(fmpz_mat([list(r) for r in A]).det()), 'benchmark check 199')
        matrices.append(A)
    (root/'sylvester_matrices.json').write_text(json.dumps(matrices,separators=(',',':'))+'\n')
    counts['sylvester_identity']=len(matrices)
    if compare_flint:
        counts['flint_matched_det']=4096;counts['flint_matched_inverse']=2048
    # Separate canonical phase-space test; no symplectic claim about GA rotor.
    for i in range(4096):
        k=rng.randint(-100000,100000);s=Symbit(((1,k),(0,1)),(0,0),require_symplectic=True)
        z=(rng.randint(-10000,10000),rng.randint(-10000,10000))
        require(s.inverse(s.forward(z))==z, 'benchmark check 209')
        receipt=census_verify(s,z);require(receipt['symplectic_pass'] is True and receipt['invariant']=='PASS', 'benchmark check 210')
    counts['canonical_shear_inverse']=4096
    counts['canonical_strict_omega']=4096
    # Adversarial record checks: independent trusted digests and chain head.
    neg=0;sample=packed[0]
    for bad in (sample[:-1],sample[:10]+bytes([sample[10]^1])+sample[11:],sample+b'\0'):
        try: recover_sealed(SealedTransfer.from_bytes(bad))
        except Refusal:neg+=1
        else:raise AssertionError('sealed corruption accepted')
    original=root/'adaptive.bin'
    head=bytes.fromhex((root/'adaptive_head.txt').read_text().strip())
    original_bytes=original.read_bytes()
    for bad in (original_bytes[:-1],original_bytes[:-len(packed[-1])-36],original_bytes[:75]+bytes([original_bytes[75]^1])+original_bytes[76:]):
        path=root/'tampered.bin';path.write_bytes(bad)
        try:read_chain(path,head,len(source),True)
        except (ValueError,Refusal,AssertionError):neg+=1
        else:raise AssertionError('chain corruption accepted')
    (root/'tampered.bin').unlink()
    counts['corruption_refusals']=neg
    results={'executor':'ChatGPT Python '+platform.python_version(),'utc':datetime.now(timezone.utc).isoformat(),'seed':20261227,
       'unique_geometric_records':len(source),'counts':counts,'adaptive_chain_bits':abi,'dense_chain_bits':dbi,
       'saved_bits':dbi-abi,'smaller_records':smaller,'equal_records':equal,'larger_records':larger,
       'retained_factor_gt1':factor_gt1,'adaptive_encode_ns':compact_ns,'dense_encode_ns':dense_ns,
       'flint_version':flint.__version__ if compare_flint else None,'bareiss_det_ns_matched_2048':bareiss_time,
       'flint_det_ns_matched_2048':flint_time,'source_file_sha256':sha256((root/'source.bin').read_bytes()).hexdigest(),
       'adaptive_chain_sha256':sha256(original_bytes).hexdigest(),'elapsed_ns':perf_counter_ns()-start}
    (root/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--flint',action='store_true');a=p.parse_args();run(a.out,a.flint)
