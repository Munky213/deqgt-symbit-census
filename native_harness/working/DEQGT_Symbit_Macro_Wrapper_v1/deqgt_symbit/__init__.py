"""DEQGT Symbit Macro Wrapper v1 — opt-in, integer-native audit prototype."""
from .errors import Refusal
from .epsilon import EpsilonAssessment, MachineEpsilonLedger
from .float_kernel import (FloatKernelResult, FloatModularKernel,
                           parse_transfer_json)
from .geometry import (ModularLookupTable, build_modular_lookup,
                       compose_symplectic, origami_shear, rubik_permutation)
from .guardrail import GuardedInteger, OverflowGuard
from .exact import (ExactRatio, Power10, Measurement, ScaledState,
                    ModularRatioState, encode_scaled, encode_modular_ratio,
                    mediant)
from .symbit import (Symbit, bareiss_det, unimodular_inverse, symplectic,
                     canonical_omega, minor_step_scale, matrix_mirror_fold,
                     census_verify)
from .bridge import (Capture, Export, MacroWrapper, capture_any, capture_binary64,
                     capture_text, export_binary64, compatibility_observer)
from .ledger import AuditLedger, GENESIS
from .patterns import digital_root, lead_multiples, fibonacci_and_doubling

__all__ = ['Refusal', 'EpsilonAssessment', 'MachineEpsilonLedger',
           'FloatKernelResult', 'FloatModularKernel',
           'parse_transfer_json',
           'ModularLookupTable', 'build_modular_lookup',
           'compose_symplectic', 'origami_shear', 'rubik_permutation',
           'GuardedInteger', 'OverflowGuard', 'ExactRatio',
           'Power10', 'Measurement', 'ScaledState', 'ModularRatioState',
           'encode_scaled', 'encode_modular_ratio', 'mediant',
           'Symbit', 'bareiss_det', 'unimodular_inverse',
           'symplectic', 'canonical_omega', 'minor_step_scale', 'matrix_mirror_fold',
           'census_verify',
           'Capture', 'Export', 'MacroWrapper',
           'capture_any', 'capture_binary64', 'capture_text', 'export_binary64',
           'compatibility_observer', 'AuditLedger', 'GENESIS',
           'digital_root', 'lead_multiples', 'fibonacci_and_doubling']
