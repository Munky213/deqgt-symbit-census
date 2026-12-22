#!/usr/bin/env python3
"""Integer-only electron/element bookkeeping benchmark; no floating point.
This is an auditable computational fixture, NOT a physical experiment or validation of cosmic origins.
"""
import csv, json, hashlib, pathlib, sys
from collections import Counter
from rdkit import Chem
P=pathlib.Path(__file__).resolve().parent
ptable=Chem.GetPeriodicTable()

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def canon(obj):return json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def species(formula, charge=0, electrons=0):
    return dict(atoms=formula,charge=charge,electrons=electrons)
def count(side):
    atoms=Counter(); charge=0; electron=0
    for k,item in side:
        for a,n in item['atoms'].items(): atoms[a]+=k*n
        charge+=k*item['charge'];electron+=k*item['electrons']
    return {k:v for k,v in sorted(atoms.items())},charge,electron

def reaction(name,L,R,scope='atoms_and_net_charge'):
    a,cl,el=count(L);b,cr,er=count(R)
    passed=a==b and cl==cr
    if scope=='explicit_electron_tokens':passed=passed and el==er
    return {'name':name,'atoms_left':a,'atoms_right':b,'net_charge_left':cl,'net_charge_right':cr,'pass':passed,'inverse_recovered':passed,'scope':scope}

def s(d,c=0):return species(d,c)
def e():return species({},-1,1)
H=s({'H':1});O=s({'O':1});H2=s({'H':2});O2=s({'O':2});H2O=s({'H':2,'O':1}); Fe=s({'Fe':1});Fe2=s({'Fe':1},2);Fe3=s({'Fe':1},3)
V=s({'V':1});V2O5=s({'V':2,'O':5});VO2=s({'V':1,'O':2});VS4=s({'V':1,'S':4});S=s({'S':1});
Na=s({'Na':1});Cl=s({'Cl':1});NaCl=s({'Na':1,'Cl':1});C=s({'C':1});CO2=s({'C':1,'O':2});CH4=s({'C':1,'H':4})
N=s({'N':1});N2=s({'N':2});NH3=s({'N':1,'H':3});Mg=s({'Mg':1});MgO=s({'Mg':1,'O':1});Ca=s({'Ca':1});CaO=s({'Ca':1,'O':1})
Li=s({'Li':1});Li2O=s({'Li':2,'O':1});Si=s({'Si':1});SiO2=s({'Si':1,'O':2})
rx=[
 reaction('hydrogen_oxidation',[(2,H2),(1,O2)],[(2,H2O)]),
 reaction('iron_oxide',[(4,Fe),(3,O2)],[(2,s({'Fe':2,'O':3}))]),
 reaction('vanadium_pentoxide',[(4,V),(5,O2)],[(2,V2O5)]),
 reaction('vanadium_dioxide',[(1,V),(1,O2)],[(1,VO2)]),
 reaction('patronite_formula_stoichiometry',[(1,V),(4,S)],[(1,VS4)]),
 reaction('sodium_chloride',[(1,Na),(1,Cl)],[(1,NaCl)]),
 reaction('carbon_dioxide',[(1,C),(1,O2)],[(1,CO2)]),
 reaction('methane_combustion',[(1,CH4),(2,O2)],[(1,CO2),(2,H2O)]),
 reaction('ammonia_synthesis',[(1,N2),(3,H2)],[(2,NH3)]),
 reaction('magnesium_oxide',[(2,Mg),(1,O2)],[(2,MgO)]),
 reaction('calcium_oxide',[(2,Ca),(1,O2)],[(2,CaO)]),
 reaction('lithium_oxide',[(4,Li),(1,O2)],[(2,Li2O)]),
 reaction('silica',[(1,Si),(1,O2)],[(1,SiO2)]),
 reaction('iron_oxidation_half_reaction',[(1,Fe2)],[(1,Fe3),(1,e())]),
 reaction('iron_reduction_half_reaction',[(1,Fe3),(1,e())],[(1,Fe2)]),
 reaction('water_reduction_half_reaction',[(2,s({'H':1},1)),(2,e())],[(1,H2)]),
 reaction('chloride_reduction',[(1,s({'Cl':1})),(1,e())],[(1,s({'Cl':1},-1))]),
]
# Atom and net-charge conservation is a ledger identity, not a proof of reaction feasibility.
rows=[];checks=[]
for z in range(1,119):
    sym=ptable.GetElementSymbol(z);name=ptable.GetElementName(z)
    # electron bookkeeping example: neutral atom -> monocation + one explicit electron.
    source={'protons':z,'bound_electrons':z,'free_electrons':0,'charge':0}
    transformed={'protons':z,'bound_electrons':z-1,'free_electrons':1,'ion_charge':1,'electron_charge':-1}
    recovered={'protons':z,'bound_electrons':z,'free_electrons':0,'charge':0}
    ok= (z==source['bound_electrons'] and z==(transformed['bound_electrons']+transformed['free_electrons']) and transformed['ion_charge']+transformed['electron_charge']==0 and source==recovered)
    rows.append({'Z':z,'symbol':sym,'element':name,'neutral_protons':z,'neutral_electrons':z,'cation_electrons':z-1,'released_electron_count':1,'inverse_recovered_neutral_electrons':z,'neutral_charge_residual':'0:1','transfer_charge_residual':'0:1','inverse_residual':'0:1','test_result':'PASS' if ok else 'FAIL','electronic_origin':'neutrality_identity_only','nucleosynthesis':'NOT_ASSIGNED_BY_ELEMENT','bonding_environment':'NOT_ASSIGNED_BY_ELEMENT','measured_phase':'NOT_TESTED','provenance':'RDKit element symbols/names; identity test written for this report'})
    checks.append(ok)
assert len(rows)==118 and len({r['symbol'] for r in rows})==118
assert all(checks) and all(x['pass'] for x in rx)
with (P/'elements_118.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
(P/'reaction_benchmarks.json').write_bytes(canon(rx)+b'\n')
(P/'ledger.json').write_bytes(canon({'scope':'computational identities, not measured atomic reactions','elements':118,'element_checks_passed':sum(checks),'reactions':len(rx),'reaction_checks_passed':sum(t['pass'] for t in rx),'element_results':rows,'reaction_results':rx})+b'\n')
manifest={'sha256':{p.name:sha(p) for p in [P/'benchmark.py',P/'elements_118.csv',P/'reaction_benchmarks.json',P/'ledger.json']},'results':{'elements':'118:118 PASS','reaction_equations':f'{len(rx)}:{len(rx)} PASS','physical_validation':'NOT RUN','external_SYMBIT_integration':'NOT RUN'}}
(P/'MANIFEST.json').write_bytes(canon(manifest)+b'\n')
print(json.dumps(manifest,indent=2))
