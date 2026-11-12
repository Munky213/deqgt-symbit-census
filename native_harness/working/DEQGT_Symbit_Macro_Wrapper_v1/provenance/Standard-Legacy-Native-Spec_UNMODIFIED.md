# Standard–Legacy–Native Stability Architecture — the running version

The architecture, executing in this page with exact integer arithmetic. Legacy and standard systems stay operational; DEQGT wraps them with **exact capture, admitted reversible transforms, inverse reconstruction, and a hash-chained ledger**. Every bench result below is computed when you press its button — ratios carried as integer pairs, residuals booked, never rounded away — and the QC battery at the foot runs itself on load.

**LEGACY⟷MACRO BRIDGE⟷EXACT INTEGER / RATIO STATE⟷REVERSIBLE CORE⟷VERIFY**

constraints held at every seat: **ratio-first** + **integer-native** + **reversible** + **provenance-first**

**SEAT 1**

## The loop, run end to end

canonical pipeline · circle payload 355 : 113

One full pass of the operational order on the rational circle model: radius 113, diameter 226, circumference 710, transported by the shear A with det A = +1 : 1, inverted, verified, checkpointed, and taken to the export boundary. Watch the last seat: under the strict gate the export is **refused with its residual booked** — that refusal is the architecture working, not failing.

01**CAPTURE**

02**CANONICALIZE**

03**ADMIT**

04**TRANSFORM**

05**INVERSE**

06**VERIFY**

07**CHECKPOINT**

08**EXPORT**

**Run the loopAccept the booked residual & complete the export**

**Checkpoint on record:** none committed yet — the loop or a verified transform commits the first one.

**SEAT 2**

## Capture — two doors, two different numbers

inbound contract · ERR_DEN_ZERO · ERR_NONFINITE

The inbound boundary is a capture contract, not a conversion shortcut. Decimal **text** parses to the exact base-ten ratio it names. A **binary64** value is captured as the exact binary rational it actually holds. The two are different numbers, and the distance between them is booked, never silently absorbed.

**Door A — decimal text**

**Text bytes**

**Capture text**

**Door B — IEEE-754 binary64**

**Value (parsed as binary64)**

**Capture binary64**

**The accumulation trace — why the door matters**

Add one tenth to itself, count times. The legacy path accumulates in binary64 and drifts; the ratio path carries 1 : 10 exactly. Both results are computed exactly here — the float sum is read back as the precise binary rational it holds.

**Additions**

**Step (decimal text)**

**Run both paths**

**SEAT 3**

## Transform lab — the Symbit gate

F(z) = Az + b · A ∈ SL(n, ℤ) · DℤF = A

A Symbit is the smallest individually auditable reversible transition admitted by the core. Admission is gated: the determinant is computed by **Bareiss fraction-free elimination** and must be +1 : 1 (a mirror at −1 : 1 runs only with its sign named); a declared phase-space seat must additionally satisfy ATΩA = Ω. The candidate is then inverted exactly and the round trip must close at residual 0 : 1 before anything is committed.

**Phase shear — (q, p) seatCircle transport — 355 : 113Triangle transport — 3, 4, 5Mirror — det −1 : 1det 2 : 1 — refused4D trap — det +1, not symplectic4D symplectic block**

A — integer transition matrix (discrete Jacobian DℤF)

b — translation

z — state in ℤn

**Phase-space seat — require ATΩA = Ω**Admit det −1 : 1 with sign named (mirror seat)

**Admit, transform, invert, verify**

**SEAT 4**

## Bareiss bench — fraction-free, not division-free

exact-division gate · ERR_EXACT_DIV

Bareiss elimination keeps every intermediate an integer, but its recurrence divides by the previous pivot. The DEQGT gate makes that division **proved, checked, and ledgered**: numerator mod pivot must be exactly 0, or the computation halts by name. The preset is the geometry poster’s worked matrix.

A — 3 × 3 integer matrix

**Run Bareiss elimination**

1.

**SEAT 5**

## Ratio bench — equality by cross-multiplication

a : b = c : d ⟺ ad = bc · ERR_DEN_ZERO

A ratio is a relationship, not a decimal waiting to happen. Equality and order are decided on cross products of integers, so the denominators survive the test untouched.

**a**

**b**

**c**

**d**

**Test a : b = c : dOrder a : b against c : d**

**SEAT 6**

## The Boolean plane — kept on its own proof plane

logical reversibility ≠ SL(n, ℤ)

Toffoli (controlled-controlled-NOT) and Fredkin (controlled-SWAP) are reversible Boolean gates. They are **not** arithmetic Jacobians: read as 8 × 8 permutation matrices, each is a single transposition — and this bench computes that determinant with the same Bareiss engine, live, so the arithmetic itself refuses to let them borrow the lattice seat.

**Toffoli**Fredkin

**Input bits — tap to flip**

a**0**b**0**c — target**0**

**Output**

a**–**

b**–**

c — target**–**

**Apply gateCompute the permutation determinant**

**SEAT 7**

## Export boundary — a tuple, not a value

rexport booked · ERR_EXPORT_TOL

Nothing crosses back to the legacy world as a bare number. Export returns the legacy value, the exact value, and **rexport — what the crossing cost**. Under the strict gate (house default: booked-residue-or-refusal) any nonzero residual refuses the export; accepting the residual is a named act, recorded in the ledger. Note that 355 : 113 is the rational circle model — it is not relabelled π here.

**Numerator**

**Denominator**

Accept residual (τ override, named)**Export to binary64**

**SEAT 8**

## The refusal bench — failure is a named state

fail-closed · checkpoint never moves for an unverified candidate

Every gate in the failure contract, fired deliberately. Each produces its named error code, no arithmetic result, and a ledger entry — and the last verified checkpoint stays exactly where it was.

**ERR_DEN_ZERO — ratio 1 : 0ERR_NONFINITE — capture “Infinity”ERR_DET — admit det 2 : 1ERR_UNIT_MIX — metres + secondsERR_EXACT_DIV — corrupt a Bareiss seat**

**SEAT 9**

## Provenance ledger — append-only, hash-chained

Hk = SHA-256(Ek, Hk−1) · ERR_PROVENANCE

Every action on this page appends an event; nothing is rewritten in place. Genesis is H0 = SHA-256(“DEQGT-GENESIS-777”). The chain proves **content linkage, not authorship** — tamper with one historical byte and verification names the broken seat.

**Verify the chainTamper with a historical eventQuarantine & start a new ledger**

1. **#1VERIFYPASS**H bf0c58ab53…d4dd1a · prev 34eb0cfce3…1868cb

   verification battery at load · 25:25 PASS

**SEAT 10**

## At the prompt — PowerShell, and the admin question

answered plainly: no elevation, anywhere in this architecture

The question that came with the order — *“powershell admin and ?”* — gets its answer on the record: **no admin, for anything here.** This page is the running version and needs no shell at all. When you want the same engine at a prompt, PowerShell 7 hosts it natively — it carries arbitrary-precision integers and SHA-256 in the box — and every seat below lives inside your own user profile, so nothing ever asks to elevate.

1. check the hostpwsh --version — PowerShell 7 carries System.Numerics.BigInteger: integers that grow as needed, the exact-arithmetic seat. No install rights needed if it is already on the machine; a per-user install stays in the profile too.
2. exact integers[System.Numerics.BigInteger]::Parse("3602879701896397") — capture decimal *text* into BigInteger digits, exactly as Door A does. The one discipline: never route a value through [double] first, or you have captured the binary64 instead of the number.
3. genesis hash[Convert]::ToHexString([System.Security.Cryptography.SHA256]::HashData([System.Text.Encoding]::UTF8.GetBytes("DEQGT-GENESIS-777"))) — returns the same chain head this page opened with; compare it against Seat 9.
4. script policyIf a .ps1 is blocked, that is the machine’s execution policy talking, not the architecture. The fix is per-user and needs no elevation: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned — the CurrentUser scope writes to your profile only. Machine-scope changes are the ones that demand admin, and this work never needs one.
5. ledger seatPut the append-only ledger under the profile — Join-Path $HOME "deqgt-ledger" — a folder you own outright. Nothing in the pipeline writes to system paths, so nothing in the pipeline can ask for rights it does not need.

**Book this ruling in the ledger**

**QC**

## Verification battery & the fences

run in this page, on load

The console checks itself with the architecture’s own test matrix — captures, Bareiss determinants, round trips, symplectic seats, Boolean determinants — computed fresh in your browser.

BATTERY · **25 : 25** checks pass, computed in this page at load **ALL SEATS HOLD**

**Show every check**

- **PASS** text door: “0.1” captures as 1 : 10
- **PASS** binary64 door: 0.1 holds 3602879701896397 : 2^55
- **PASS** the doors differ by exactly 1 : 180143985094819840
- **PASS** accumulation: 1 × 10^3 additions drift by 99 : 70368744177664
- **PASS** ratio path: same count closes at residual 0 : 1
- **PASS** Bareiss: poster matrix det = 4 : 1
- **PASS** Bareiss: swap matrix det = −1 : 1, sign booked
- **PASS** Bareiss: singular matrix det = 0 : 1
- **PASS** circle transport: (113, 226, 710) → (339, 226, 710)
- **PASS** circle round trip closes at residual 0 : 1
- **PASS** triangle transport: (3, 4, 5) → (7, 4, 5), invariant judged on return
- **PASS** ratio gate: 710 : 226 = 355 : 113, cross products 80230 both ways
- **PASS** symplectic: 2D shear satisfies AᵀΩA = Ω
- **PASS** 4D trap: det +1 : 1 yet symplectic residual nonzero
- **PASS** 4D symplectic block passes both gates
- **PASS** Toffoli permutation determinant = −1 : 1 (its own plane)
- **PASS** Fredkin permutation determinant = −1 : 1 (its own plane)
- **PASS** Toffoli is self-inverse on all 8 states
- **PASS** refusal: denominator 0 throws ERR_DEN_ZERO
- **PASS** refusal: det 2 : 1 has no integer inverse, ERR_DET
- **PASS** refusal: Infinity throws ERR_NONFINITE at the door
- **PASS** export: 355 : 113 residual is nonzero (strict gate has something to refuse)
- **PASS** export: 1 : 2 crosses binary64 at residual 0 : 1
- **PASS** genesis: SHA-256(“DEQGT-GENESIS-777”) matches the sealed chain head
- **PASS** SHA-256 engine: “abc” test vector closes

**The separations — what this architecture refuses to conflate**

- **ratio ≠ decimal approximation** — 1 : 10 is not the binary64 that displays as one tenth
- **discrete transition matrix ≠ differentiable Jacobian** — DℤF for the lattice; ∂ẑ′ : ∂z only where a derivative exists
- **Boolean reversibility ≠ SL(n, ℤ)** — separate proof planes, separate determinants
- **det A = 1 ≠ symplectic** — necessary above two dimensions, never sufficient
- **fraction-free Bareiss ≠ division-free** — divisions are exact, gated, and booked
- **exact representation ≠ zero measurement uncertainty** — the record is exact about what was declared
- **SHA-256 integrity ≠ authenticated authorship** — the chain detects alteration; it does not sign
- **logical reversible circuit ≠ physically reversible hardware** — the gates here are logical primitives, computed in software

**Dress:** ratios print with denominators preserved in full. Standalone counts carry the (n, s) power-scale dress — trailing zeros booked as × 10s, never carried as unbooked bulk. No decimal notation appears in any computed output on this page; the only decimals present are the legacy inputs you type, staged verbatim at the capture door.

**Do not assume that information survived a boundary. Prove what entered, prove what changed, invert what changed, measure what did not return, and ledger the result before the next system is allowed to trust it.**

DEQGT Standard–Legacy–Native Stability Architecture · Hans Simmons · capture → exact encoding → DEQGT execution → dual audit → inverse reconstruction → legacy export. Wrap, don’t replace: the legacy system keeps operating while the boundary keeps the books.