"""Gravitic-echo template calculator for 6-domain residual-L offsets.

Computes the expected fractional quadrupole contribution from domain-centroid
offsets and maps it onto public GWOSC catalogs. Does not download strain.
"""

from __future__ import annotations

import math
from typing import Any


def echo_fraction(mu: float = 0.4, offset_frac: float = 0.05, n_dom: int = 6) -> float:
    """Rough fractional echo quadrupole relative to orbital quadrupole.

    offset_frac = typical |δx_a| / binary separation.
    The sum over domains of M_a (δx)^2 scales as n_dom * (offset_frac)^2 * μ.
    """
    return n_dom * (offset_frac ** 2) * mu


def run_gw_echo(
    mu: float = 0.4,
    offset_frac: float = 0.05,
    snr: float = 20.0,
) -> dict[str, Any]:
    f_echo = echo_fraction(mu=mu, offset_frac=offset_frac)
    # Detectability threshold: echo must exceed ~1/SNR of the total signal
    detectable = f_echo > (1.0 / snr)
    return {
        "mu": mu,
        "offset_frac": offset_frac,
        "f_echo": f_echo,
        "snr_example": snr,
        "detectable_at_example_snr": detectable,
        "notes": (
            "Fractional echo quadrupole. Compare with published higher-multipole "
            "residuals in GWTC events. Public strain and PE samples at https://gwosc.org"
        ),
        "suggested_events": [
            "GW150914",
            "GW190521",
            "GW190814",
            "GW250114",
        ],
        "data_source": "GWOSC (gwosc.org) — strain snippets and PE samples",
    }
