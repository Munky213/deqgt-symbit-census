#!/bin/sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=native_harness/working/DEQGT_Symbit_Macro_Wrapper_v1
u=kernel_updates/2026-12-27
sha256sum -c "$u/review/SHA256SUMS"
python -m unittest discover -s "$PYTHONPATH/tests"
python -m unittest discover -s finite_assistant
python -m unittest discover -s "$u"
python -O -m unittest discover -s "$u"
python proofs/run_all_proofs.py
out=$(mktemp -d)
echo "Evidence directory $out"
python -O "$u/benchmark.py" --out "$out" --flint
python -O "$u/replay_saved.py" "$out"
python -O "$u/energy_check.py" "$out"
python -O "$u/equation_benchmark.py" "$out"
manifest=$PWD/$u/review/GENERATED.sha256
(cd "$out" && sha256sum -c "$manifest")
