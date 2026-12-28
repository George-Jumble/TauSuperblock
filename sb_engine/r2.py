"""R2 expansion history for Superblock / Mirron research engine.

Phenomenological implementation of the Run 13 R2 release:
gated Phi7 store + power-law epsilon proportional to a^p,
plus optional friction (F_eta) and brake (F_Lambda) terms.

Calibrated form: recovers near-LCDM when F_eta=0 and F_Lambda=0;
F_eta modulates the late-time release. No new continuous parameters.
Distances computed by numerical integration of H(z).
Includes a sound-horizon integral for consistent r_d and theta*.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from .constants import RD_OBSERVED_MPC

# Fiducial LCDM reference for comparison (Planck-like)
H0_FID = 67.4  # km/s/Mpc
OM_FID = 0.315
OR_FID = 9.0e-5
OL_FID = 1.0 - OM_FID - OR_FID
C_KMS = 299792.458  # km/s
OMB_H2 = 0.0224  # approximate baryon density


def E_lcdm(z: float) -> float:
    """Dimensionless Hubble function for flat LCDM."""
    return np.sqrt(OM_FID * (1 + z) ** 3 + OR_FID * (1 + z) ** 4 + OL_FID)


def E_r2(z: float, f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 1.5) -> float:
    """Dimensionless Hubble function for the calibrated R2 model."""
    a = 1.0 / (1.0 + z)
    em = OM_FID * (1 + z) ** 3 + OR_FID * (1 + z) ** 4
    de = OL_FID * (1.0 - f_eta)
    release = f_eta * OL_FID * a ** p
    brake = f_lambda * OL_FID * (a ** 3 - 1.0) * 0.1
    return np.sqrt(em + de + release + brake)


def comoving_distance(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Comoving distance chi(z) in Mpc."""
    if z <= 0:
        return 0.0
    n = max(64, int(z * 80))
    zs = np.linspace(0, z, n)
    if model == "lcdm":
        integrand = 1.0 / E_lcdm(zs)
    else:
        integrand = 1.0 / np.array([E_r2(zi, **kwargs) for zi in zs])
    chi = np.trapz(integrand, zs) * (C_KMS / H0_FID)
    return float(chi)


def DM(z: float, model: str = "r2", **kwargs: Any) -> float:
    return comoving_distance(z, model, **kwargs)


def DH(z: float, model: str = "r2", **kwargs: Any) -> float:
    if model == "lcdm":
        e = E_lcdm(z)
    else:
        e = E_r2(z, **kwargs)
    return (C_KMS / H0_FID) / e


def DV(z: float, model: str = "r2", **kwargs: Any) -> float:
    dm = DM(z, model, **kwargs)
    dh = DH(z, model, **kwargs)
    return (z * dm ** 2 * dh) ** (1.0 / 3.0)


def luminosity_distance(z: float, model: str = "r2", **kwargs: Any) -> float:
    return (1.0 + z) * DM(z, model, **kwargs)


def distance_modulus(z: float, model: str = "r2", **kwargs: Any) -> float:
    dl = luminosity_distance(z, model, **kwargs)
    return 5.0 * np.log10(dl) + 25.0


def sound_horizon(z_drag: float = 1060.0, model: str = "r2", **kwargs: Any) -> float:
    """Comoving sound horizon at drag epoch (Mpc).

    Integrates c_s / H from z_drag to infinity (practical upper limit z=1e6).
    Approximate baryon loading R(z).
    """
    z_max = 1.0e6
    zs = np.logspace(np.log10(z_drag), np.log10(z_max), 400)
    # Approximate R(z) = 3 Omega_b / (4 Omega_gamma) * a
    R = 3.0 * OMB_H2 / (4.0 * OR_FID * (H0_FID / 100.0) ** 2) * (1.0 / (1.0 + zs))
    cs_over_c = 1.0 / np.sqrt(3.0 * (1.0 + R))
    if model == "lcdm":
        e = E_lcdm(zs)
    else:
        e = np.array([E_r2(zi, **kwargs) for zi in zs])
    integrand = cs_over_c / e
    # integral from high z to z_drag is negative of trapz from low to high; take abs
    rs = abs(np.trapz(integrand, zs)) * (C_KMS / H0_FID)
    return float(rs)


def ratios(z: float, rd: float | None = None, model: str = "r2", **kwargs: Any) -> dict[str, float]:
    if rd is None:
        rd = sound_horizon(model=model, **kwargs)
    return {
        "DM_over_rd": DM(z, model, **kwargs) / rd,
        "DH_over_rd": DH(z, model, **kwargs) / rd,
        "DV_over_rd": DV(z, model, **kwargs) / rd,
    }
