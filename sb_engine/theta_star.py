"""Gaussian prior on the acoustic angular scale theta*.

Uses the Planck 2018 value 100*theta* = 1.04110 ± 0.00031.
Computes theta* = r_s(z*) / DM(z*) from the model's own sound-horizon
integral at last scattering (z* = 1089.92) and comoving angular-diameter
distance to last scattering.
"""

from __future__ import annotations

from typing import Any

from . import r2

# Planck 2018 (TT,TE,EE+lowE+lensing)
THETA_STAR_100 = 1.04110
THETA_STAR_ERR = 0.00031
Z_STAR = r2.Z_STAR


def predicted_100_theta_star(model: str = "r2", **kwargs: Any) -> float:
    """100*theta* = 100 * (r_s(z*) / DM(z*))."""
    rs = r2.sound_horizon(z_drag=Z_STAR, model=model, **kwargs)
    dm = r2.DM(Z_STAR, model=model, **kwargs)
    return 100.0 * (rs / dm)


def chi2_theta_star(f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 1.5) -> dict[str, Any]:
    """Gaussian chi^2 for the theta* prior."""
    rs = r2.sound_horizon(z_drag=Z_STAR, model="r2", f_eta=f_eta, f_lambda=f_lambda, p=p)
    dm = r2.DM(Z_STAR, model="r2", f_eta=f_eta, f_lambda=f_lambda, p=p)
    pred = 100.0 * (rs / dm)
    residual = (pred - THETA_STAR_100) / THETA_STAR_ERR
    return {
        "chi2": float(residual ** 2),
        "predicted_100_theta_star": pred,
        "rs_Mpc": rs,
        "dm_Mpc": dm,
        "target": THETA_STAR_100,
        "sigma": THETA_STAR_ERR,
    }


def chi2_theta_star_lcdm() -> dict[str, Any]:
    """Reference LCDM chi^2 for the same prior."""
    rs = r2.sound_horizon(z_drag=Z_STAR, model="lcdm")
    dm = r2.DM(Z_STAR, model="lcdm")
    pred = 100.0 * (rs / dm)
    residual = (pred - THETA_STAR_100) / THETA_STAR_ERR
    return {
        "chi2": float(residual ** 2),
        "predicted_100_theta_star": pred,
        "rs_Mpc": rs,
        "dm_Mpc": dm,
        "target": THETA_STAR_100,
        "sigma": THETA_STAR_ERR,
    }
