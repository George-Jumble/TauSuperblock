# Superblock Residual Engine — DESI_BAO Real DESI DR2 Scan (Cobaya)
**Session Date:** 2026-12-26  
**User:** William Brown (Grody Turdmongerson / @t98817)  
**Context:** Tau-Superblock / Superblock Theory research tooling  
**Source run:** 2026-12-26 ~12:36 UTC  
**JSON report:** `/home/wyle-e/Storage7TB/Research/scripts/research_tool/artifacts/superblock_residuals/DESI_BAO_20261226_123632.json`

## Executive Summary

The Superblock Residual Engine completed a real DESI DR2 BAO scan (Cobaya) on the full 13-point Gaussian covariance.

- **N = 13** (D_V/r_d BGS; D_M/r_d + D_H/r_d for LRG1–3, LRG3+ELG1, ELG2, QSO, Lyα).
- **Verdict = inconclusive**.
- **residual_amplitude = 0.387**, **residual_scale = 2.035**.
- **χ²_Λ** (Planck 2018 flat ΛCDM baseline, zero free parameters) = **30.09**.
- **χ²_SB = None** (Template E is observational; SB rows are free-parameter fits, not zero-parameter predictions).

When DESI DR2 is fitted alone (free Ω_m, H0 r_d):
- Flat ΛCDM: χ² = 10.28 (k=2).
- Best simple improvement is the fixed Ω_orb=0.02 “ruling-12” brake (lid+eta + −L² a⁻⁴): χ² = 5.99, Δχ² = −4.30, ΔAIC = −2.30, ΔBIC = −1.73.
- CPL w0wa reaches the lowest raw χ² (5.62) but is penalized by extra parameters (ΔAIC = −0.66).

Brake form remains an open author flag. On DESI alone the a⁻³ forms are degenerate with Ω_m; the CMB prior is required to make an a⁻³ brake visible.

## Baseline (Step 1)

Flat ΛCDM at Planck 2018 TT,TE,EE+lowE+lensing parameters:
- h = 0.6736
- ω_b = 0.02237
- ω_c = 0.1200
- Σ m_ν = 0.06 eV
- r_d = 147.09 Mpc

Zero fitted parameters.  
χ²_Λ = (D − B)ᵀ C⁻¹ (D − B) = 30.09 for N=13 (full 13×13 covariance).

**Variable / function key (baseline)**
- D: vector of observed DESI DR2 BAO ratios (D_V/r_d, D_M/r_d, D_H/r_d).
- B: corresponding predictions from the Planck 2018 flat ΛCDM cosmology (sound horizon r_d fixed at 147.09 Mpc).
- C: full DESI DR2 Gaussian covariance matrix.
- χ²_Λ: quadratic form with the full covariance.

## Per-bin Residuals and Pulls

| z     | Observable   | D       | B       | r        | pull    |
|-------|--------------|---------|---------|----------|---------|
| 0.295 | D_V/r_s      | 7.9417  | 8.0574  | −0.1157  | −1.52σ  |
| 0.510 | D_M/r_s      | 13.5876 | 13.5012 | +0.0864  | +0.51σ  |
| 0.510 | D_H/r_s      | 21.8629 | 22.7409 | −0.8780  | −2.05σ  |
| 0.706 | D_M/r_s      | 17.3507 | 17.7016 | −0.3509  | −1.95σ  |
| 0.706 | D_H/r_s      | 19.4553 | 20.1700 | −0.7147  | −2.14σ  |
| 0.934 | D_M/r_s      | 21.5756 | 21.9958 | −0.4202  | −2.60σ  |
| 0.934 | D_H/r_s      | 17.6415 | 17.5694 | +0.0721  | +0.36σ  |
| 1.321 | D_M/r_s      | 27.6009 | 28.0829 | −0.4820  | −1.49σ  |
| 1.321 | D_H/r_s      | 14.1760 | 14.0650 | +0.1110  | +0.49σ  |
| 1.484 | D_M/r_s      | 30.5119 | 30.2768 | +0.2351  | +0.31σ  |
| 1.484 | D_H/r_s      | 12.8170 | 12.8801 | −0.0631  | −0.12σ  |
| 2.330 | D_H/r_s      | 8.6315  | 8.6158  | +0.0158  | +0.16σ  |
| 2.330 | D_M/r_s      | 38.9890 | 39.1837 | −0.1947  | −0.37σ  |

Most significant tensions appear in the intermediate-redshift D_H and D_M bins (pulls ≈ −2σ).

## DESI DR2 Alone: Free-Parameter Model Comparison

(Free Ω_m and H0 r_d; brake amplitudes reported in Ω units.)

| Model                                      | χ²   | k | Δχ²   | ΔAIC   | ΔBIC   | Ω_m,clust | h·r_d (Mpc) | Notable parameters                  |
|--------------------------------------------|------|---|-------|--------|--------|-----------|-------------|-------------------------------------|
| ΛCDM                                       | 10.28| 2 | —     | —      | —      | 0.2972    | 101.55      | —                                   |
| CPL w0wa                                   | 5.62 | 4 | −4.66 | −0.66  | +0.47  | 0.3863    | 91.26       | w0=−0.180, wa=−2.71                 |
| SB lid+eta (no direct brake)               | 7.00 | 3 | −3.29 | −1.29  | −0.72  | 0.3107    | 98.58       | F_η=0.141                           |
| SB lid+eta+brake (fitted, −a⁻³)            | 7.00 | 4 | −3.29 | +0.71  | +1.84  | 0.3214    | 98.58       | F_η=0.141, ω_fr=0.0049, Ω=0.011     |
| SB lid+Q(R2,p=2.75)+eta+brake (fitted)     | 5.02 | 5 | −5.27 | +0.73  | +2.43  | 0.3161    | 100.00      | F_Q=0.65, F_η=0.35, ω_fr≈0.0004     |
| SB lid+eta + Ω_orb=0.02 (−L² a⁻⁴, ruling 12)| 5.99| 3 | −4.30 | −2.30  | −1.73  | 0.3255    | 97.79       | F_η=0.244, Ω=0.020                  |
| SB lid+eta + Ω_orb=0.02 (+a⁻³ dust)        | 7.00 | 3 | −3.29 | −1.29  | −0.72  | 0.2907    | 98.58       | F_η=0.141, Ω=0.020                  |
| SB lid+eta + Ω_orb=0.02 (−a⁻³, 11-17 form) | 7.00 | 3 | −3.29 | −1.29  | −0.72  | 0.3307    | 98.58       | F_η=0.141, Ω=0.020                  |

**Notes from the engine**
- Template E: χ²_SB not evaluated. SB rows are fits, not zero-parameter predictions. Fitted parameters = F_η, F_Q, ω_fr (and w0, wa for CPL). Fixed canon inputs = Ω_orb 0.02 budget, z_coll 0.6, Q p 2.75.
- Brake form is an open author flag (Sep-20 +a⁻³ dust vs ruling-12 −L² a⁻⁴ vs 11-17 −a⁻³). On DESI alone the a⁻³ forms are degenerate with Ω_m; in the joint DESI+SN+Planck likelihood the CMB prior pins the clustering ω_m, so an a⁻³ brake is visible there and in S8.
- The compressed CMB assumes standard early-universe physics, so brake χ² shifts are not certified without a Boltzmann-code run.
- Tensions flagged, not resolved: H0 vs SH0ES 73.04 ± 1.04, S8 vs weak lensing (S8 here is a growth proxy at fixed primordial amplitude), brake form/amplitude, η six-wall tension.
- Comparison model on the table is ΛCDM (Planck 2018 baseline B); χ²_Λ uses the full covariance.
- Standard sound horizon; hidden radiation carries no L_res; hidden baryons cold (≥50× out of thermal step). γ = 10.74 retired (N6).

## Interpretation

1. The zero-parameter Planck 2018 baseline is a poor fit to DESI DR2 (χ² = 30.09 for 13 points).
2. Allowing Ω_m and the sound-horizon scale to float improves the fit substantially (ΛCDM χ² = 10.28).
3. Among the Superblock-inspired models, the fixed Ω_orb=0.02 ruling-12 brake (lid+eta + −L² a⁻⁴) gives the best information-criterion performance on DESI alone (ΔAIC = −2.30, ΔBIC = −1.73).
4. More flexible models (CPL, lid+Q+eta+brake) can reach lower raw χ² but are penalized by the extra parameters on this 13-point data set.
5. Because Template E evaluates only observational residuals, no zero-parameter Superblock prediction is being tested; χ²_SB remains None.

## Relation to Tau-Superblock

The scan quantifies how well various phenomenological extensions (lid, η, Q, and the three candidate brake forms) can absorb the DESI DR2 residual relative to Planck 2018 ΛCDM. The preferred ruling-12 brake on DESI alone is consistent with the live Ω_orb = 0.02 budget, but the open brake-form flag and the need for a full Boltzmann treatment mean the result remains exploratory rather than a locked Superblock test.

---

*Generated 2026-12-26 from the complete Superblock Residual Engine stdout for DESI_BAO Real DESI DR2 Scan (Cobaya).*
