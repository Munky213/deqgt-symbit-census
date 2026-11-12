from fractions import Fraction

# Printed inputs and outputs, staged as exact pairs.
eps = Fraction(2220446049250313, 10**31)
kappa = Fraction(50, 1)
lam = Fraction(9, 1)
r_star = Fraction(45, 10**7)
d_num = Fraction(707, 10**19)
d_thermo = Fraction(293, 10**19)

print("inputs: eps =", eps, "; kappa =", kappa, "; lambda_max =", lam)
print("outputs: r* =", r_star, "; delta_num =", d_num, "; delta_thermo =", d_thermo)
print()
print("direct ratios (what one output costs against one input):")
print("r* / eps =", r_star / eps)
print("delta_num / eps =", d_num / eps)
print("delta_thermo / eps =", d_thermo / eps)
print("delta_thermo / delta_num =", d_thermo / d_num)
print()
print("elementary product candidates:")
cands = {
    "eps * kappa": eps * kappa,
    "eps * lambda": eps * lam,
    "eps * kappa * lambda": eps * kappa * lam,
    "eps / kappa": eps / kappa,
    "eps / lambda": eps / lam,
    "eps^2 * kappa * lambda": eps * eps * kappa * lam,
}
for name, v in cands.items():
    hits = [out_name for out_name, out in
            (("r*", r_star), ("delta_num", d_num), ("delta_thermo", d_thermo))
            if v == out]
    print(f"{name} = {v} -> {'EQUALS ' + ', '.join(hits) if hits else 'equals no output'}")
print()
print("verdict: no elementary product or ratio of the printed inputs lands on")
print("any printed output, and the two near echoes on file (delta_num against")
print("eps near the reciprocal-pi seat; delta_thermo against delta_num near")
print("the sqrt(2) - 1 seat) are not equalities. The chain does not close")
print("uniquely: the three outputs stand ASSERTED - NO DERIVATION IN THE RECORD.")
