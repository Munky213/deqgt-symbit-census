# THE ELECTRON IS MEMORY — INTEGER GEOMETRY
## NIST/MTC machining provenance: one-feature read-only audit
**Research architect: Hans Lee Simmons, DEQGT/Symbit. Executing auditor: Polymath_student, 2026-12-28.** Observation → geometry → count → relationship → inverse → verification. Joseph Bell: observe, deduce, confirm; Noether: invariant and exact inverse; Archimedes: cylinder geometry; Hamilton and Lagrange: explicit state and transition; du Châtelet: physical work must be measured separately.

Primary source: T. D. Hedberg Jr., M. E. Sharp, T. M. M. Maw, M. M. Helu, M. M. Rahman, S. Jadhav, J. J. Whicker, and A. Barnard Feeney, [Defining requirements for integrating information between design, manufacturing, and inspection](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928791), sections 3–5. Original [NIST/MTC dataset DOI 10.18434/T4/1503154](https://doi.org/10.18434/T4/1503154). Original ZIP SHA-256 matched NIST: `6bc4693f4b072116329decb0d07ac126eaaac86aa7c09e1276942279fbdb567c`. No NIST endorsement implied. No private customer material or controller access.

### Executed evidence

- Incoming-inspection QIF: nominal characteristic 126, item 127 (RADIUS1), definition 125, connected to CYLINDER3 feature 123. Nominal radius 5:2 mm, lower 1123:500 mm, upper 1377:500 mm. 20:20 measured radii exceed that upper limit by 424:1 to 1003:2 micrometres. Linked diameters equal twice the recorded radius 20:20, residual 0:1; this is source consistency, not independent physical measurement. Result 1228 has no specimen serial and remains unassigned. Measurement uncertainty and approved physical decision rule are not supplied.
- 502036:502036 numeric source records independently reconstructed after persisted TSV readback (703 incoming QIF, 868 first-article QIF, 355892 NC tokens, 82 setup worksheet native XML numeric cells, 144491 telemetry). 263719:502036 carried a nonzero binary64 conversion residual. Recovery used stored bits plus signed exact residual, denominator and lexical shape; original literal was the checker, not the reconstruction oracle.
- 458141:458141 nonzero integer pairs passed published Symbit v1.0.0 shear J = ((1,1),(0,1)), determinant 1:1, JᵀΩJ = Ω and exact inverse residual 0:1. 43895 source-zero boundary records retained without operational admission; 4:4 deliberate altered-field controls refused. Row-chain SHA-256 `092d238670ec41e7375202a2699780b101dc44e1e0cd973ba9c8cfaaac45147c`.
- Incoming QIF 600 admissible numerical decisions matched their recorded status; 20 repeated negative perpendicularity tolerance entries were refused under a declared nonnegative-tolerance gate. FAIR 760:760 numerical decisions matched; its units are not stated, so no cross-file physical join is inferred.
- NC pairs 6:15 and 7:16 match 13924:13924 ordered noncomment, non-program-ID, non-line-label tokens each; original bytes differ, and external setup records give different short/long tool-length settings. The machine export does not establish actual stickout, path position or acoustic waveform. No production motion was simulated or commanded.
- PartData: 17 orphan values adjoining empty rows; 15:17 recovered the association from exact original raw adapter timestamp/channel/value and whitespace wrapping, preserving raw byte spans and source hashes. Two remain unresolved. Across all twenty corresponding MTConnect XML exports nine distinct empty tags appear in 96 copies; eight have no unique matching tag. Copies are not independent observations.
- Proposed one-export interval decision gate: all 20 historical records REVIEW pending uncertainty and approved policy; 8:8 synthetic boundary controls passed. No product-release decision or predictive safety performance asserted.

### Minimal source replay (historical known answer)

Download the original ZIP from the DOI landing page; this illustration verifies the radius relationship directly from the public source. The independently executed full audit is preserved in the author's sealed private replay (SHA-256 `ddf238b9ada6d4106f687e79125f9772d97e0b945c70cdc44f0fde4af2977a21`). The minimal illustration below is not the complete 502036-record audit.

```python
from fractions import Fraction
import hashlib, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
p=Path("mtc.zip")
assert hashlib.sha256(p.read_bytes()).hexdigest()=="6bc4693f4b072116329decb0d07ac126eaaac86aa7c09e1276942279fbdb567c"
with zipfile.ZipFile(p) as z:
    r=ET.fromstring(z.read("QIF-IncomingInspection/PlateResults_20_samples.QIF"))
ns={"q":"http://qifstandards.org/xsd/qif2"}
ids={e.attrib["id"]:e for e in r.iter() if "id" in e.attrib}
item=ids["127"]; feature=ids["123"]
assert item.findtext("q:FeatureItemIds/q:Id", namespaces=ns)=="123"
assert feature.findtext("q:FeatureName", namespaces=ns)=="CYLINDER3"
nom=Fraction(ids["126"].findtext("q:TargetValue", namespaces=ns))
hi=nom+Fraction(ids["125"].findtext("q:Tolerance/q:MaxValue", namespaces=ns))
assert nom==Fraction(5,2) and hi==Fraction(1377,500)
margins=[]
for a in r.findall(".//q:RadiusCharacteristicActual", ns):
    assert a.findtext("q:CharacteristicItemId", namespaces=ns)=="127"
    v=Fraction(a.findtext("q:Value", namespaces=ns))
    dia=ids[a.findtext("q:FeatureActualIds/q:Id", namespaces=ns)]
    assert dia.findtext("q:FeatureItemId", namespaces=ns)=="123"
    assert Fraction(dia.findtext("q:Diameter", namespaces=ns))==2*v
    assert a.findtext("q:Status/q:CharacteristicStatusEnum", namespaces=ns)=="FAIL"
    assert v>hi
    margins.append((v-hi)*1000)
assert len(margins)==20 and min(margins)==424 and max(margins)==Fraction(1003,2)
print("20:20 source-linked radius replay")
```

### Publication boundary

This dated exhibit appends an application result without editing the census, the JOSS claim, release tags, or earlier seals. It records a known-answer replay on historical measurements, not prospective warning performance, root cause, avoided harms or measured commercial savings. A fresh independently held-out export with timestamped calibrated inspection, uncertainty, explicit decision rule, actual setup, tool-path and acoustic/vibration witnesses is needed for that next measurement. All credits and original dataset terms remain with the source authors.
