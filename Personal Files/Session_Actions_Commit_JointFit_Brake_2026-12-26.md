# Session Actions 2026-12-26: Commit, Joint DESI+SN+Planck Capability, and Ruling-12 Brake Status
**Date:** 2026-12-26  
**User:** William Brown (Grody Turdmongerson / @t98817)  
**Context:** Tau-Superblock residual-engine follow-up

## 1. Personal Files Notes Committed and Pushed

All untracked Personal Files notes (FRB_DM series, DESI DR2 scan, and the prior Duda LdGS note) have been committed, merged with origin/main, and pushed.

- Notes commit: `26dc32b` (“Add 2026-12-25/26 session notes (Duda LdGS, FRB_DM, DESI DR2)”)
- Merge commit: `72a76d1` (clean merge of origin/main `94a1aac`)
- Push confirmed: `94a1aac..72a76d1 main -> main` on George-Jumble/TauSuperblock  
  Live tip: `72a76d128bf723c0d490aaf37adf68645ba5fa4d`

## 2. Joint DESI+SN+Planck Comparison — Already Available

The curses research tool already contains a joint fit.

- **Menu path:** `DESI_BAO` → **Joint DESI+SN+Planck Fit**
- **Data sets:**
  - DESI DR2 BAO: full 13-point ALL_GCcomb vector + 13×13 Gaussian covariance
  - Supernovae: Pantheon+SH0ES (STAT+SYS covariance, z_HD > 0.01, M_B analytically marginalized)
  - Planck 2018 compressed CMB: Chen+2019 (R, ℓ_A, ω_b) distance priors + automatic DESI DR2 (θ_*, ω_b, ω_bc) cross-check
- **Output:** `artifacts/superblock_residuals/DESI_BAO_*.json` containing `desi_only`, `joint`, and `joint_desi_theta_crosscheck` tables

The joint comparison can be run directly from the existing menu on the research-tool installation.

## 3. Ruling-12 Brake Form and χ²_SB Status

The ruling-12 brake (`brake="L2a4_minus_fixed"`) enters the physical-density Friedmann equation as:

\[
\Delta\bigl(h^{2}E^{2}(z)\bigr)_{\rm ruling-12}
= -\,\Omega_{\rm orb}\,h^{2}\left(\frac{L(a,a_c)}{L(1,a_c)}\right)^{2}a^{-4}
\]

**Variable / function key**
- \(\Omega_{\rm orb}=0.02\): fixed orbital angular-momentum friction budget.
- \(h=H_0/(100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})\): dimensionless Hubble parameter.
- \(a=(1+z)^{-1}\): scale factor.
- \(a_c=(1+z_{\rm coll})^{-1}\), \(z_{\rm coll}=0.6\): collapse scale.
- \(L(a,a_c)\): envelope angular-momentum growth profile (gives \(\propto a^{-4}\) scaling after collapse), normalized to 1 today.
- Paired with the ledger dark-energy shape \((1-F_\eta)+F_\eta\,s_\eta(z)\).
- \(F_\eta\): spin-down dark-energy ledger fraction (still free in current fits, \(0\le F_\eta\le 1\)).

**χ²_SB status**
Even with the ruling-12 form and \(\Omega_{\rm orb}=0.02\) locked, the engine still fits \(F_\eta\) (plus background parameters).  
`DESI_BAO` is hard-assigned to Template E, which forces `chi2_SB = None` so free-parameter fits are never presented as zero-parameter Superblock predictions.

A true zero-parameter χ²_SB requires:
- locking the remaining free parameters (including a certified early-universe r_d from a Boltzmann run), and
- adding a dedicated scoring branch outside the Template E `chi2_SB = None` guard.

## Next Steps Available

- Run the existing **Joint DESI+SN+Planck Fit** menu action to obtain the joint comparison tables.
- Decide whether to lock the remaining parameters of the ruling-12 brake and add a zero-parameter scoring path for a proper χ²_SB evaluation.

---

*Generated 2026-12-26 after completing the requested commit, capability check, and brake-form confirmation.*
