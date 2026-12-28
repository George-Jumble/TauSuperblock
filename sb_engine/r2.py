"""R2 expansion history for Superblock / Mirron research engine.

Phenomenological implementation of the Run 13 R2 release:
gated Phi7 store + power-law epsilon proportional to a^p,
plus optional friction (F_eta) and brake (F_Lambda) terms.

Calibrated form: recovers near-LCDM when F_eta=0 and F_Lambda=0;
F_eta modulates the late-time release. No new continuous parameters.
Distances and comoving sound horizons are computed by numerical
integration of H(z) using exact Planck 2018 photon/baryon densities
(no empirical fudge factor).
"""

from __future__ import annotations

from typing import Any

import numpy as np

from .constants import RD_OBSERVED_MPC

# NumPy 1.x / 2.x trapezoid compatibility
_trapz = getattr(np, "trapezoid", getattr(np, "trapz", None))

# Fiducial flat LCDM reference (Planck 2018 TT,TE,EE+lowE+lensing)
H0_FID = 67.36  # km/s/Mpc
OM_FID = 0.3153
OMB_H2 = 0.02237  # physical baryon density omega_b = Omega_b h^2
OMEGA_GAMMA_H2 = 2.469e-5  # physical photon density for T_CMB = 2.7255 K
N_EFF = 3.046  # standard effective neutrino species
OMEGA_R_H2 = OMEGA_GAMMA_H2 * (1.0 + 0.2271 * N_EFF)  # photons + massless neutrinos
OR_FID = OMEGA_R_H2 / (H0_FID / 100.0) ** 2
OL_FID = 1.0 - OM_FID - OR_FID
C_KMS = 299792.458  # km/s

# Standard Planck 2018 recombination and baryon-drag epochs
Z_DRAG = 1059.94
Z_STAR = 1089.92


def E_lcdm(z: float | np.ndarray) -> float | np.ndarray:
    """Dimensionless Hubble function for flat LCDM."""
    z_arr = np.asarray(z, dtype=float)
    return np.sqrt(OM_FID * (1.0 + z_arr) ** 3 + OR_FID * (1.0 + z_arr) ** 4 + OL_FID)


def E_r2(
    z: float | np.ndarray,
    f_eta: float = 0.26,
    f_lambda: float = 0.36,
    p: float = 1.5,
) -> float | np.ndarray:
    """Dimensionless Hubble function for the calibrated R2 model."""
    z_arr = np.asarray(z, dtype=float)
    a = 1.0 / (1.0 + z_arr)
    em = OM_FID * (1.0 + z_arr) ** 3 + OR_FID * (1.0 + z_arr) ** 4
    de = OL_FID * (1.0 - f_eta)
    release = f_eta * OL_FID * a ** p
    brake = f_lambda * OL_FID * (a ** 3 - 1.0) * 0.1
    return np.sqrt(em + de + release + brake)


def comoving_distance(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Comoving distance chi(z) in Mpc using a log-spaced grid in ln(1+z)."""
    if z <= 0:
        return 0.0
    n = max(512, int(np.log1p(z) * 400))
    zs = np.expm1(np.linspace(0.0, np.log1p(z), n))
    if model == "lcdm":
        integrand = 1.0 / E_lcdm(zs)
    else:
        integrand = 1.0 / E_r2(zs, **kwargs)
    chi = _trapz(integrand, zs) * (C_KMS / H0_FID)
    return float(chi)


def DM(z: float, model: str = "r2", **kwargs: Any) -> float:
    return comoving_distance(z, model, **kwargs)


def DH(z: float, model: str = "r2", **kwargs: Any) -> float:
    if model == "lcdm":
        e = float(E_lcdm(z))
    else:
        e = float(E_r2(z, **kwargs))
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


def sound_horizon(z_drag: float = Z_DRAG, model: str = "r2", **kwargs: Any) -> float:
    """Comoving sound horizon r_s(z_drag) in Mpc.

    Integrates c_s(z) / H(z) from z_drag to z_max using the exact
    baryon-to-photon ratio R(z) = 3 omega_b / (4 omega_gamma (1 + z)).
    Pass z_drag=Z_STAR (1089.92) for the CMB last-scattering horizon r_*.
    """
    z_max = 1.0e7
    zs = np.geomspace(z_drag, z_max, 2000)
    R = 3.0 * OMB_H2 / (4.0 * OMEGA_GAMMA_H2 * (1.0 + zs))
    cs_over_c = 1.0 / np.sqrt(3.0 * (1.0 + R))
    if model == "lcdm":
        e = E_lcdm(zs)
    else:
        e = E_r2(zs, **kwargs)
    integrand = cs_over_c / e
    rs = abs(_trapz(integrand, zs)) * (C_KMS / H0_FID)
    return float(rs)


def ratios(z: float, rd: float | None = None, model: str = "r2", **kwargs: Any) -> dict[str, float]:
    if rd is None:
        rd = sound_horizon(z_drag=Z_DRAG, model=model, **kwargs)
    return {
        "DM_over_rd": DM(z, model, **kwargs) / rd,
        "DH_over_rd": DH(z, model, **kwargs) / rd,
        "DV_over_rd": DV(z, model, **kwargs) / rd,
    }
