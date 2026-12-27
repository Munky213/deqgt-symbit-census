import unittest
from deqgt_symbit.equation_kernel import *
from deqgt_symbit.errors import Refusal

class EquationTests(unittest.TestCase):
    def test_restore_and_balance(self):
        s=EquationState((-4,-5,7),(11,12,-9),17,2)
        t,w=restore(s);self.assertEqual(t.residual(),s.residual());self.assertEqual(undo(t,w),s)
        u=EquationState((9,3,8),(4,5,6),17,2)
        t,w=balance(u);self.assertEqual(t.residual(),u.residual());self.assertEqual(undo(t,w),u)
    def test_six_forms(self):
        forms=[((0,0,1),(0,2,0)),((0,0,1),(3,0,0)),((0,1,0),(3,0,0)),((0,10,1),(39,0,0)),((21,0,1),(0,10,0)),((4,3,0),(0,0,1))]
        for i,(a,b) in enumerate(forms,1):
            self.assertEqual(standard_form(EquationState(a,b)),i)
            self.assertEqual(standard_form(EquationState(b,a)),i)
    def test_square_39(self):
        s=EquationState((0,10,1),(39,0,0))
        t,w,x=complete_square(s)
        self.assertEqual((t.left,t.right,x),((25,10,1),(64,0,0),3))
        self.assertEqual(undo(t,w),s)
    def test_refusal(self):
        for s in (EquationState((0,10,1),(40,0,0)),EquationState((0,9,1),(39,0,0))):
            with self.assertRaises(Refusal):complete_square(s)
        with self.assertRaises(Refusal):balance(EquationState((-1,1,1),(1,1,1)))
        with self.assertRaises(Refusal):restore(EquationState((1,1,1),(1,1,1)))
