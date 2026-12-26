# Superblock Residual Engine — Joint DESI+SN+Planck Fit
**Session Date:** 2026-12-26  
**User:** William Brown (Grody Turdmongerson / @t98817)  
**Context:** Tau-Superblock / Superblock Theory  
**Source run:** 2026-12-26 ~13:26 UTC  
**JSON report:** `/home/wyle-e/Storage7TB/Research/scripts/research_tool/artifacts/superblock_residuals/DESI_BAO_20261226_132614.json`

## Executive Summary

The Superblock Residual Engine completed the Joint DESI+SN+Planck Fit.

- **Likelihood:** DESI DR2 BAO (13 points, full covariance) + Pantheon+SH0ES (1590 SNe, z_HD > 0.01, STAT+SYS, M_B marginalized) + Chen+2019 Planck 2018 compressed distance priors (3 points).  
  **Total N = 1606**.
- **Verdict (Template E):** inconclusive; **χ²_SB = None**.
- **χ²_Λ** (zero-parameter Planck 2018 baseline on the DESI BAO vector alone) = 30.09.

On the joint likelihood the fixed **Ω_orb = 0.02 ruling-12 brake** (lid+eta + −L² a⁻⁴) gives the best information-criterion performance:
- χ² = 1410.19 (k=4)
- Δχ² = −10.59
- **ΔAIC = −8.59**
- **ΔBIC = −3.21**

The +a⁻³ dust form is strongly disfavored (Δχ² = +149). The −a⁻³ (11-17) form is also disfavored (Δχ² = +63).

## Joint Likelihood Results

| Model                                      | χ²      | k | Δχ²    | ΔAIC   | ΔBIC   | H0    | Ω_m,clust | Notable parameters                  |
|--------------------------------------------|---------|---|--------|--------|--------|-------|-----------|-------------------------------------|
| ΛCDM                                       | 1420.78 | 3 | —      | —      | —      | 68.36 | 0.3015    | —                                   |
| CPL w0wa                                   | 1413.38 | 5 | −7.40  | −3.40  | +7.36  | 67.58 | 0.3106    | w0=−0.854, wa=−0.512                |
| SB lid+eta (no direct brake)               | 1415.15 | 4 | −5.64  | −3.64  | +1.74  | 67.21 | 0.3110    | F_η=0.077                           |
| SB lid+eta+brake (fitted, −a⁻³)            | 1409.85 | 5 | −10.93 | −6.93  | +3.83  | 67.21 | 0.3123    | F_η=0.087, ω_fr=0.0019, Ω=0.0042    |
| SB lid+Q(R2,p=2.75)+eta+brake (fitted)     | 1407.93 | 6 | −12.86 | −6.86  | +9.29  | 67.58 | 0.3113    | F_Q=0.40, F_η=0.27, ω_fr=0.0009     |
| **SB lid+eta + Ω_orb=0.02 (−L² a⁻⁴, ruling 12)** | **1410.19** | **4** | **−10.59** | **−8.59** | **−3.21** | **67.57** | **0.3121** | **F_η=0.176, Ω=0.020**     |
| SB lid+eta + Ω_orb=0.02 (+a⁻³ dust)        | 1570.26 | 4 | +149.47| +151.47| +156.85| 66.06 | 0.3171    | strongly disfavored                 |
| SB lid+eta + Ω_orb=0.02 (−a⁻³, 11-17)      | 1483.55 | 4 | +62.76 | +64.76 | +70.14 | 66.34 | 0.3263    | disfavored                          |

## Cross-check with DESI DR2 (θ_*, ω_b, ω_bc) prior

Results remain essentially unchanged:
- ΛCDM: χ² = 1420.59, H0 = 68.26, Ω_m = 0.3020
- Ruling-12 not re-listed in the cross-check block, but the overall pattern is stable.

## Ruling-12 Brake Form (best joint performer)

\[
\Delta\bigl(h^{2}E^{2}(z)\bigr)_{\rm ruling-12}
= -\,\Omega_{\rm orb}\,h^{2}\left(\frac{L(a,a_c)}{L(1,a_c)}\right)^{2}a^{-4}
\]

**Variable / function key**
- \(\Omega_{\rm orb} = 0.02\): fixed orbital angular-momentum friction budget.
- \(h = H_0/(100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})\): dimensionless Hubble parameter.
- \(a = (1+z)^{-1}\): cosmological scale factor.
- \(a_c = (1 + z_{\rm coll})^{-1}\), \(z_{\rm coll} = 0.6\): collapse scale.
- \(L(a, a_c)\): envelope angular-momentum growth profile (`_L_of`), normalized so the factor equals 1 at a=1; produces the \(\propto a^{-4}\) scaling after collapse.
- Paired with ledger dark-energy shape \((1 - F_\eta) + F_\eta\, s_\eta(z)\).
- \(F_\eta\): still free in the current fit (0.176 in the joint ruling-12 row).

## Engine Notes (verbatim summary)

- Template E: χ²_SB not evaluated. SB rows are fits, not zero-parameter predictions. Fitted = F_η, F_Q, ω_fr (and w0, wa for CPL). Fixed canon inputs = Ω_orb 0.02 budget, z_coll 0.6, Q p 2.75.
- Brake form is an open author flag. On DESI alone the a⁻³ forms are degenerate with Ω_m; in the joint likelihood the CMB prior pins the clustering ω_m, so an a⁻³ brake is visible there and in S8.
- The compressed CMB assumes standard early-universe physics, so brake χ² shifts are not certified without a Boltzmann-code run.
- Tensions flagged, not resolved: H0 vs SH0ES 73.04 ± 1.04, S8 vs weak lensing (S8 here is a growth proxy at fixed primordial amplitude), brake form/amplitude, η six-wall tension.
- Standard sound horizon; hidden radiation carries no L_res; hidden baryons cold (≥50× out of thermal step). γ = 10.74 retired (N6).

## Interpretation

1. The joint data prefer a dynamical dark-energy / friction component over flat ΛCDM (Δχ² ≈ −7 to −13 depending on model).
2. Among the Superblock-inspired models, the **fixed Ω_orb = 0.02 ruling-12 brake** (lid+eta + −L² a⁻⁴) yields the best information criteria (ΔAIC = −8.59, ΔBIC = −3.21) while remaining consistent with the live 0.02 orbital budget.
3. The two a⁻³ brake forms with fixed Ω_orb = 0.02 are disfavored once the CMB prior is included.
4. Because Template E still forces χ²_SB = None, these remain free-parameter fits. A true zero-parameter Superblock score still requires locking F_η (and a Boltzmann-certified r_d) and adding a scoring branch outside the Template E guard.

## Relation to Tau-Superblock

The joint fit provides quantitative support for the live Ω_orb = 0.02 budget when it is realized as the ruling-12 (−L² a⁻⁴) brake. The result is still phenomenological until the remaining free parameters are locked and early-universe physics is certified with a Boltzmann code.

---

*Generated 2026-12-26 from the complete Superblock Residual Engine stdout for the Joint DESI+SN+Planck Fit.*
