"""Minimal DESI DR2 BAO likelihood for the research engine.

Uses published mean values (diagonal covariance approximation).
Full covariance matrix can be loaded later from the public DESI release.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from . import r2
from .constants import RD_OBSERVED_MPC

# Published DESI DR2 means (selected tracers; diagonal errors from papers)
# Sources: DESI DR2 Results II (arXiv:2503.14738) and LyA companion.
DESI_DR2_POINTS = [
    # (z_eff, observable, mean, sigma)
    (0.295, "DV", 7.942, 0.075),
    (0.510, "DM", 13.588, 0.167),
    (0.510, "DH", 21.863, 0.425),
    (0.706, "DM", 17.351, 0.177),
    (0.706, "DH", 19.455, 0.330),
    (0.934, "DM", 21.576, 0.152),   # approximate from DR2 table
    (0.934, "DH", 17.641, 0.200),
    (1.321, "DM", 27.601, 0.318),
    (1.321, "DH", 13.243, 0.220),
    (1.484, "DM", 30.512, 0.760),
    (1.484, "DH", 12.817, 0.516),
    (2.330, "DM", 38.99, 0.53),
    (2.330, "DH", 8.632, 0.101),
]


def chi2_bao(f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 2.0,
             rd: float = RD_OBSERVED_MPC) -> dict[str, Any]:
    """Compute diagonal-approx chi^2 of R2 model against DESI DR2 BAO means."""
    chi2 = 0.0
    n = 0
    details = []
    for z, obs, mean, sigma in DESI_DR2_POINTS:
        pred = r2.ratios(z, rd=rd, model="r2", f_eta=f_eta, f_lambda=f_lambda, p=p)
        key = f"{obs}_over_rd"
        theory = pred[key]
        residual = (mean - theory) / sigma
        chi2 += residual ** 2
        n += 1
        details.append({"z": z, "obs": obs, "mean": mean, "theory": theory, "pull": residual})
    return {
        "chi2": float(chi2),
        "ndof": n,
        "chi2_per_dof": float(chi2 / n) if n else 0.0,
        "f_eta": f_eta,
        "f_lambda": f_lambda,
        "p": p,
        "points": details,
    }


def chi2_lcdm(rd: float = RD_OBSERVED_MPC) -> dict[str, Any]:
    """Reference LCDM chi^2 on the same points."""
    chi2 = 0.0
    n = 0
    for z, obs, mean, sigma in DESI_DR2_POINTS:
        pred = r2.ratios(z, rd=rd, model="lcdm")
        key = f"{obs}_over_rd"
        theory = pred[key]
        residual = (mean - theory) / sigma
        chi2 += residual ** 2
        n += 1
    return {"chi2": float(chi2), "ndof": n, "chi2_per_dof": float(chi2 / n) if n else 0.0}
