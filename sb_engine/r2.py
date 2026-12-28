"""R2 expansion history for Superblock / Mirron research engine.

Phenomenological implementation of the Run 13 R2 release:
gated Phi7 store + power-law epsilon proportional to a^p,
plus optional friction (F_eta) and brake (F_Lambda) terms.

Calibrated form: recovers near-LCDM when F_eta=0 and F_Lambda=0;
F_eta modulates the late-time release. No new continuous parameters.
Distances computed by numerical integration of H(z).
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


def E_lcdm(z: float) -> float:
    """Dimensionless Hubble function for flat LCDM."""
    return np.sqrt(OM_FID * (1 + z) ** 3 + OR_FID * (1 + z) ** 4 + OL_FID)


def E_r2(z: float, f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 1.5) -> float:
    """Dimensionless Hubble function for the calibrated R2 model.

    Late-time DE is a constant term reduced by the friction fraction F_eta,
    plus a mild power-law release and a small brake contribution.
    When f_eta=0 and f_lambda=0 the function is close to LCDM.
    """
    a = 1.0 / (1.0 + z)
    em = OM_FID * (1 + z) ** 3 + OR_FID * (1 + z) ** 4
    # Base DE close to cosmological constant, reduced by friction
    de = OL_FID * (1.0 - f_eta)
    # Mild power-law release from the gated store
    release = f_eta * OL_FID * a ** p
    # Brake term from envelope-orbit budget
    brake = f_lambda * OL_FID * (a ** 3 - 1.0) * 0.1  # small correction
    return np.sqrt(em + de + release + brake)


def comoving_distance(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Comoving distance chi(z) in Mpc (c/H0 units integrated)."""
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
    """Transverse comoving distance (flat)."""
    return comoving_distance(z, model, **kwargs)


def DH(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Hubble distance c/H(z) in Mpc."""
    if model == "lcdm":
        e = E_lcdm(z)
    else:
        e = E_r2(z, **kwargs)
    return (C_KMS / H0_FID) / e


def DV(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Isotropic volume distance."""
    dm = DM(z, model, **kwargs)
    dh = DH(z, model, **kwargs)
    return (z * dm ** 2 * dh) ** (1.0 / 3.0)


def luminosity_distance(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Luminosity distance in Mpc (flat)."""
    return (1.0 + z) * DM(z, model, **kwargs)


def distance_modulus(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Distance modulus mu(z)."""
    dl = luminosity_distance(z, model, **kwargs)
    return 5.0 * np.log10(dl) + 25.0


def ratios(z: float, rd: float = RD_OBSERVED_MPC, model: str = "r2", **kwargs: Any) -> dict[str, float]:
    """Return DM/rd, DH/rd, DV/rd."""
    return {
        "DM_over_rd": DM(z, model, **kwargs) / rd,
        "DH_over_rd": DH(z, model, **kwargs) / rd,
        "DV_over_rd": DV(z, model, **kwargs) / rd,
    }
