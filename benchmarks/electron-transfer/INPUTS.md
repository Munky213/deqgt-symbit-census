# Inputs for the electron-transfer audit — sources, digests, fetch route

The runner `DEQGT_Electron_Transfer_Audit.py` (SHA-256
c59ab679b3c9b26f0394086daffa81b1c93a7c3cf7c66f6cd5652c8e76113170)
reads one archive, `DEQGT_Modular_Electron_Audit.zip`, carrying
two inputs at fixed paths. The runner pins each input's SHA-256
and refuses a mismatch; the archive's container bytes are not
gated by the runner.

| Archive path | Published source | SHA-256 (the runner's pinned digest) |
|---|---|---|
| `inputs/silicon-fig1d.txt` | Nishiguchi et al., open data, Zenodo 10.5281/zenodo.7431564, file `Fig1d.txt` (207514:1 bytes) | c14769794ebdfdb611eff317234db03b317c56b1bf9d500b016e7b510d4786e8 |
| `inputs/freise-energy-calibration.txt` | Freise et al., open data, Zenodo 10.5281/zenodo.3693569, file `Fig3_EnergyScale.txt` (272:1 bytes) | a604d5f9176e43a1764e71ef1235d67cae7e8440fd29fccef0031e682d151289 |

Fetch route (run at the desk, 2026-12-18, and reproduced by
the absorption audit):

```sh
curl -sL "https://zenodo.org/api/records/7431564/files/Fig1d.txt/content" -o inputs/silicon-fig1d.txt
curl -sL "https://zenodo.org/api/records/3693569/files/Fig3_EnergyScale.txt/content" -o inputs/freise-energy-calibration.txt
sha256sum inputs/silicon-fig1d.txt inputs/freise-energy-calibration.txt   # must match the table above
python3 -c "from zipfile import ZipFile; z=ZipFile('DEQGT_Modular_Electron_Audit.zip','w'); z.write('inputs/silicon-fig1d.txt'); z.write('inputs/freise-energy-calibration.txt'); z.close()"
python3 -B DEQGT_Electron_Transfer_Audit.py DEQGT_Modular_Electron_Audit.zip
```

Custody note: the original archive as distributed in the
session (stated SHA-256
8811cee341694dd3816212a45d03a6f0fe09e1f45cc0b91cf3769432f9e28c34)
is NOT FOUND in desk custody; the container built by the route
above carries the two published inputs byte-identical at the
runner's pinned digests, and the runner's verdicts on those
inputs are the executed seats. The benchmark MD's own evidence
table (the archive and input digests) stands in
`DEQGT_Electron_Transfer_Benchmark.md` beside this file.
