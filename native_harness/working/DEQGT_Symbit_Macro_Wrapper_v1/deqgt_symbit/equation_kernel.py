"""Exact paired-equation moves inspired by al-Khwarizmi's restoration/balancing.

A modern integer implementation, not a claim that historical algebra
used signed polynomial coefficients or Bareiss row elimination.
"""
from dataclasses import dataclass
from math import isqrt
from .errors import Refusal

def _check_tuple(x):
    if not isinstance(x,tuple) or len(x)!=3 or any(type(c) is not int or c.bit_length()>4096 for c in x):
        raise Refusal('ERR_EQUATION','integer coefficients (number, root, square) required')
    return x

@dataclass(frozen=True)
class EquationState:
    left: tuple[int,int,int]
    right: tuple[int,int,int]
    denominator: int=1
    scale: int=1
    def __post_init__(self):
        _check_tuple(self.left);_check_tuple(self.right)
        if any(type(x) is not int or x<1 or x.bit_length()>4096 for x in (self.denominator,self.scale)):
            raise Refusal('ERR_EQUATION','positive bounded source pair metadata')
    def residual(self):
        return tuple(a-b for a,b in zip(self.left,self.right))

@dataclass(frozen=True)
class EquationWitness:
    kind: str
    move: tuple[int,int,int]
    def __post_init__(self):
        _check_tuple(self.move)
        if self.kind not in ('restore','balance','completion') or not any(self.move) or any(x<0 for x in self.move):
            raise Refusal('ERR_EQUATION','named nonzero positive-term move required')

def _shift(s,v,sign):
    return EquationState(tuple(a+sign*b for a,b in zip(s.left,v)),
                         tuple(a+sign*b for a,b in zip(s.right,v)),s.denominator,s.scale)

def restore(s):
    """Modern signed input boundary; add enough of each term to both sides."""
    v=tuple(max(0,-a,-b) for a,b in zip(s.left,s.right))
    w=EquationWitness('restore',v)
    return _shift(s,v,1),w

def balance(s):
    """Remove common positive polynomial terms from both sides."""
    if any(x<0 for x in s.left+s.right):raise Refusal('ERR_EQUATION','restore before balance')
    v=tuple(min(a,b) for a,b in zip(s.left,s.right))
    w=EquationWitness('balance',v)
    return _shift(s,v,-1),w

def undo(s,w):
    prior=_shift(s,w.move,1 if w.kind=='balance' else -1)
    if w.kind=='restore':t,w2=restore(prior)
    elif w.kind=='balance':t,w2=balance(prior)
    else:
        t=_shift(prior,w.move,1);w2=EquationWitness('completion',w.move)
    if t!=s or w2!=w:raise Refusal('ERR_EQUATION','inverse does not match declared move')
    return prior

def standard_form(s):
    """Recognize six positive forms independent of side ordering."""
    if any(x<0 for x in s.left+s.right) or any(a and b for a,b in zip(s.left,s.right)):
        raise Refusal('ERR_EQUATION','positive balanced form required')
    l=tuple(i+1 for i,x in enumerate(s.left) if x)
    r=tuple(i+1 for i,x in enumerate(s.right) if x)
    forms=[((3,),(2,)),((3,),(1,)),((2,),(1,)),((2,3),(1,)),((1,3),(2,)),((1,2),(3,))]
    for i,(a,b) in enumerate(forms,1):
        if (l,r) in ((a,b),(b,a)):return i
    raise Refusal('ERR_EQUATION','not one of six positive standard forms')

def complete_square(s):
    """Bounded positive integer subfamily x²+2a*x=b; refuse unsupported roots."""
    if s.left[0]!=0 or s.left[2]!=s.denominator or s.right[1:]!=(0,0):
        raise Refusal('ERR_EQUATION','normalized monic square-and-roots form required')
    # Coefficients all share D, retaining the original D at every step.
    a,rem=divmod(s.left[1],2*s.denominator);b,rem2=divmod(s.right[0],s.denominator)
    if rem or rem2 or a<1 or b<1:raise Refusal('ERR_EQUATION','positive integer construction required')
    q=a*a+b;k=isqrt(q)
    if k*k!=q or k<=a:raise Refusal('ERR_EQUATION','positive integer square closure not admitted')
    w=EquationWitness('completion',(a*a*s.denominator,0,0))
    t=_shift(s,w.move,1);root=k-a
    if root*root+2*a*root!=b:raise Refusal('ERR_EQUATION','root residual')
    return t,w,root
