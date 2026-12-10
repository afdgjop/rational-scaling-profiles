# Verification record

## Analytic proof

The README contains conventional proofs of the stated results. No complete formalization of the main theorem has been compiled.

## Numerical and symbolic checks

Recorded output of verify.py (absolute sine specialization):

    Symbolic identities: PASS
    Closed-form average: 3960 checks PASS
    Scaling bound: 252 checks PASS; maximum error/bound = 0.04502878

The finite test set uses floating-point arithmetic. The symbolic checks validate two identities, not the full proof.

## Exact algebra

Recorded output with Z3 4.13.3.0:

    Solver results: unsat unsat unsat

The SMT-LIB file tests negations of three elementary real-algebra sublemmas. It does not encode the integration or convergence steps.

## Lean

Recorded successful compilation of BlockArithmetic.lean on Windows, Lean 4.19.0 (commit 6caaee842e94):

    'block_remainder' depends on axioms: [propext, Quot.sound]
    'block_end_distance' depends on axioms: [propext, Quot.sound]
    Lean exit: 0

Neither lemma uses sorryAx. These are two supporting natural-number block arithmetic facts only. Mathlib installation did not complete; the full analytic theorem is not machine-certified. No independent peer review has occurred.
