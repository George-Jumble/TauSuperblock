# Superblock Residual Engine — FRB_DM Analyze DM Residuals by Path
**Session Date:** 2026-12-26  
**User:** William Brown (Grody Turdmongerson / @t98817)  
**Context:** Tau-Superblock / Superblock Theory research tooling  
**Source run:** 2026-12-26 ~12:11 UTC  
**JSON report:** `/home/wyle-e/Storage7TB/Research/scripts/research_tool/artifacts/superblock_residuals/FRB_DM_20261226_121132.json`

## Executive Summary

The Superblock Residual Engine completed the “Analyze DM Residuals by Path” action on the merged spectroscopic-host catalog.

- **N = 111** bursts retained after quality cuts (111/125).
- **Verdict = inconclusive**.
- **residual_amplitude = 264.29 pc cm⁻³**, **residual_scale = 2.15**.
- **χ²_ΛCDM baseline = 929.73**; **χ²_SB = None** (Template E is purely observational).
- Full Macquart+2020 / James+2022 likelihood + void-path term yields **β_v = +0.033 pc cm⁻³ Mpc⁻¹**, **Δχ² = 0.23**, **p = 0.628** (no significant improvement).
- After proper likelihood the PIT goodness-of-fit improves dramatically: **χ²_PIT/N = 1.16**, **KS p = 0.706**.

The dominant feature is a large positive residual (mean ~ +180 pc cm⁻³) that is essentially the same for void-center, boundary-cross, and outside-footprint sightlines. The single filament sightline is consistent with zero. The void-path coefficient β_v is consistent with zero.

## Catalog Construction

- **File:** `frb_localized_hostz_merged.csv`
- **Source:** merged FRBs/FRB @20e1aa5 + Sharma+2026 @6651975 + CHIME/FRB Outrigger Catalog 1 (2502.11217v2)
- **Provenance:** frbs+sharma: 64, sharma: 24, frbs+outriggers: 17, frbs: 5, frbs+sharma+outriggers: 1
- **independent_host_z = true**, **z_type = spec**, **n_with_z = 111**, **rejected_rows = 0**
- **IGM_DM_PER_Z = 855.0**

**Quality cut (111/125 kept).** Excluded bursts (P_host < 0.9 or insecure host association):

- FRB20171020A, FRB20181112A, FRB20190523A, FRB20190611B, FRB20201123A, FRB20220208A, FRB20220330D, FRB20230216A, FRB20230718A, FRB20230311A, FRB20180814A, FRB20190110C, FRB20200223B
- FRB20221027A (explicit note: ambiguous host — Sharma+2024 PATH P_host=0.62 favors z=0.5422, but Connor+2025 excludes because galaxies at z=0.5422 and z=0.2290 could each be the host; Sharma+2026 flags “Insecure host association”).

Redshift inferred from DM is never used (that residual is identically ~0 by construction).

## Baseline Residual Definition

\[
D = {\rm DM}_{\rm obs} - {\rm DM}_{\rm MW,ISM}
\]
\[
B = 855\, z_{\rm host} + 50
\]
\[
r = D - B
\]

**Variable / function key**

- \(D\): extragalactic dispersion-measure excess, units pc cm⁻³.
- \({\rm DM}_{\rm obs}\): observed DM of the FRB.
- \({\rm DM}_{\rm MW,ISM}\): Milky Way interstellar medium contribution (NE2001 model from the FRBs/FRB catalog).
- \(B\): linear Macquart-style IGM baseline plus a fixed 50 pc cm⁻³ offset that approximately lumps the Milky Way halo and average host contributions.
- \(z_{\rm host}\): spectroscopic redshift of the host galaxy (independent of DM).
- \(r\): raw DM residual (pc cm⁻³).
- Uncertainty (quadrature, convention not fitted):
  \[
  \sigma = \sqrt{(0.2 \cdot 855 \sqrt{z})^2 + (0.2\,{\rm DM}_{\rm ISM})^2 + \bigl(50/(1+z)\bigr)^2 + \sigma_{\rm DM}^2}
  \]

## Path Classification and Residual Statistics

**Void catalog:** `sdss_void_catalog.csv`, \(n_{\rm voids}=531\), \(z_{\rm void,max}=0.110\).  
Only voids with \(z_{\rm void} < z_{\rm host}\) count as crossed.  
Exact SDSS DR7 NSA VAST mask: 15/111 bursts lie inside the footprint.

**path_mix**

| Path class          | N  | mean r   | median r | wmean r ± err   | χ²/N |
|---------------------|----|----------|----------|-----------------|------|
| void_center         | 8  | +179.3   | +139.1   | +125.9 ± 27.4   | 3.42 |
| boundary_cross      | 6  | +190.6   | +155.3   | +141.7 ± 30.7   | 7.78 |
| filament            | 1  | −3.0     | −3.0     | −3.0 ± 50.8     | 0.00 |
| outside_footprint   | 96 | +178.6   | +116.6   | +167.7 ± 8.9    | 8.91 |

**Contrasts**

- void_center − filament: \(\Delta = +128.8 \pm 57.8\) (+2.23σ)
- boundary_cross − filament: \(\Delta = +144.6 \pm 59.4\) (+2.44σ)
- void_center − boundary_cross: \(\Delta = -15.8 \pm 41.2\) (−0.38σ)

The large positive residual is present for both void-crossing and non-crossing sightlines. The single filament object is consistent with the baseline.

## Full Likelihood and Void-Path Fit

Macquart+2020 \(p(\Delta)\) + log-normal host + MW halo + \(\beta_v L_{\rm void}\) model.

- **N_fit = 109**
- **β_v = +0.033 pc cm⁻³ Mpc⁻¹**
- **Δχ² = 0.23**
- **p = 0.628** (no significant improvement over β_v = 0)

**Goodness-of-fit**

- Before (Gaussian 855z+50): χ²/N = 8.53
- After (PIT): χ²_PIT/N = 1.16, KS p = 0.706

**Void crossings**

- SDSS DR7 VoidFinder: 15
- DESI DR1 VoidFinder: 4
- 2M++ VIDE: 91
- Combined: 93

## Interpretation Notes

1. The baseline residual is large and positive (~+180 pc cm⁻³ weighted mean) and is essentially independent of whether the sightline crosses a catalogued void.
2. Adding an explicit void-path term β_v L_void does not improve the fit (Δχ² = 0.23, p = 0.628).
3. The dramatic improvement in PIT goodness-of-fit shows that the Macquart fluctuation + host + halo model accounts for the bulk of the variance once the simple linear baseline is replaced by the proper likelihood.
4. Template E is explicitly observational; χ²_SB is therefore None. No Superblock-specific prediction is being tested in this run.
5. The residual_amplitude = 264.29 pc cm⁻³ and residual_scale = 2.15 quantify the overall excess relative to the engine’s internal normalization.

## Relation to Tau-Superblock / Superblock Theory

Earlier conceptual notes in the TauSuperblock repository discussed DM residuals as possible domain-wall “tolls” or Φ₇ crossings. The present analysis remains a pure observational residual measurement against the Macquart baseline and void catalogs. The absence of a statistically significant void-path excess (β_v consistent with zero) and the near-identical residuals inside versus outside voids provide a quantitative constraint that any future Superblock domain-wall or multi-domain path model must satisfy.

---

*Generated 2026-12-26 from the complete Superblock Residual Engine stdout for FRB_DM Analyze DM Residuals by Path.*
