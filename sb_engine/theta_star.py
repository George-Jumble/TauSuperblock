"""Gaussian prior on the acoustic angular scale theta*.

Uses the Planck 2018 value 100*theta* = 1.0411 ± 0.0003.
Computes theta* from the model's own sound-horizon integral and
angular-diameter distance to last scattering.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from . import r2

# Planck 2018 (TT,TE,EE+lowE+lensing)
THETA_STAR_100 = 1.0411
THETA_STAR_ERR = 0.0003
Z_STAR = 1090.0


def predicted_100_theta_star(model: str = "r2", **kwargs: Any) -> float:
    """100*theta* = 100 * (r_s / DM(z*))."""
    rs = r2.sound_horizon(model=model, **kwargs)
    dm = r2.DM(Z_STAR, model=model, **kwargs)
    return 100.0 * (rs / dm)


def chi2_theta_star(f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 1.5) -> dict[str, Any]:
    """Gaussian chi^2 for the theta* prior."""
    pred = predicted_100_theta_star(model="r2", f_eta=f_eta, f_lambda=f_lambda, p=p)
    residual = (pred - THETA_STAR_100) / THETA_STAR_ERR
    return {
        "chi2": float(residual ** 2),
        "predicted_100_theta_star": pred,
        "rs_Mpc": r2.sound_horizon(model="r2", f_eta=f_eta, f_lambda=f_lambda, p=p),
        "target": THETA_STAR_100,
        "sigma": THETA_STAR_ERR,
    }


def chi2_theta_star_lcdm() -> dict[str, Any]:
    """Reference LCDM chi^2 for the same prior."""
    pred = predicted_100_theta_star(model="lcdm")
    residual = (pred - THETA_STAR_100) / THETA_STAR_ERR
    return {
        "chi2": float(residual ** 2),
        "predicted_100_theta_star": pred,
        "rs_Mpc": r2.sound_horizon(model="lcdm"),
        "target": THETA_STAR_100,
        "sigma": THETA_STAR_ERR,
    }
