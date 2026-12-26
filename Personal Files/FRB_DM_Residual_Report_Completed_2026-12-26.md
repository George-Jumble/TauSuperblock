# Superblock Residual Engine Report: FRB_DM Analyze DM Residuals by Path
## Completed Run — 2026-12-26

**Session Date:** 2026-12-26  
**User:** William Brown (Grody Turdmongerson / @t98817)  
**Context:** Tau-Superblock / Superblock Theory research tooling  
**Engine output timestamp reference:** FRB_DM_20261226_121132.json  

## Completed Engine Summary (verbatim key lines)

```
[Superblock Residual Engine] === Superblock residual report ===
[Superblock Residual Engine] dataset=FRB_DM action=Analyze DM Residuals by Path
[Superblock Residual Engine] template E: Observational residual (dipole Δ, SPARC, DESI BAO, flavor, stochastic background, geometric sterile)
[Superblock Residual Engine] N=111 residual_amplitude=264.2885657551147 residual_scale=2.1472
[Superblock Residual Engine] verdict=inconclusive chi2_SB=None chi2_Lambda=929.7271181877936
[Superblock Residual Engine] Step 1 baseline: Macquart-style IGM DM = 855 z + 50 pc cm^-3 with independent spectroscopic host z.
[Superblock Residual Engine] Redshift inferred from DM is never used (that residual is identically ~0).
[Superblock Residual Engine] merged quality cut: 111/125 kept
[Superblock Residual Engine] independent_host_z=true z_type=spec n_with_z=111
[Superblock Residual Engine] path_mix={'boundary_cross': 6, 'filament': 1, 'outside_footprint': 96, 'void_center': 8}
[Superblock Residual Engine] path void_center: n=8 mean_r=+179.3 median_r=+139.1 wmean_r=+125.9±27.4 chi2/N=3.42
[Superblock Residual Engine] path boundary_cross: n=6 mean_r=+190.6 median_r=+155.3 wmean_r=+141.7±30.7 chi2/N=7.78
[Superblock Residual Engine] path filament: n=1 mean_r=-3.0 median_r=-3.0 wmean_r=-3.0±50.8 chi2/N=0.00
[Superblock Residual Engine] path outside_footprint: n=96 mean_r=+178.6 median_r=+116.6 wmean_r=+167.7±8.9 chi2/N=8.91
[Superblock Residual Engine] contrast void_center-filament: Δ=+128.8±57.8 (+2.23σ)
[Superblock Residual Engine] contrast boundary_cross-filament: Δ=+144.6±59.4 (+2.44σ)
[Superblock Residual Engine] contrast void_center-boundary_cross: Δ=-15.8±41.2 (-0.38σ)
[Superblock Residual Engine] likelihood (Macquart+2020 p(Delta) + log-normal host + MW halo + beta_v L_void): N_fit=109 beta_v=+0.033 pc cm^-3/Mpc delta_chi2=0.23 p=0.628
[Superblock Residual Engine] goodness: before chi2/N=8.53 (Gaussian 855z+50); after chi2_PIT/N=1.16 KS p=0.706
[Superblock Residual Engine] void crossings: sdss_dr7_vf: 15; desi_dr1_vf: 4; 2mpp_vide: 91; combined: 93
[Superblock Residual Engine] wrote /home/wyle-e/Storage7TB/Research/scripts/research_tool/artifacts/superblock_residuals/FRB_DM_20261226_121132.json
```

## Key Equations (complete variable keys)

**Baseline residual (Step 1)**

\[
D = {\rm DM}_{\rm obs} - {\rm DM}_{\rm MW,ISM},\qquad
B = 855\,z_{\rm host} + 50,\qquad
r = D - B
\]

**Variable / function key:**
- \( D \): extragalactic dispersion-measure excess (\(\mathrm{pc\,cm^{-3}}\)).
- \( {\rm DM}_{\rm obs} \): observed FRB dispersion measure.
- \( {\rm DM}_{\rm MW,ISM} \): Milky Way interstellar-medium contribution from the NE2001 model.
- \( B \): linear Macquart-style IGM baseline plus a fixed \( 50\,\mathrm{pc\,cm^{-3}} \) offset that approximately lumps the MW halo and mean host contributions.
- \( z_{\rm host} \): independent spectroscopic redshift of the host galaxy (DM-inferred redshifts are never used).
- \( r \): raw DM residual (\(\mathrm{pc\,cm^{-3}}\)).
- Uncertainty (quadrature, convention not fitted):  
  \( \sigma = \sqrt{(0.2\cdot855\sqrt{z})^2 + (0.2\cdot{\rm DM}_{\rm ISM})^2 + (50/(1+z))^2 + \sigma_{\rm DM}^2} \).

**Forward model used in the likelihood**

\[
{\rm DM}_{{\rm exc},i}
= \langle{\rm DM}_{\rm cosmic}\rangle(z_i)\,\Delta
+ {\rm DM}_{{\rm MW,halo},i}
+ \frac{{\rm DM}_{{\rm host},i}}{1+z_i}
+ \beta_v\,L_{{\rm void},i}
\]

**Variable / function key:**
- \( \langle{\rm DM}_{\rm cosmic}\rangle(z) = K f_d \chi_e \int_0^z \frac{1+z'}{E(z')}\,dz' \): mean cosmic IGM dispersion measure (Planck 2018 cosmology, \( f_d = 0.844 \), \( \chi_e = 7/8 \)).
- \( \Delta \): IGM fluctuation factor drawn from the Macquart+2020 distribution.
- \( {\rm DM}_{{\rm host},i} \): rest-frame host DM contribution (log-normal population).
- \( {\rm DM}_{{\rm MW,halo},i} \): Milky Way halo contribution.
- \( L_{{\rm void},i} \): comoving path length (Mpc) of the sightline through cosmic voids.
- \( \beta_v \): fitted extra DM per comoving Mpc of void path (observational parameter only; Template E explicitly notes this is not a Superblock prediction).
- \( i \): individual FRB index.

## Interpretation Notes

- Sample: 111 bursts with secure spectroscopic host redshifts after quality cuts (14 excluded, mostly \( P_{\rm host} < 0.9 \) or ambiguous hosts).
- Path classification uses SDSS DR7 NSA VAST mask (only 15/111 inside the exact footprint); voids counted only when \( z_{\rm void} < z_{\rm host} \).
- Path contrasts are modest (~2.2–2.4σ for void/boundary vs filament) but the filament bin contains only one burst, so the contrast is statistically fragile.
- Full likelihood prefers a tiny positive \( \beta_v \) (+0.033 pc cm⁻³ Mpc⁻¹) that is entirely consistent with zero (\( \Delta\chi^2 = 0.23 \), \( p = 0.628 \)).
- After applying the Macquart fluctuation distribution the PIT goodness-of-fit improves dramatically (χ²/N from 8.53 → 1.16).
- Verdict remains **inconclusive** relative to any Superblock-specific prediction (χ²_SB = None). The current pipeline is deliberately observational.

## Relation to Superblock / Tau Framework

Earlier conceptual notes in the TauSuperblock repository treated DM residuals as possible domain-wall “tolls” or \( \Phi_7 \) crossings. The present analysis does not yet embed those predictions; it supplies a clean observational residual catalog against which such extensions can later be tested.

---

*Generated 2026-12-26 from the completed Superblock Residual Engine report.*
