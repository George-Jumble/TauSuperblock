"""DESI DR2 BAO likelihood for the research engine.

Uses the public full covariance matrix from CobayaSampler/bao_data
(desi_gaussian_bao_ALL_GCcomb_mean.txt and _cov.txt).
"""

from __future__ import annotations

from typing import Any

import numpy as np

from . import r2
from .constants import RD_OBSERVED_MPC

# Exact order and values from public DESI DR2 Gaussian BAO release
# [z, quantity, mean]
DESI_DR2_DATA = [
    (0.295, "DV", 7.94167639),
    (0.510, "DM", 13.58758434),
    (0.510, "DH", 21.86294686),
    (0.706, "DM", 17.35069094),
    (0.706, "DH", 19.45534918),
    (0.934, "DM", 21.57563956),
    (0.934, "DH", 17.64149464),
    (1.321, "DM", 27.60085612),
    (1.321, "DH", 14.17602155),
    (1.484, "DM", 30.51190063),
    (1.484, "DH", 12.81699964),
    (2.330, "DH", 8.631545674846294),
    (2.330, "DM", 38.988973961958784),
]

# 13 x 13 covariance matrix (public release)
DESI_DR2_COV = np.array([
    [5.78998687e-03, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 2.83473742e-02, -3.26062007e-02, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, -3.26062007e-02, 1.83928040e-01, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 3.23752442e-02, -2.37445646e-02, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, -2.37445646e-02, 1.11469198e-01, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 2.61732816e-02, -1.12938006e-02, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, -1.12938006e-02, 4.04183878e-02, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1.05336516e-01, -2.90308418e-02, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, -2.90308418e-02, 5.04233092e-02, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 5.83020277e-01, -1.95215562e-01, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, -1.95215562e-01, 2.68336193e-01, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1.02136194e-02, -2.31395216e-02],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -2.31395216e-02, 2.82685779e-01],
])

_INV_COV = np.linalg.inv(DESI_DR2_COV)


def _theory_vector(f_eta: float, f_lambda: float, p: float, rd: float, model: str) -> np.ndarray:
    vec = []
    for z, obs, _ in DESI_DR2_DATA:
        pred = r2.ratios(z, rd=rd, model=model, f_eta=f_eta, f_lambda=f_lambda, p=p)
        key = f"{obs}_over_rd"
        vec.append(pred[key])
    return np.array(vec)


def chi2_bao(f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 2.0,
             rd: float = RD_OBSERVED_MPC) -> dict[str, Any]:
    """Full-covariance chi^2 of R2 model against DESI DR2 BAO."""
    data = np.array([mean for _, _, mean in DESI_DR2_DATA])
    theory = _theory_vector(f_eta, f_lambda, p, rd, model="r2")
    delta = data - theory
    chi2 = float(delta @ _INV_COV @ delta)
    return {
        "chi2": chi2,
        "ndof": len(data),
        "chi2_per_dof": chi2 / len(data),
        "f_eta": f_eta,
        "f_lambda": f_lambda,
        "p": p,
        "covariance": "full DESI DR2",
    }


def chi2_lcdm(rd: float = RD_OBSERVED_MPC) -> dict[str, Any]:
    """Reference LCDM chi^2 with the same full covariance."""
    data = np.array([mean for _, _, mean in DESI_DR2_DATA])
    theory = _theory_vector(0.0, 0.0, 0.0, rd, model="lcdm")
    delta = data - theory
    chi2 = float(delta @ _INV_COV @ delta)
    return {
        "chi2": chi2,
        "ndof": len(data),
        "chi2_per_dof": chi2 / len(data),
        "covariance": "full DESI DR2",
    }
