# FRB_DM Residuals Re-examined under Superblock Multi-Domain / Φ₇-Crossing Hypothesis
**Session Date:** 2026-12-26  
**User:** William Brown (Grody Turdmongerson / @t98817)  
**Context:** Tau-Superblock / Superblock Theory  
**Data:** FRB_DM residual-engine run of 2026-12-26 (N=111 spectroscopic-host bursts, Template E)

## Executive Summary

The observed FRB DM residual pattern is **not** consistent with the retired September 2026 “wall-only toll at ~7 Mpc conformal walls.”  
Void-center and boundary-cross residuals are statistically indistinguishable, and the void-path slope β_v is consistent with zero.

Under the **live 4D** Superblock picture (six co-located 3+1D domains on an internal supersphere, Φ₇ as the seventh coupling phase), any multi-domain or Φ₇-crossing contribution would be **isotropic** (independent of catalogued 3D voids). The large positive residual relative to the simple linear baseline is largely absorbed once the full Macquart fluctuation PDF and a log-normal host DM are included. A genuine 4D Φ₇ signal is therefore currently degenerate with ordinary host-galaxy DM and baryon-fraction parameters. A proper χ²_SB test requires a locked functional form for ΔDM_Φ₇(z) plus independent host-DM priors.

## Relevant Corpus Notes and Status

Three September 2026 notes in `Personal Files/` discuss DM residuals as domain-wall tolls or Φ₇ events:

- *Unbound Tau Circle Properties…*: “FRB dispersion residuals: bulk voids and filaments are ‘lubricated’ (near-zero anomalous DM); domain-boundary crossings show a statistically distinct positive shift…” and “Domain-wall ‘tolls’ … are Φ₇ events…”
- *Seventh Phase Unbound Circle Integration…*: Planck–Kerr mirrors identified as Φ₇ locally; a scrape “is the domain-wall ‘toll’ seen in FRB DM residuals…”
- *Falsifiability…*: Explicit prediction that massless probes pay a positive toll only when crossing a ~7 h⁻¹ Mpc conformal wall; failure criterion if boundary residuals are consistent with bulk.

**Live-framework status (CORPUS.md):**
- **Retired (OUT):** 5D compact S¹ / 7 h⁻¹ Mpc conformal-wall picture, 142857 KK comb, and the specific “wall-only at 7 Mpc” FRB toll.
- **Active (IN):** Six co-located 3+1D domains, 8-phase G₂ octonionic clockwork (Φ₇ = seventh coupling phase), Mirron / Planck–Kerr 2-surfaces, cosmological friction Ω_orb = 0.02.  
  No live 4D Superblock equation currently predicts an FRB DM residual.

## Comparison with the FRB_DM Numbers

**Old wall-only prediction is disfavored:**
- void_center: +125.9 ± 27.4 pc cm⁻³  
- boundary_cross: +141.7 ± 30.7 pc cm⁻³  
- Difference: −15.8 ± 41.2 pc cm⁻³ (−0.38σ)  
- β_v = +0.033 pc cm⁻³ Mpc⁻¹ (Δχ² = 0.23, p = 0.628)

**Linear-baseline residuals are large but largely explained by standard astrophysics:**
- Weighted means across populated classes lie between ~+126 and +168 pc cm⁻³ above B = 855 z + 50.  
- Once Macquart+2020 p(Δ) + log-normal host + MW halo are used, χ²/N drops from 8.53 to χ²_PIT/N = 1.16 (KS p = 0.706).

## Live 4D Multi-Domain / Φ₇ Re-interpretation

Because the six domains are co-located in 3+1D spacetime, a Φ₇-scrape or multi-domain propagation term is expected to be isotropic (independent of SDSS/DESI void geometry). A minimal phenomenological extension (constructed here for discussion, not a locked Superblock prediction) is:

\[
{\rm DM}_{{\rm exc},i}
= \langle{\rm DM}_{\rm cosmic}\rangle(z_i;\Omega_{\rm orb})\,\Delta
+ {\rm DM}_{{\rm MW,halo},i}
+ \frac{{\rm DM}_{{\rm host},i}}{1+z_i}
+ \Delta{\rm DM}_{\Phi_7}(z_i)
\]

**Variable / function key**

- \(\langle{\rm DM}_{\rm cosmic}\rangle(z_i;\Omega_{\rm orb})\): mean cosmic IGM DM evaluated with cosmological friction \(\Omega_{\rm orb}=0.02\) included in \(E^2(z)\).  
  \(E^2(z)=\Omega_m(1+z)^3+(1-\Omega_m)+\Omega_{\rm orb}\).  
  The friction term slightly reduces \(\langle{\rm DM}_{\rm cosmic}\rangle\) relative to zero-friction Planck 2018.
- \(\Delta\): Macquart+2020 IGM fluctuation factor (\(\langle\Delta\rangle=1\)).
- \({\rm DM}_{{\rm MW,halo},i}\): Milky Way halo contribution.
- \({\rm DM}_{{\rm host},i}\): rest-frame host-galaxy DM (log-normal).
- \(\Delta{\rm DM}_{\Phi_7}(z_i)\): putative isotropic 4D Φ₇-crossing / multi-domain propagation contribution (functional form still to be locked).
- \(i\): FRB index.

**Quantitative comparison from existing numbers ([estimate]):**  
The three populated path classes agree within ~1–1.5σ and combine to an isotropic weighted-mean offset of roughly +161 ± 8 pc cm⁻³ above the simple 855 z + 50 line. Because the full likelihood already reaches χ²_PIT/N = 1.16, any constant 4D ΔDM_Φ₇ is currently degenerate with the fitted host-galaxy median (μ_host), and any linear-in-z term is degenerate with the baryon fraction f_d and the Ω_orb = 0.02 friction shift.

## Requirements for a Proper Statistical Test (χ²_SB)

1. A locked 4D Superblock prediction specifying the functional dependence and amplitude of ΔDM_Φ₇(z, n̂) (constant observer-frame offset, (1+z)⁻¹ host-like scaling, cumulative z-scaling, or directional dipole aligned with domain velocities).
2. Independent host-DM priors (Hα emission measure, inclination, stellar mass, burst offset) to break the degeneracy with μ_host, plus redshift-binned PIT residual checks and a sky-dipole test across the 111 localized bursts.
3. More filament sightlines inside the exact void mask (currently n = 1, rendering the +2.2–2.4σ void/boundary-vs-filament contrast statistically fragile).

## Conclusion

The data rule out the retired “toll only at catalogued void walls” picture.  
They remain compatible with an isotropic multi-domain / Φ₇ contribution, but that contribution is presently degenerate with ordinary host and IGM parameters. Turning the hypothesis into a testable χ²_SB requires a locked functional form and independent host-DM constraints.

---

*Generated 2026-12-26 from the FRB_DM residual-engine output and TauSuperblock corpus notes.*
