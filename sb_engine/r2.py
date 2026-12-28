"""R2 expansion history for Superblock / Mirron research engine.

Phenomenological implementation of the Run 13 R2 release:
gated Phi7 store + power-law epsilon proportional to a^p,
plus optional friction (F_eta) and brake (F_Lambda) terms.

No new continuous parameters beyond those already named in the corpus.
Distances are computed by numerical integration of H(z).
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


def E_r2(z: float, f_eta: float = 0.26, f_lambda: float = 0.36, p: float = 2.0) -> float:
    """Dimensionless Hubble function for the R2 model.

    The late-time dark-energy term is modulated by the friction and brake
    fractions. This is a phenomenological transcription of the gated Phi7
    store + epsilon ~ a^p description; it is not a derivation.
    """
    a = 1.0 / (1.0 + z)
    # Base matter + radiation
    em = OM_FID * (1 + z) ** 3 + OR_FID * (1 + z) ** 4
    # DE contribution reduced by friction and scaled by power-law release
    de_base = OL_FID * (1.0 - f_eta) * a ** p
    # Direct brake term (envelope-orbit budget)
    brake = f_lambda * OL_FID * a ** 3
    return np.sqrt(em + de_base + brake)


def comoving_distance(z: float, model: str = "r2", **kwargs: Any) -> float:
    """Comoving distance chi(z) in Mpc (c/H0 units integrated)."""
    if z <= 0:
        return 0.0
    zs = np.linspace(0, z, max(32, int(z * 40)))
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


def ratios(z: float, rd: float = RD_OBSERVED_MPC, model: str = "r2", **kwargs: Any) -> dict[str, float]:
    """Return DM/rd, DH/rd, DV/rd."""
    return {
        "DM_over_rd": DM(z, model, **kwargs) / rd,
        "DH_over_rd": DH(z, model, **kwargs) / rd,
        "DV_over_rd": DV(z, model, **kwargs) / rd,
    }
