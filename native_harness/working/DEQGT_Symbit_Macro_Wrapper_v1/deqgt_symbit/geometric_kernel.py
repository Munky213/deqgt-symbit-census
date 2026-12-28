"""Exact, bounded, reversible geometry extension for the Symbit v1 kernel.

Ordered orthogonal blade IDs 1..2**n; scalar ID 1. Integer coefficients,
positive denominator and source scale, an explicit reversible scale witness.
No floating point. Zero coefficients denote absent contributions, not
independent operational identifiers. Format GEK1 is a candidate wire format.
"""
from __future__ import annotations
from dataclasses import dataclass
from hashlib import sha256
from math import gcd
from .errors import Refusal
from .symbit import matrix, bareiss_det, mat_vec, transpose, multiply, identity

MAX_BITS = 4096
MAX_TEXT = 4096
MAX_WIRE = 131072

def _int(x):
    if type(x) is not int or x.bit_length() > MAX_BITS:
        raise Refusal('ERR_TYPE', 'bounded integer required')
    return x

def _positive(x):
    if _int(x) < 1:
        raise Refusal('ERR_SIZE', 'positive integer required')
    return x

def _exact(n, d):
    if not d:
        raise Refusal('ERR_DEN_ZERO', 'exact cancellation by zero')
    q, r = divmod(n, d)
    if r or q*d != n:
        raise Refusal('ERR_EXACT_DIV', 'nonzero inverse cancellation residual')
    return q

@dataclass(frozen=True)
class Algebra:
    metric: tuple[int, ...]
    def __post_init__(self):
        if (not isinstance(self.metric, tuple) or not 1 <= len(self.metric) <= 4
            or any(type(x) is not int or x not in (-1,1) for x in self.metric)):
            raise Refusal('ERR_METRIC', 'ordered orthogonal unit metric, 1..4 axes')
    @property
    def size(self): return 1 << len(self.metric)
    def blade(self, a, b, exterior=False):
        if not (type(a) is type(b) is int and 1 <= a <= self.size and 1 <= b <= self.size):
            raise Refusal('ERR_BLADE', 'blade identifiers outside admitted basis')
        # Masks are axis subsets, not externally visible operational IDs.
        x,y=a-1,b-1
        overlap=x&y
        if exterior and overlap: return 1,0
        sign=1
        for j,g in enumerate(self.metric):
            if x&(1<<j):
                if (y&((1<<j)-1)).bit_count()&1: sign=-sign
                if overlap&(1<<j): sign*=g
        return (x^y)+1,sign
    def basis(self,i):
        if type(i) is not int or not 1<=i<=self.size:
            raise Refusal('ERR_BLADE', 'invalid blade identifier')
        return tuple(int(j==i) for j in range(1,self.size+1))
    def _check(self,a):
        if not isinstance(a,tuple) or len(a)!=self.size:
            raise Refusal('ERR_MATRIX','coefficient tuple dimension mismatch')
        for c in a: _int(c)
    def mul(self,a,b,exterior=False):
        self._check(a); self._check(b)
        out=[0]*self.size
        for i,x in enumerate(a,1):
            if x:
                for j,y in enumerate(b,1):
                    if y:
                        k,s=self.blade(i,j,exterior)
                        out[k-1]+=s*x*y
        for c in out: _int(c)
        return tuple(out)
    def reverse(self,a):
        self._check(a)
        return tuple(c*(-1 if ((i.bit_count()*(i.bit_count()-1))>>1)&1 else 1)
                     for i,c in enumerate(a))
    def vector(self,coordinates):
        if len(coordinates)!=len(self.metric):
            raise Refusal('ERR_MATRIX','vector dimension')
        out=[0]*self.size
        for i,x in enumerate(coordinates): out[1<<i]=_int(x)
        return tuple(out)
    def sandwich(self,r,x):
        return self.mul(self.mul(r,x),self.reverse(r))

@dataclass(frozen=True)
class GeometricState:
    metric: tuple[int,...]
    coefficients: tuple[int,...]
    denominator: int
    scale: int
    frame: str
    unit: str
    def __post_init__(self):
        Algebra(self.metric)._check(self.coefficients)
        _positive(self.denominator);_positive(self.scale)
        for t in (self.frame,self.unit):
            if not isinstance(t,str) or not t or len(t.encode('utf-8'))>MAX_TEXT:
                raise Refusal('ERR_METADATA','nonempty bounded frame and unit required')

@dataclass(frozen=True)
class RotorWitness:
    rotor: tuple[int,...]
    rotor_denominator: int
    common_factor: int
    def __post_init__(self):
        if not isinstance(self.rotor,tuple):raise Refusal('ERR_TYPE','tuple rotor required')
        for c in self.rotor:_int(c)
        _positive(self.rotor_denominator);_positive(self.common_factor)

def checked_rotor(A,r,d):
    A._check(r);_positive(d)
    if any(c and i.bit_count()%2 for i,c in enumerate(r)):
        raise Refusal('ERR_ROTOR','even-grade rotor required')
    expected=(d*d,)+(0,)*(A.size-1)
    if A.mul(r,A.reverse(r))!=expected or A.mul(A.reverse(r),r)!=expected:
        raise Refusal('ERR_ROTOR','two-sided norm not certified')
    # A normalized even multivector must preserve vector grade to be
    # admitted as a rotor (not all normalized multivectors are versors).
    for i in range(len(A.metric)):
        mapped=A.sandwich(r,A.basis((1<<i)+1))
        if any(c and j.bit_count()!=1 for j,c in enumerate(mapped)):
            raise Refusal('ERR_ROTOR','rotor fails vector-grade preservation')

def rotor_forward(source,r,d,*,compact=True):
    A=Algebra(source.metric);checked_rotor(A,r,d)
    if not any(source.coefficients):
        raise Refusal('ERR_ZERO_BOUNDARY','all-zero source routed outside rotor admission')
    raw=A.sandwich(r,source.coefficients)
    raw_d=source.denominator*d*d
    factor=1
    if compact:
        factor=raw_d
        for c in raw:factor=gcd(factor,abs(c))
    t=GeometricState(source.metric,tuple(_exact(c,factor) for c in raw),
                     _exact(raw_d,factor),source.scale,source.frame,source.unit)
    witness=RotorWitness(r,d,factor)
    # Intermediate inverse products are bounded too. Refuse before emission.
    if rotor_inverse(t,witness)!=source:
        raise Refusal("ERR_INVERSE","rotor source mismatch")
    return t,witness

def rotor_inverse(t,w):
    A=Algebra(t.metric);checked_rotor(A,w.rotor,w.rotor_denominator)
    if not any(t.coefficients):
        raise Refusal('ERR_ZERO_BOUNDARY','all-zero transfer routed outside rotor admission')
    d=w.rotor_denominator;g=w.common_factor
    raw=A.sandwich(A.reverse(w.rotor),tuple(c*g for c in t.coefficients))
    recovered=tuple(_exact(c,d**4) for c in raw)
    source=GeometricState(t.metric,recovered,_exact(t.denominator*g,d*d),
                          t.scale,t.frame,t.unit)
    return source

# Compact canonical signed coefficient encoding. Bounds apply at decoding,
# and both dense and sparse alternatives are measured before admission.
def _u(n):
    _int(n)
    if n<0:raise Refusal('ERR_WIRE','unsigned integer negative')
    buf=bytearray()
    while n>=128:buf.append((n&127)|128);n>>=7
    buf.append(n);return bytes(buf)

def _s(n):
    _int(n)
    z=2*n if n>=0 else -2*n-1
    # zigzag may be one bit wider than admitted coefficient
    if z.bit_length()>MAX_BITS:
        raise Refusal('ERR_WIRE','coefficient too wide for wire')
    return _u(z)

def _coeff(a,adaptive):
    dense=b'D'+b''.join(_s(x) for x in a)
    mask=sum(1<<i for i,x in enumerate(a) if x)
    sparse=b'S'+_u(mask)+b''.join(_s(x) for x in a if x)
    return min((dense,sparse),key=len) if adaptive else dense

def _text(s):
    b=s.encode('utf-8');return _u(len(b))+b

def encode_state(x,*,adaptive=True):
    metric=bytes(1 if t==1 else 2 for t in x.metric)
    return b'GKS1'+_u(len(metric))+metric+_u(x.denominator)+_u(x.scale)+_text(x.frame)+_text(x.unit)+_coeff(x.coefficients,adaptive)

class _Reader:
    def __init__(self,b):
        if type(b) is not bytes or len(b)>MAX_WIRE:raise Refusal('ERR_WIRE','invalid wire size/type')
        self.b=b;self.i=0
    def take(self,n):
        if n<0 or self.i+n>len(self.b):raise Refusal('ERR_WIRE','truncated record')
        v=self.b[self.i:self.i+n];self.i+=n;return v
    def u(self):
        start=self.i;v=0;shift=0
        while True:
            c=self.take(1)[0];v|=(c&127)<<shift
            if not c&128:break
            shift+=7
            if shift>MAX_BITS:raise Refusal('ERR_WIRE','integer exceeds configured bound')
        if v.bit_length()>MAX_BITS or self.b[start:self.i]!=_u(v):
            raise Refusal('ERR_WIRE','overlong/noncanonical integer')
        return v
    def s(self):
        n=self.u();return -(n//2)-1 if n&1 else n//2
    def text(self):
        n=self.u()
        if not 1<=n<=MAX_TEXT:raise Refusal('ERR_WIRE','text length')
        try:return self.take(n).decode('utf-8')
        except UnicodeError as e:raise Refusal('ERR_WIRE','invalid UTF-8') from e
    def coeff(self,n):
        mode=self.take(1)
        if mode==b'D':return tuple(self.s() for _ in range(n))
        if mode==b'S':
            mask=self.u()
            if mask>>n:raise Refusal('ERR_WIRE','blade mask outside basis')
            a=tuple(self.s() if mask&(1<<j) else 0 for j in range(n))
            if sum(1<<i for i,x in enumerate(a) if x)!=mask:
                raise Refusal('ERR_WIRE','sparse coefficient was absent')
            return a
        raise Refusal('ERR_WIRE','unknown coefficient codec')
    def end(self):
        if self.i!=len(self.b):raise Refusal('ERR_WIRE','trailing bytes')

def decode_state(b,*,adaptive=True):
    r=_Reader(b)
    if r.take(4)!=b'GKS1':raise Refusal('ERR_WIRE','bad state version')
    n=r.u()
    if not 1<=n<=4:raise Refusal('ERR_METRIC','metric dimension')
    metric=r.take(n)
    if any(x not in (1,2) for x in metric):raise Refusal('ERR_METRIC','metric sign')
    metric=tuple(1 if x==1 else -1 for x in metric)
    d,s=r.u(),r.u();frame,unit=r.text(),r.text()
    x=GeometricState(metric,r.coeff(1<<n),d,s,frame,unit)
    r.end()
    if encode_state(x,adaptive=adaptive)!=b:raise Refusal('ERR_WIRE','noncanonical state')
    return x

def encode_transfer(t,w,*,adaptive=True):
    payload=encode_state(t,adaptive=adaptive)
    return b'GKT1'+_u(len(payload))+payload+_u(w.rotor_denominator)+_u(w.common_factor)+_coeff(w.rotor,adaptive)

def decode_transfer(b,*,adaptive=True):
    r=_Reader(b)
    if r.take(4)!=b'GKT1':raise Refusal('ERR_WIRE','bad transfer version')
    t=decode_state(r.take(r.u()),adaptive=adaptive)
    d,g=r.u(),r.u();w=RotorWitness(r.coeff(len(t.coefficients)),d,g)
    r.end();checked_rotor(Algebra(t.metric),w.rotor,d)
    if encode_transfer(t,w,adaptive=adaptive)!=b:raise Refusal('ERR_WIRE','noncanonical transfer')
    return t,w

@dataclass(frozen=True)
class SealedTransfer:
    payload: bytes
    source_sha256: bytes
    payload_sha256: bytes
    def __post_init__(self):
        if any(type(t) is not bytes or len(t)!=32 for t in (self.source_sha256,self.payload_sha256)):
            raise Refusal('ERR_PROVENANCE','32-byte SHA-256 digests required')
        if type(self.payload) is not bytes or len(self.payload)>MAX_WIRE:
            raise Refusal('ERR_WIRE','invalid payload')
    def as_bytes(self):
        return b'GKL1'+self.source_sha256+self.payload_sha256+self.payload
    @classmethod
    def from_bytes(cls,b):
        r=_Reader(b)
        if r.take(4)!=b'GKL1':raise Refusal('ERR_WIRE','bad sealed version')
        source,transmitted=r.take(32),r.take(32)
        return cls(r.take(len(b)-r.i),source,transmitted)

def seal_transfer(source,t,w,*,adaptive=True):
    payload=encode_transfer(t,w,adaptive=adaptive)
    return SealedTransfer(payload,sha256(encode_state(source)).digest(),sha256(payload).digest())

def recover_sealed(s,*,adaptive=True):
    if sha256(s.payload).digest()!=s.payload_sha256:
        raise Refusal('ERR_PROVENANCE','transfer digest mismatch')
    t,w=decode_transfer(s.payload,adaptive=adaptive)
    recovered=rotor_inverse(t,w)
    if sha256(encode_state(recovered)).digest()!=s.source_sha256:
        raise Refusal('ERR_PROVENANCE','source digest mismatch')
    return recovered

def adjugate(A):
    A=matrix(A); n=len(A)
    if n==1:return ((1,),)
    co=tuple(tuple((-1)**(i+j)*bareiss_det(tuple(tuple(c for k,c in enumerate(row) if k!=j)
          for l,row in enumerate(A) if l!=i)) for j in range(n)) for i in range(n))
    return transpose(co)

@dataclass(frozen=True)
class LegendreWitness:
    mass: tuple[tuple[int,...],...]
    determinant: int
    def __post_init__(self):
        A=matrix(self.mass);_int(self.determinant)
        if not isinstance(self.mass,tuple) or any(not isinstance(row,tuple) for row in self.mass):
            raise Refusal('ERR_LEGENDRE','immutable matrix witness required')
        if A!=transpose(A) or self.determinant==0 or bareiss_det(A)!=self.determinant:
            raise Refusal('ERR_LEGENDRE','symmetric regular quadratic form required')

def legendre_forward(A,v):
    A=matrix(A);v=tuple(_int(x) for x in v)
    if len(v)!=len(A):raise Refusal('ERR_MATRIX','conjugate input dimension')
    if not any(v):raise Refusal('ERR_ZERO_BOUNDARY','all-zero velocity route')
    w=LegendreWitness(A,bareiss_det(A))
    return tuple(_int(x) for x in mat_vec(A,v)),w

def legendre_inverse(p,w):
    J=adjugate(w.mass);n=len(J)
    expected=tuple(tuple(w.determinant*x for x in row) for row in identity(n))
    if multiply(w.mass,J)!=expected or multiply(J,w.mass)!=expected:
        raise Refusal('ERR_INVERSE','adjugate identity failed')
    p=tuple(_int(x) for x in p)
    if len(p)!=n:raise Refusal('ERR_MATRIX','conjugate input dimension')
    if not any(p):raise Refusal('ERR_ZERO_BOUNDARY','all-zero momentum route')
    return tuple(_exact(v,w.determinant) for v in mat_vec(J,p))

def sylvester_residual(A):
    """Desnanot–Jacobi/Sylvester determinant identity at outer corners."""
    A=matrix(A);n=len(A)
    if n<2:raise Refusal('ERR_SIZE','need at least two axes')
    def minor(rows,cols):
        M=tuple(tuple(v for j,v in enumerate(row) if j not in cols)
                for i,row in enumerate(A) if i not in rows)
        return bareiss_det(M) if M else 1
    i,j=0,n-1
    return bareiss_det(A)*minor({i,j},{i,j})-(
        minor({i},{i})*minor({j},{j})-minor({i},{j})*minor({j},{i}))
