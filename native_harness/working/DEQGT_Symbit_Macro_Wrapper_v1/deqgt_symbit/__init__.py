"""DEQGT Symbit Macro Wrapper v1 — opt-in, integer-native audit prototype."""
from .errors import Refusal
from .exact import ExactRatio, Power10, Measurement, ScaledState, encode_scaled, mediant
from .symbit import Symbit, bareiss_det, unimodular_inverse, symplectic, canonical_omega
from .bridge import (Capture, Export, MacroWrapper, capture_any, capture_binary64,
                     capture_text, export_binary64, compatibility_observer)
from .ledger import AuditLedger, GENESIS
from .patterns import digital_root, lead_multiples, fibonacci_and_doubling

__all__ = ['Refusal', 'ExactRatio', 'Power10', 'Measurement', 'ScaledState',
           'encode_scaled', 'mediant', 'Symbit', 'bareiss_det', 'unimodular_inverse',
           'symplectic', 'canonical_omega', 'Capture', 'Export', 'MacroWrapper',
           'capture_any', 'capture_binary64', 'capture_text', 'export_binary64',
           'compatibility_observer', 'AuditLedger', 'GENESIS',
           'digital_root', 'lead_multiples', 'fibonacci_and_doubling']
