# Incremental application integration — opt-in macro wrap

**Phase 1 — Observe with no application changes:** Put the external function behind `compatibility_observer` for a controlled call site. Return type, original exception, return object and invocation count are unaffected. Inspect `audit_status()` independently; any failure means the result is **unaudited**, not verified.

**Phase 2 — Exact capture:** Capture integer, exact decimal text, or original binary64 **through its actual source door**. Do not parse text through a float first. Keep the raw text or original 64-bit hex and the exact pair together. Maintain a separate physical quantity/unit tag where appropriate.

**Phase 3 — Admit Symbit:** For application-owned integer lattice states, admit an explicit affine matrix with Bareiss determinant and, only when physically/mathematically meaningful, a symplectic phase-space seat. In 4D+, `det +1:1` is not sufficient. Boolean Toffoli/Fredkin reversible gates require a separate proof plane, not an arithmetic Jacobian claim.

**Phase 4 — Compute / inverse / verify:** Only commit a checkpoint after exact inverse equality and a successful SHA-256 ledger append. On refusal, preserve the last verified state and return a named error to the application-specific integration layer. An adapter must decide whether to stop its own operation or continue the unchanged legacy path.

**Phase 5 — Legacy export:** Refuse any nonzero representational residual by default. To preserve existing behavior, a caller may explicitly accept a booked residual, receiving a composite `Export` containing the legacy float, original pair, represented pair, exact residual, and bits. A bare float is not a verification artifact.

**Integration boundaries not implemented in this review package:** Intercepting arbitrary C libraries, G-code controllers, FANUC/Haas hardware, database triggers, kernel calls, PLC interlocks, automatic deployment, field telemetry, and safe transactional rollback of host side effects. Each requires a separate documented adapter and test fixture. No guarantee of zero downtime exists for an untested target system.
