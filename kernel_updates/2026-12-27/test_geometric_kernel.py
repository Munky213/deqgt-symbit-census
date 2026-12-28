import unittest
from dataclasses import replace
from deqgt_symbit.geometric_kernel import *
from deqgt_symbit.errors import Refusal
from deqgt_symbit.symbit import bareiss_det

class GeometryTests(unittest.TestCase):
    def setUp(self):
        self.a=Algebra((1,1,1))
        self.r=(3,0,0,4,0,0,0,0)
        self.s=GeometricState(self.a.metric,self.a.vector((125,0,0)),1000,5,'XYZ','mm')

    def test_exterior_orientation(self):
        a,b=self.a.basis(2),self.a.basis(3)
        c=self.a.mul(a,b,True)
        self.assertEqual(c,tuple(-v for v in self.a.mul(b,a,True)))
        self.assertFalse(any(self.a.mul(a,a,True)))

    def test_metric_signature(self):
        a=Algebra((1,1));b=Algebra((1,-1))
        self.assertEqual(a.mul(a.basis(4),a.basis(4))[0],-1)
        self.assertEqual(b.mul(b.basis(4),b.basis(4))[0],1)

    def test_rotor_exact_raw_formula(self):
        s=replace(self.s,coefficients=self.a.vector((1,0,0)),denominator=1)
        t,w=rotor_forward(s,self.r,5)
        self.assertEqual(t.coefficients,self.a.vector((-7,-24,0)))
        self.assertEqual(t.denominator,25)
        self.assertEqual(rotor_inverse(t,w),s)

    def test_source_denominator_requires_witness(self):
        s=replace(self.s,coefficients=self.a.vector((1,0,0)),denominator=8)
        a,w=rotor_forward(s,self.r,5)
        b,v=rotor_forward(self.s,self.r,5)
        self.assertEqual(a,b)
        self.assertNotEqual(w.common_factor,v.common_factor)
        self.assertEqual(rotor_inverse(a,w),s)
        self.assertEqual(rotor_inverse(b,v),self.s)
        packet=seal_transfer(self.s,b,w)
        with self.assertRaises(Refusal):recover_sealed(packet)

    def test_boost(self):
        A=Algebra((1,-1,-1,-1));r=(5,0,0,3)+(0,)*12
        s=GeometricState(A.metric,A.vector((1,0,0,0)),1,1,'xyzt','u')
        t,w=rotor_forward(s,r,4)
        self.assertEqual(t.coefficients,A.vector((17,-15,0,0)))
        self.assertEqual(t.denominator,8)
        self.assertEqual(rotor_inverse(t,w),s)

    def test_refuse_metric_and_wrong_rotor(self):
        for sig in ((0,1),(True,1),(1,)*5,()):
            with self.assertRaises(Refusal):Algebra(sig)
        for r,d in ((self.r,4),(self.a.basis(2),1),(self.r,0)):
            with self.assertRaises(Refusal):rotor_forward(self.s,r,d)

    def test_metadata_and_int_only(self):
        for kw in ({'scale':0},{'denominator':0},{'frame':''},{'coefficients':(False,)*8},{'coefficients':(1.0,)*8}):
            with self.assertRaises(Refusal):replace(self.s,**kw)

    def test_density_adaptation_and_signed_integer(self):
        for coeff in ((0,1,0,0,0,0,0,-10**20),tuple(range(-4,4))):
            x=replace(self.s,coefficients=coeff,frame='α')
            a=encode_state(x);d=encode_state(x,adaptive=False)
            self.assertLessEqual(len(a),len(d));self.assertEqual(decode_state(a),x)
            self.assertEqual(decode_state(d,adaptive=False),x)

    def test_noncanonical_and_truncated_wire(self):
        b=encode_state(self.s)
        for bad in (b[:-1],b+b'\0',b[:4]+b'\x83\x00'+b[5:],b'BAD!'+b[4:]):
            with self.assertRaises(Refusal):decode_state(bad)

    def test_sealed_digest_and_metadata(self):
        t,w=rotor_forward(self.s,self.r,5)
        p=seal_transfer(self.s,t,w)
        self.assertEqual(recover_sealed(SealedTransfer.from_bytes(p.as_bytes())),self.s)
        for bad in (replace(p,payload=p.payload[:-1]),replace(p,source_sha256=b'x'*32),
                    seal_transfer(self.s,replace(t,frame='different'),w)):
            with self.assertRaises(Refusal):recover_sealed(bad)

    def test_legendre_and_singular_refusal(self):
        p,w=legendre_forward(((2,1),(1,3)),(3,4))
        self.assertEqual(p,(10,15));self.assertEqual(w.determinant,5)
        self.assertEqual(legendre_inverse(p,w),(3,4))
        for mass in (((1,1),(1,1)),((1,2),(1,1))):
            with self.assertRaises(Refusal):legendre_forward(mass,(3,4))
        with self.assertRaises(Refusal):legendre_inverse((1,1),w)

    def test_zero_boundary_routes(self):
        x=replace(self.s,coefficients=(0,)*8)
        self.assertEqual(decode_state(encode_state(x)),x)
        with self.assertRaisesRegex(Refusal,'ERR_ZERO_BOUNDARY'):
            rotor_forward(x,self.r,5)
        with self.assertRaisesRegex(Refusal,'ERR_ZERO_BOUNDARY'):
            legendre_forward(((1,0),(0,1)),(0,0))

    def test_sylvester_singular_and_nonsingular(self):
        for a in (((2,1),(3,4)),((1,2),(1,2)),((2,1,3),(4,5,6),(7,8,9))):
            self.assertEqual(sylvester_residual(a),0)

if __name__=='__main__':unittest.main()
