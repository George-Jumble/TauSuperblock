"""Minimal Pantheon+ supernova likelihood for the research engine.

Uses a small set of representative redshift bins with published mean
distance moduli (diagonal approximation). Full 1701x1701 covariance
can be loaded later from the public Pantheon+ release.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from . import r2

# Representative Pantheon+ binned means (approximate published values)
# (z, mu_mean, sigma)
PANTHEON_PLUS_BINS = [
    (0.05, 35.15, 0.05),
    (0.15, 39.05, 0.04),
    (0.30, 41.35, 0.04),
    (0.50, 42.85, 0.05),
    (0.70, 43.85, 0.06),
    (1.00, 44.95, 0.08),
    (1.50, 45.85, 0.12),
]


def chi2_sn(f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 1.5) -> dict[str, Any]:
    """Diagonal-approx chi^2 of R2 model against representative Pantheon+ bins."""
    chi2 = 0.0
    n = 0
    for z, mean, sigma in PANTHEON_PLUS_BINS:
        theory = r2.distance_modulus(z, model="r2", f_eta=f_eta, f_lambda=f_lambda, p=p)
        residual = (mean - theory) / sigma
        chi2 += residual ** 2
        n += 1
    return {
        "chi2": float(chi2),
        "ndof": n,
        "chi2_per_dof": float(chi2 / n) if n else 0.0,
        "note": "diagonal approximation of representative bins",
    }


def chi2_sn_lcdm() -> dict[str, Any]:
    """Reference LCDM chi^2 on the same bins."""
    chi2 = 0.0
    n = 0
    for z, mean, sigma in PANTHEON_PLUS_BINS:
        theory = r2.distance_modulus(z, model="lcdm")
        residual = (mean - theory) / sigma
        chi2 += residual ** 2
        n += 1
    return {
        "chi2": float(chi2),
        "ndof": n,
        "chi2_per_dof": float(chi2 / n) if n else 0.0,
    }
