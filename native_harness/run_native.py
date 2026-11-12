"""Run unmodified DEQGT package APIs; outputs outside original project."""
from pathlib import Path
import sys,json,time,hashlib,platform
ROOT=Path(__file__).resolve().parent
SRC=ROOT/'working/DEQGT_Symbit_Macro_Wrapper_v1'
sys.path.insert(0,str(SRC))
from deqgt_symbit import ExactRatio,Symbit,MacroWrapper,AuditLedger
OUT=ROOT/'results'
results=[]
for d in (3,7,10):
 # Unmodified exact-ratio arithmetic. Explicitly retain denominator growth.
 x=ExactRatio(1,1);step=ExactRatio(1,d);n=1000
 start=time.process_time_ns()
 for _ in range(n):x=x+step
 forward_ns=time.process_time_ns()-start
 forward=x;assert x==ExactRatio(d+n,d)
 start=time.process_time_ns()
 for _ in range(n):x=x-step
 reverse_ns=time.process_time_ns()-start
 assert x==ExactRatio(1,1)
 results.append({'seat':'native_ExactRatio','steps_each_direction':n,'source':'1:'+str(d),'initial':'1:1','expected':str(ExactRatio(d+n,d)), 'forward_pair':str(forward),'recovered_pair':str(x),'value_residual':'0:1','raw_pair_identity':x.as_dict()==ExactRatio(1,1).as_dict(),'forward_denominator_bits':forward.denominator.bit_length(),'recovered_denominator_bits':x.denominator.bit_length(),'forward_cpu_ns':forward_ns,'reverse_cpu_ns':reverse_ns,'representation_note':'unreduced pairs grow; equality is integer cross-product value equality; original input retained separately'})
 # Same rational accumulation expressed as an admitted affine lattice map.
 # q:d is the value; second coordinate d stays fixed. This is a mathematical fixture.
 n=100000;sym=Symbit(((1,0),(0,1)),(1,0),require_symplectic=True);state=(d,d)
 start=time.process_time_ns()
 for _ in range(n):state=sym.forward(state)
 forward_ns=time.process_time_ns()-start
 forward=state;assert forward==(d+n,d)
 start=time.process_time_ns()
 for _ in range(n):state=sym.inverse(state)
 reverse_ns=time.process_time_ns()-start
 assert state==(d,d)
 results.append({'seat':'native_Symbit_fixed_scale','steps_each_direction':n,'initial':list(map(str,(d,d))),'source':'1:'+str(d),'operation':'identity linear part plus bias (1,0); interpret q:d','forward':list(map(str,forward)),'recovered':list(map(str,state)),'determinant':'1:1','symplectic':True,'value_residual':'0:1','state_residual':['0:1','0:1'],'forward_cpu_ns':forward_ns,'reverse_cpu_ns':reverse_ns})
 # Strict API path including inverse verification and durable append at each transition.
 ledger=AuditLedger(OUT/('native-d'+str(d)+'.jsonl'));macro=MacroWrapper(ledger)
 capture=macro.capture('1:'+str(d));s=macro.admit(((1,0),(0,1)),(1,0),require_symplectic=True)
 state=(d,d);n=100;start=time.process_time_ns();wall=time.monotonic_ns()
 for _ in range(n):
  proof=macro.transition(state,s)
  assert proof['recovered']==list(map(str,state))
  state=tuple(map(int,proof['transformed']))
 elapsed=time.process_time_ns()-start;wall=time.monotonic_ns()-wall
 verification=ledger.verify();assert state==(d+n,d) and macro.checkpoint==state and verification['ok']
 results.append({'seat':'native_MacroWrapper_verified','transitions':n,'source_capture':capture.as_dict(),'final_state':list(map(str,state)),'last_proof':proof,'ledger':verification,'cpu_ns':elapsed,'wall_ns':wall,'scope':'every transition independently inverted, verified and logged; not just a loop timing'})
 print('completed native denominator',d,flush=True)
# Explicit 4D bridge seat through the current package, not an imported substitute.
M=((1,0,1,0),(0,1,0,2),(-1,0,0,0),(0,-1,0,-1))
sym=Symbit(M,(0,0,0,0),require_symplectic=True)
state=(1309,1122,1785,3003);proof=sym.verify(state)
assert proof['recovered']==list(map(str,state))
results.append({'seat':'native_4D_bridge','common_denominator':'3927','proof':proof,'scope':'matrix/roundtrip checks; no physical energy claim'})
(OUT/'native-results.json').write_text(json.dumps({'python':sys.version,'platform':platform.platform(),'results':results},indent=2))
print('complete',len(results),'native result records',flush=True)
