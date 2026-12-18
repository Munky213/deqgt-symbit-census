# DEQGT electron transfer benchmark

18 December 2026 · Research architecture by Hans Lee Simmons · Replay executed by Codex

The first specimen is a silicon storage node connected to a bit line by a pass transistor. Draw the charge boundary around the storage node and orient the pass channel from bit line to node. The word-line gate controls that channel. A separate sense transistor registers changes in node occupancy. The published Figure 1(d) trace was taken at room temperature with an Agilent 4156C. Its top-gate, word-line, bit-line and sensor drain biases were `2:1`, `−235:100`, `−1:1` and `1:10` V, respectively. [Nishiguchi et al.](https://doi.org/10.1063/5.0131808) · [Open data](https://doi.org/10.5281/zenodo.7431564)

## Fresh run on the archived open data

| Check | Input → operation → inverse | Result |
|---|---|---|
| Silicon measurement record | Original time and sensor-current tokens plus their literal scales and spelling → signed integer coefficient differences → subtract differences from the final coefficient, restore each recorded scale, and rebuild the file | **PASS `20000:20000` fields and `207514:207514` bytes.** Recorded time-grid check passed `10000:10000` samples at `64:100000` s per step. |
| Silicon detector state | Look for a lower-to-upper-to-lower current-band sequence, then check the same two crossing brackets at three band widths | **PASS `3:3` band widths** for the selected sequence. The raw current after the second crossing is `1500:10000000000000` A above its value before the first. Subtracting the sum of the retained raw deltas recovers `5192817:10000000000000` A exactly. |
| Ballistic electron energy calibration | Five published gate-voltage and relative-energy rows → compare adjacent values at their integer scales → reconstruct the literal file | **PASS `4:4` comparisons.** More negative gate voltage maps to larger relative energy on these rows. **PASS `10:10` fields and `272:272` bytes** on inverse recovery. |
| Physical closure | Requires an independent charge account across the same boundary and synchronized energy channels on the same run | **UNVERIFIED.** The silicon input supplies one occupancy-sensitive current trace. The ballistic input supplies a calibration from a different device. |

Sample indices start at 1 after the header. The two bands use the two most frequent recorded current values as centers, `5191317:10000000000000` and `5213817:10000000000000` A. The runner selects the earliest pair of identical transition brackets across half-widths `3000:10000000000000`, `4500:10000000000000` and `6000:10000000000000` A. Each plateau requires at least five consecutive in-band samples. These trace-derived settings locate a candidate return. The physical crossing time and missed-event rate depend on the detector response.

| Transition | Recorded sample bracket | Time bracket in seconds | Recorded sensor current in amperes |
|---|---|---|---|
| Rise | 6118–6119 | `491488:100000` → `491552:100000` | `5192817:10000000000000` → `5210817:10000000000000` |
| Return | 6242–6243 | `499424:100000` → `499488:100000` | `5215317:10000000000000` → `5194317:10000000000000` |

Freise et al. use a gate-controlled barrier to characterize energy and arrival-time distributions in a cryogenic GaAs/AlGaAs device. The calibration values retained here are the deposited relative-energy scale. Saira et al. derive heat from detected tunnelling events and a calibrated gate-energy model. Those results specify two ways to relate charge transfer to energy. An independent physical energy balance needs a receiver or bath energy readout on the same run as the charge observation. [Freise paper](https://doi.org/10.1103/PhysRevLett.124.127701) · [Open Freise data](https://doi.org/10.5281/zenodo.3693569) · [Open Saira manuscript](https://arxiv.org/abs/1206.7049)

## Next physical measurement

Keep one boundary and one clock. Start with a calibrated forward-and-return cycle at one temperature and one material composition. Keep separate records for what crossed the interface, which side received it, and what the receiving side did with the energy. The signed charge of each transferred electron is `−1:1` in elementary-charge units.

| Toolkit | What to record and verify |
|---|---|
| **Maxwell** | Independently read the charge inventory on each side or use a calibrated crossing counter plus a node inventory readout. Match the source loss to the receiver gain in each direction after accounting for other paths. Track field energy in the energy budget where it crosses or is stored. [OpenStax charge and fields](https://openstax.org/books/university-physics-volume-2/pages/16-1-maxwells-equations-and-electromagnetic-waves) · [OpenStax field energy](https://openstax.org/books/university-physics-volume-2/pages/16-3-energy-carried-by-electromagnetic-waves) |
| **Faraday** | Fix the loop and flux orientation. If a magnetic drive is present, record flux and the induced-voltage sign together. Run the drive with the transfer path blocked to measure pickup. Keep capacitive gate feedthrough as its own control. [OpenStax induction](https://openstax.org/books/university-physics-volume-2/pages/13-1-faradays-law) |
| **Tesla** | If using resonant or AC excitation, record the actual waveform, amplitude, frequency, phase reference, delivered work and synchronized sensor response. Compare matched drive-off or detuned runs. The reference run above is the published Figure 1(d) trace. The paper documents the resonant readout in a separate measurement. [Nishiguchi et al.](https://doi.org/10.1063/5.0131808) |
| **Energy transfer** | Give the carrier energy a declared reference and measurement method. Where independently resolved, record its energy at emission and reception, gate work, receiver storage change, heat to the bath and any emitted field energy. Assign each contribution to one boundary crossing or storage change. Keep unresolved channels in the result. |
| **Temperature and material** | Repeat at changed temperature with the same device and matched drive. Compare dopant species and concentrations at matched temperature using documented specimens and geometry. Label the measured sign or phase as sensor response, material polarization, RF phase relative to a clock, or carrier quantum phase from a phase-sensitive readout, as applicable. |
| **Integer encoding** | Keep specimen, geometry, crossing orientation, clock tick, sensor and drive records, numerator, denominator, scale, uncertainty and original file SHA-256. Reverse the signed-delta transformation and compare recovered bytes and source metadata. Retain the detector residual even when the classified band returns. |

For charge, compute `stored change − signed charge in + signed charge out`. For energy, compute `stored change − total energy in + total energy out`, with input work and exported energy entered once at the declared boundary. For each physical check, predeclare the resolution and tolerance, pass when the uncertainty interval includes zero at that resolution, fail when a sufficiently resolved interval excludes zero, and record **UNVERIFIED** when a channel or its calibration is missing. The software inverse uses exact byte equality. Across domains, reuse this record structure with each specimen’s own boundary, units and instrument model.

## Reproduction

Run the companion standard-library Python file with the existing audit archive. The first-party datasets were read from the preserved archive copies, checked against the audit manifest, and processed on Linux x86_64 with CPython 3.12.16. The audit uses integer arithmetic. Source scientific notation, literal denominator, field order and line endings survive the inverse. The digit strings preserve the published data values and their supplied precision. [DEQGT_Modular_Electron_Audit.zip](https://chatgpt.com/library?file_id=libfile_cd8059c744f8819196eeecb9760a9368&account_id=personal)

```sh
python3 -B DEQGT_Electron_Transfer_Audit.py DEQGT_Modular_Electron_Audit.zip
```

| Evidence | SHA-256 |
|---|---|
| `DEQGT_Modular_Electron_Audit.zip` | `8811cee341694dd3816212a45d03a6f0fe09e1f45cc0b91cf3769432f9e28c34` |
| `inputs/silicon-fig1d.txt` | `c14769794ebdfdb611eff317234db03b317c56b1bf9d500b016e7b510d4786e8` |
| `inputs/freise-energy-calibration.txt` | `a604d5f9176e43a1764e71ef1235d67cae7e8440fd29fccef0031e682d151289` |
| `DEQGT_Electron_Transfer_Audit.py` | `c59ab679b3c9b26f0394086daffa81b1c93a7c3cf7c66f6cd5652c8e76113170` |
