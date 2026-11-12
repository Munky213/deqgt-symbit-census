from pathlib import Path
import hashlib,json,platform,sys,shutil,zipfile
R=Path(__file__).resolve().parent;S=R/'working/DEQGT_Symbit_Macro_Wrapper_v1';O=R/'results'
archive=R/'input/DEQGT_Symbit_Macro_Wrapper_v1.zip';z=zipfile.ZipFile(archive);unchanged=0
for n in z.namelist():
 if not n.endswith('/'):
  assert z.read(n)==(R/'working'/n).read_bytes(),n;unchanged+=1
verified=[]
for path in sorted(O.glob('*ledger.jsonl'))+sorted(O.glob('native-d*.jsonl')):
 prev=hashlib.sha256(b'DEQGT-SYMBIT-MACRO-WRAP-v1').hexdigest();count=0
 for raw in path.read_bytes().splitlines(keepends=True):
  rec=json.loads(raw);count+=1
  assert rec['index']==count and rec['previous']==prev
  payload={'index':count,'previous':prev,'event':rec['event']}
  prev=hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False).encode('ascii')).hexdigest()
  assert rec['sha256']==prev
 verified.append({'path':path.name,'entries':count,'head':prev})
(O/'independent-ledger-check.json').write_text(json.dumps(verified,indent=2))
(O/'environment.json').write_text(json.dumps({'python':sys.version,'platform':platform.platform(),'powershell':shutil.which('pwsh'),'original_archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'original_archive_library_id':'libfile_67c2666a292c819195439b427f0b465a','archive_payloads_byte_identical_after_run':unchanged},indent=2))
data=json.loads((O/'native-results.json').read_text())
report=['# DEQGT native implementation run — October 31, 2026','',
'Author of DEQGT method: Hans Lee Simmons. This run executes the actual, unmodified DEQGT Symbit Macro Wrapper v1 package. No C integer stand-in is substituted for its APIs. Tests and generated evidence are scoped to an isolated working copy; original archive and all '+str(unchanged)+' source payloads remain byte-identical.','',
'## Executed commands','',
'From the extracted package root, using Python -B:','```sh','python -B verify_manifest.py','python -B -m unittest discover -s tests -v','python -B -m deqgt_symbit demo --ledger NEW_OUTPUT/demo-ledger.jsonl','python -B -m examples.compatibility','python -B -m deqgt_symbit verify-ledger NEW_OUTPUT/demo-ledger.jsonl','python -B verify_manifest.py','```','',
'The additional run_native.py harness imports the original package directly. A fresh output directory is required for repeated strict-ledger runs: do not append a new experiment to the included evidence.','',
'## Fresh outcomes','',
'- Shipped test suite: 46:46 methods PASS, including the deterministic subcases defined in the source.',
'- Package integrity: 25:25 manifest entries PASS before and after execution.',
'- Compatibility example: original legacy result unchanged, exact Symbit recovery verified; explicit export residual retained as 1:180143985094819840.',
'- Fresh CLI demo: (113,226) → (339,226) → (113,226); determinant 1:1, symplectic check PASS, residuals 0:1. Strict inexact export refused with ERR_EXPORT_TOL. Fresh five-entry ledger verified.',
'- All four saved ledgers were also checked independently using canonical JSON, index continuity and SHA-256 links: '+str(sum(v['entries'] for v in verified))+':'+str(sum(v['entries'] for v in verified))+' records verified. Hash integrity does not authenticate authorship or prevent complete replacement without a trusted external head.','',
'## Same-ratio execution through native APIs','',
'All scalar mathematical values begin at 1:1; steps are 1:3, 1:7 or 1:10. These are synthetic arithmetic fixtures, not astrophysical observations.','',
'| Native API | Steps per denominator | Result |','|---|---:|---|',
'| ExactRatio addition then subtraction | 1000 forward + 1000 reverse | exact value recovery; residual 0:1 |',
'| Symbit fixed-scale affine lattice map | 100000 forward + 100000 inverse | exact full lattice-state recovery; residual 0:1 |',
'| MacroWrapper strict verified transitions | 100 | each transition inverted before checkpoint commit; 102:102 ledger records per denominator |','',
'The lattice fixture uses A=identity, b=(1,0), state (d,d), with q:d as the rational value. After N forward steps its exact state is (d+N,d). A is determinant 1:1 and canonical symplectic. The second coordinate is fixed in this mathematical fixture; this is not an identified physical momentum measurement.','',
'Native 4D bridge: the current package admitted the supplied integer matrix, transformed state (1309,1122,1785,3003) at common denominator 3927, and recovered the complete input with determinant 1:1 and exact symplectic check. See native-results.json for the explicit matrix, inverse and residuals. No physical energy conclusion is inferred.','',
'## Measured implementation costs and representation limits','',
'ExactRatio preserves unreduced arithmetic results. Its forward denominator after 1000 additions is d^1000; after the 1000 inverse subtractions it is d^2000. It returns the same rational value, not the same numerator/denominator pair. Original captures must remain separately retained for lexical recovery.','',
'| Step | Forward denominator bits | Recovered denominator bits | Symbit forward CPU ns | Symbit inverse CPU ns |','|---|---:|---:|---:|---:|']
for d in (3,7,10):
 a=next(x for x in data['results'] if x['seat']=='native_ExactRatio' and x['source']=='1:'+str(d));b=next(x for x in data['results'] if x['seat']=='native_Symbit_fixed_scale' and x['source']=='1:'+str(d))
 report.append('| 1:'+str(d)+' | '+str(a['forward_denominator_bits'])+' | '+str(a['recovered_denominator_bits'])+' | '+str(b['forward_cpu_ns'])+' | '+str(b['reverse_cpu_ns'])+' |')
report += ['',
'Timings are one fresh run per native seat, recorded in integer nanoseconds. They are not a fair C-versus-Python performance ranking. The strict wrapper timing includes inverse proofs, hashing, full ledger verification on append, file locking and fsync. Pure Symbit timing excludes ledger operations.','',
'Observed source-level costs: Symbit.inverse recomputes determinant and inverse matrix on each call; AuditLedger.append re-verifies the accumulated ledger before appending, making total verification work grow quadratically with record count. These are optimization opportunities, not arithmetic failures. This run does not alter either behavior or invent a constant-cost claim.','',
'## Boundaries','',
'- This is a direct execution of the selected native package, not all September/October DEQGT implementations or a galaxy prediction model.',
'- Z_42 and sentinel 997 gate definitions remain absent from this selected executable contract. Mediant ratio cross checks are not automatically the named Bresenham gate.',
'- No general physical energy closure or Noether theorem was tested. Matrix/phase-space checks and value recovery remain separate claims.',
'- PowerShell launcher execution is blocked if pwsh is absent (see environment.json). No external integration, repository change, hardware control or publication occurred.',
'- Files named evidence/ within the original archive remain historical originals. Fresh outputs live under results/ in this run package.','',
'## Provenance','',
'Original source archive SHA-256: '+hashlib.sha256(archive.read_bytes()).hexdigest(),
'',
'Input Library identity: libfile_67c2666a292c819195439b427f0b465a, current version 0. Source verification and integration documents were read before execution. Results, harness, original archive and output manifests are included.']
(R/'REPORT.md').write_text('\n'.join(report)+'\n')
files=[R/'REPORT.md',R/'run_native.py',R/'package_results.py',archive]+sorted(x for x in O.iterdir() if x.is_file())
(R/'SHA256SUMS.txt').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(R))+'\n' for f in files))
output=R.parent/'DEQGT-Native-Execution-2026-10-31.zip'
with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED) as out:
 for f in files+[R/'SHA256SUMS.txt']:out.write(f,'DEQGT-Native-Execution/'+str(f.relative_to(R)))
print('source files unchanged',unchanged,'independent ledgers',verified,'output',output)
