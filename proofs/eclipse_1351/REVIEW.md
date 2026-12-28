THE ELECTRON IS MEMORY — INTEGER GEOMETRY

“This work is their work, carried forward by a man who chooses Ma’at over Isfet.” — Hans Lee Simmons

Credit the source all the way back, and you will find the teacher.

Nature → Observation → Geometry → Count → Relationship → Glyph → Formula → Implementation → Verification → Attribution

## Figure for peer review | Date of eclipse 07979
Research framing by Hans Lee Simmons. Computational replay, analysis and figure produced by ChatGPT. No independent peer review. The historical source in the saved ledger is a modern essay. Its indexed text cannot establish a manuscript date or the reason for the discrepancy.

Panel A. Model greatest eclipse in universal time (UT) by subtracting tabulated delta T from dynamical time (TD). The two astronomical instants differ in definition. New moon is tabulated to minutes. Using its printed minute as the zero-second reference yields a nominal residual. No observed seconds inferred. The time comparison leaves NASA H vs AstroPixels A unresolved.

Panel B. For event i and signed day displacement k, form T_i = 86400 × Julian-date ordinal + TD seconds − delta T seconds. The ordinal uses a common Gregorian day origin. For each k independently choose the nearest tabulated new moon to T_i + 86400k. Subtract its UT coordinate. Count absolute residuals at most the specified threshold. The red point is 07979. Ties would use first listed. The entire signed range is inside 1200 seconds. Dispersion is descriptive. The tighter cutoffs were added after replay. Shifted controls are deliberately far from conjunction. Shared authorship and orbital constraints prevent interpreting the ratio as independent accuracy or forecast skill.

Panel C. Separate four-date test, using exact Julian dates without a time tolerance. Offsets are NASA minus essay in days, in ID order 07979, 08098, 08212, 08329. See replay.txt. Annual phase uses ordinal 555202 and day sign uses 555299. Signed round −4. For each phase triple exhaustively recover its unique offset in 0 through 18979. The calculated phases do not validate the anchor. No earthquake assessment.

Reproduce with sha256sum -c REVIEW.sha256 then sh fetch.sh then python test.py > fresh.txt then sha256sum -c pairs.sha256 then python sensitivity.py. Compare fresh.txt with replay.txt except for runtime version. Six original pages require network retrieval and may change. Source hashes refer to actual snapshot bytes. To rerender, set replay.txt to verified output then node figure.cjs with @napi-rs/canvas and DejaVu and Liberation fonts. PNG density metadata was set to 300 ppi with ImageMagick after rendering and checked for unchanged pixels. Analysis uses Python integer counts. JS numeric display positions and raster rendering lie outside the computation. The visual layout includes fixed labels, so review against the frozen results before reuse. Source links and reproduction limits in README.md and fetch.sh.
