# Superblock Research Tool Run Log Analysis: FRB_DM Analyze DM Residuals by Path

**Session Date:** 2026-12-26  
**User:** William Brown (Grody Turdmongerson / @t98817)  
**Context:** Tau-Superblock / Superblock Theory research tooling  

## Original Run Log

```
=== SUPERBLOCK RUN LOG ===
Module: FRB_DM
Action: Analyze DM Residuals by Path
Started: 2026-12-26T12:06:17+00:00 UTC
Log file: /home/wyle-e/Storage7TB/Research/scripts/research_tool/artifacts/run_logs/26-12-2026_12-06_run_log/run_logs__run_log__frb_dm_analyze_dm_residuals_by_path_stdout__12-26-2026_120617.out
Options:
  __data_manager__: <sb_shared.ingestion.data_manager.DataManager object at 0x7f6c27d8ee40>
  data_manager: <sb_shared.ingestion.data_manager.DataManager object at 0x7f6c27d8ee40>
  frb_catalog: merged
  frb_likelihood: yes
  llm_analysis: no
  llm_providers: all
========================================
```

**Observation:** The provided log ends immediately after the header separator. No further stdout, error messages, progress indicators, or final summary appear in the captured file.

## Analysis of the FRB_DM Module (from research-tool codebase)

The "Analyze DM Residuals by Path" action resides in the `George-Jumble/research-tool` repository (merged at commit `b57d6d0`), primarily in:

- `menus/astronomical/frb/` (`extension.py`, `upgrade.py`, `likelihood.py`, `fetcher.py`)
- `superblock_residual.py` (`_load_frb`, `_load_frb_localized`)

It is **not** part of the core TauSuperblock corpus repository. In TauSuperblock there are only older conceptual notes (August–September 2026) discussing DM residuals as putative domain-wall "tolls" or \(\Phi_7\) crossings.

### Pipeline Stages (with the exact options used)

With `frb_catalog: merged` and `frb_likelihood: yes`:

1. **Merged spectroscopic host-\(z\) catalog construction** (`ensure_merged_hostz_catalog`)
   - Builds or loads `datasets/frb/frb_localized_hostz_merged.csv`.
   - Deduplicates three spectroscopic host-redshift catalogs (FRBs/FRB, Sharma+2026, CHIME Outriggers).
   - Applies `use_in_fit` quality cut and rejects any DM-inferred redshifts (which would force residual ≈ 0 by construction).
   - Falls back to CHIME catalog if fewer than 8 bursts.

2. **Baseline Macquart residual + 4-bin sightline path classification** (`_load_frb_localized`)
   - Computes extragalactic excess and residual for each burst.

3. **Full Macquart+2020 / James+2022 likelihood + 3D void-path fit**
   - Exact 3D ray-sphere void chord lengths \(L_{\rm void}\) from SDSS DR7 VoidFinder, DESIVAST DR1, and 2M++ VIDE maps.
   - Forward model fit, profile likelihood over \(\beta_v\), PIT goodness-of-fit, cosmological-friction sensitivity check (\(\Omega_{\rm orb} = 0.02\)), and conflict-sensitivity analysis.
   - Explicitly noted in the code: *“nothing here is a Superblock prediction”* — this is an observational residual test.

### Key Equations

**Baseline residual:**

\[
D = {\rm DM}_{\rm obs} - {\rm DM}_{\rm MW,ISM}, \qquad
B = 855\, z_{\rm host} + 50, \qquad
r = D - B
\]

**Variable / function key:**

- \(D\): extragalactic dispersion measure excess (observed DM minus Milky Way ISM model NE2001), units \(\mathrm{pc\,cm^{-3}}\).
- \({\rm DM}_{\rm obs}\): observed dispersion measure of the FRB.
- \({\rm DM}_{\rm MW,ISM}\): Galactic interstellar medium contribution (NE2001 model).
- \(B\): linear Macquart-style intergalactic medium (IGM) baseline plus a fixed \(50\,\mathrm{pc\,cm^{-3}}\) offset that approximately lumps Milky Way halo + average host contributions.
- \(z_{\rm host}\): spectroscopic redshift of the host galaxy (independent of DM).
- \(r\): raw DM residual in \(\mathrm{pc\,cm^{-3}}\).
- Uncertainty (quadrature): \(\sigma = \sqrt{(0.2 \cdot 855\sqrt{z})^2 + (0.2\,{\rm DM}_{\rm ISM})^2 + (50/(1+z))^2 + \sigma_{\rm DM}^2}\).

**Forward model used in the full likelihood:**

\[
{\rm DM}_{{\rm exc},i} = \langle{\rm DM}_{\rm cosmic}\rangle(z_i)\,\Delta + {\rm DM}_{{\rm MW,halo},i} + \frac{{\rm DM}_{{\rm host},i}}{1+z_i} + \beta_v\, L_{{\rm void},i}
\]

**Variable / function key:**

- \(\langle{\rm DM}_{\rm cosmic}\rangle(z) = K f_d \chi_e \int_0^z \frac{1+z'}{E(z')}\,dz'\): mean cosmic IGM dispersion measure.
  - Planck 2018 cosmology: \(H_0 = 67.36\), \(\Omega_m = 0.315\).
  - \(f_d = 0.844\), \(\chi_e = 7/8\).
- \(\Delta\): IGM fluctuation factor drawn from the Macquart+2020 distribution (\(\alpha = \beta = 3\), \(\sigma = F/\sqrt{z}\), \(\langle\Delta\rangle = 1\)).
- \({\rm DM}_{{\rm host},i}\): rest-frame host contribution (log-normal population parameters \(\mu_{\rm host}\), \(\sigma_{\rm host}\)).
- \({\rm DM}_{{\rm MW,halo},i}\): Milky Way halo contribution (normal around YT2020 or \(50\,\mathrm{pc\,cm^{-3}}\) value).
- \(L_{{\rm void},i}\): comoving path length (Mpc) of the sightline through cosmic voids.
- \(\beta_v\): fitted extra DM per comoving Mpc of void path (observational parameter; Template E).
- \(i\): index of the individual FRB.

Sightlines are classified relative to foreground voids into: `void_center`, `boundary_cross`, `filament`, `outside_footprint`.

### Expected Outputs

Primary deliverable:  
`artifacts/superblock_residuals/FRB_DM_<timestamp>.json`

Contents typically include:
- `catalog_source`, `n_bursts`, `z_range`, `path_mix`, `path_stats`, `contrasts`
- Per-burst `rows` table
- `upgrade` dictionary with fit results (null vs free \(\beta_v\)), \(\Delta\chi^2\), \(p\)-value, profile likelihood, PIT goodness-of-fit (`gof_before` / `gof_after_free`), Spearman correlation, friction sensitivity, and conflict sensitivity.

### Why the Log Ends After the Header

With the chosen options the pipeline:
- May need to fetch/build the merged host-\(z\) catalog and three void maps if they are not already cached in `datasets/frb/`.
- Then performs a numerical Macquart likelihood + 17-point \(\beta_v\) profile scan + friction refit + conflict checks.

The summary block is written only at the end of a successful run. An abruptly terminated log after the header most commonly indicates:
- The process was still running (network fetch or optimizer).
- An unhandled exception or kill occurred before the final JSON was written.
- A stall while waiting on a remote archive download.

**Recommendation:** Check whether any `artifacts/superblock_residuals/FRB_DM_*.json` file was produced around 2026-12-26 12:06 UTC, or re-run after ensuring datasets are locally cached via “Pull Datasets from Open Archives”.

## Relation to Superblock / Tau-Superblock Theory

The current FRB_DM path analysis is deliberately observational and does **not** embed Superblock predictions. Earlier conceptual notes in the TauSuperblock repository treated DM residuals as possible domain-wall “tolls” or \(\Phi_7\) crossings. Those ideas remain available for future model extensions once a stable observational residual catalog exists.

---

*Generated 2026-12-26 from analysis of the provided run log and inspection of the research-tool FRB_DM implementation.*
