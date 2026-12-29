# Locking the Spin-Down Dark-Energy Fraction to the Ansatz-A Prime Matter Share

**Published status:** Published on Zenodo on 28 December 2026 as standalone strict 4D version 1, in the [Superblock Cosmology community](https://zenodo.org/communities/tau-superblock/). [Zenodo record 25727686](https://zenodo.org/records/25727686), DOI [10.5281/zenodo.25727686](https://doi.org/10.5281/zenodo.25727686).

**Versioning rule (author ruling, 14 December 2026):** When a Superblock note or draft supersedes published material, derive its version number from the current published version of that material (check Zenodo first), e.g. notes on top of published v4 are v4.1, v4.2…, and the next published version is v5. This archive copies published v1. Subsequent notes on top of this v1 are v1.1, v1.2…, and the next published version is v2. All assistants must follow this rule.

**Archive note (29 December 2026):** This is a searchable transcription of the published paper. The exact published [PDF](Superblock_DESI_DR2_Locked_Feta_and_Corpus_Update_v1_2026-12-28_1407_EST.pdf) and its [LaTeX source](Superblock_DESI_DR2_Locked_Feta_and_Corpus_Update_v1_2026-12-28_1407_EST.tex) are stored beside it. Original pre-publication wording, such as "review draft" and "Nothing has been uploaded anywhere yet", is preserved below for fidelity and is superseded by the published status above.

**Author:** William Brown (Wylde), ORCID [0009-0004-1762-5792](https://orcid.org/0009-0004-1762-5792)  
**Date:** 28 December 2026

## Abstract

- **On 28 December 2026 the author ruled that the fraction $F_{\eta}$ of present-day dark energy carried by the rotational spin-down channel is locked to the Prime domain’s actual share of total matter under locked Ansatz A, $F_{\eta} = f_{\text{Prime},m} = 1/(1+R_{\text{SB}}) = 1/6.4015 \approx 0.156213$, with $R_{\text{SB}} = 5.4015$. This fraction is paired with the flat $\Phi_{7}$ lid floor $(1-F_{\eta})$, the fixed orbital-friction brake $\Omega_{\text{orb}} = 0.02$ in the ruling-12 form $(-L^{2}a^{-4})$, and $F_{Q} = 0$. Because $F_{\eta}$ is no longer fitted, the locked model has $k = 3$ free parameters, the same number as flat $\Lambda$CDM. On the joint likelihood of DESI DR2 baryon acoustic oscillations, Pantheon+SH0ES supernovae and the Chen, Huang**: Wang (2019) compressed Planck 2018 distance priors ($N = 1606$), the locked model gives $\chi^{2} = 1410.5535$, against $1420.7844$ for flat $\Lambda$CDM, so $\Delta\chi^{2} = \Delta\mathrm{AIC} = \Delta\mathrm{BIC} = -10.2309$. The locked value lies $-0.61\sigma$ from the free-$F_{\eta}$ optimum ($F_{\eta} = 0.17606$), only $+0.3641$ in $\chi^{2}$ above it. With DESI DR2 alone the locked row gives $\chi^{2} = 7.1369$ ($k = 2$), $\Delta\chi^{2} = -3.1454$, although DESI alone prefers a free $F_{\eta} = 0.2443$. A CAMB 2.0.5 run at the locked best-fit background reproduces the engine’s calibrated sound horizon $r_{d}$ to $-7.8$ ppm. The acoustic-scale comparison is reported with a separation between the engine’s calibration offsets and the late-time distance shift produced by the Superblock ledger itself. CAMB checks only the standard background and sound-horizon calibration; a full Planck TT/TE/EE+lensing $C_{\ell}$ likelihood has not been run. The paper also records the hierarchical R2 sound-horizon fix (`8f639aa`), keeps the separate fixed-background R2 diagnostic distinct from the locked joint fit, lists every parameter that is still fitted, and summarises the corpus additions of 24–28 December 2026.

**Document status.** Review draft for the author. This PDF has *not* been uploaded to Zenodo; upload as an unpublished draft will happen only after the author affirms the text, and publication only after a separate confirmation.

**Versioning rule (author ruling, 14 December 2026).** When a Superblock note or draft supersedes published material, its version number is derived from the current published version of that material, checked on Zenodo first. This document is a **new standalone version 1**. Subsequent draft notes written on top of this v1 are numbered v1.1, v1.2, and so on, and the next published version is v2.

**Supersession.** This v1 supersedes the retired 5D-era June 2026 DESI evaluation record [10.5281/zenodo.20732543](https://doi.org/10.5281/zenodo.20732543) (17 June 2026). Rationale for retirement: that record derived the evolving dark-energy behaviour from a five-dimensional Einstein–Kaluza–Klein action with a compact fifth dimension and a static Casimir pressure. That metric package is hard-rejected in the live corpus. The live framework is strictly four-dimensional: six co-located $3{+}1$D domains, the clock-derived floor, residual-angular-momentum gravity, and the orbital cosmological friction $\Omega_{\text{orb}} = 0.02$. The retired record is kept for provenance only and is not a basis for version numbering.

**Community check (28 December 2026, read-only).** The newest record in the Superblock Cosmology community is the corpus update for 19–23 December 2026, [10.5281/zenodo.25570065](https://doi.org/10.5281/zenodo.25570065) (concept 25570064, v1). No community record yet reflects the 24–28 December 2026 additions summarised in Section 7. Community: https://zenodo.org/communities/tau-superblock/.

**Code provenance.** `George-Jumble/research-tool` commit `6e2ff22` (locked $F_{\eta} = 1/(1+R_{\text{SB}})$ ruling-12 row, $k = 3$); `George-Jumble/TauSuperblock` commit `8f639aa` (sound-horizon integral fix in the hierarchical R2 module). Boltzmann check: CAMB 2.0.5.

## Scope and relation to earlier records

This paper does three things. First, it records the explicit author ruling of 28 December 2026 that locks $F_{\eta}$. Second, it reports the numerical evaluation of that locked model against DESI DR2, Pantheon+SH0ES and Planck 2018, together with an independent CAMB 2.0.5 background check. Third, it summarises the additions to the Superblock corpus made between 24 and 28 December 2026, continuing from the corpus update for 19–23 December 2026 (record 25570065).

Everything here is strictly four-dimensional. The retired five-dimensional constructions of the June 2026 DESI record are not used. The only mass floor used is the live locked value $$\Delta = m_{\pi^{\pm}}\cdot\frac{7}{\pi} \approx 310.986~\text{MeV}.$$

**Variable / symbol key.** $\Delta$: clock-derived mass floor; $m_{\pi^{\pm}}$: charged-pion mass; $7/\pi$: residual-angular-momentum counting factor on the half-bounce. A stale line of $313.1$ MeV still appears in the repository file `CORPUS.md`; it is not used here.

**Plain-language explanation.** This is a review copy of a new, standalone first version of a paper. It replaces an older June 2026 DESI paper that used a five-dimensional picture the project has since dropped. Nothing has been uploaded anywhere yet.

## Explicit author ruling (28 December 2026): locking $F_{\eta}$

The author ruled explicitly that the actual matter share of the Prime domain under locked Ansatz A fixes the spin-down fraction: $$F_{\eta} \;=\; f_{\text{Prime},m} \;=\; \frac{1}{1+R_{\text{SB}}} \;=\; \frac{1}{1+5.4015} \;=\; \frac{1}{6.4015} \;\approx\; 0.156213 .
$$

**Variable / symbol key.** $R_{\text{SB}} = 5.4015$: locked Ansatz-A ratio of hidden-domain matter to Prime-domain matter; $f_{\text{Prime},m}$: Prime’s share of the total matter across the six co-located domains; $F_{\eta}$: fraction of present-day dark energy carried by the Prime rotational spin-down channel.

The locked fraction enters the dark-energy ledger together with the flat $\Phi_{7}$ lid floor and the ruling-12 brake. In the physical-density form used by the fit engine, the ruling-12 brake contributes $$\Delta\!\left(h^{2}E^{2}(z)\right)_{\text{ruling-12}} \;=\; -\,\Omega_{\text{orb}}\,h^{2}\left(\frac{L(a,a_{c})}{L(1,a_{c})}\right)^{2}a^{-4},
$$

**Variable / symbol key.** $\Omega_{\text{orb}} = 0.02$: fixed orbital/rotational angular-momentum friction budget; $h = H_{0}/(100~\text{km\,s}^{-1}\text{Mpc}^{-1})$; $E(z) = H(z)/H_{0}$; $a = (1+z)^{-1}$: scale factor; $a_{c} = (1+z_{\text{coll}})^{-1}$ with $z_{\text{coll}} = 0.6$: collapse scale; $L(a,a_{c})$: envelope angular-momentum profile, normalised so that the bracket equals 1 today.

and the dark-energy ledger shape is $$\rho_{\text{DE}}(z)/\rho_{\text{DE}}(0) \;=\; (1 - F_{Q} - F_{\eta}) + F_{\eta}\,e_{\eta}(z) + F_{Q}\,s_{Q}(z;p), \qquad e_{\eta}(z) = \left(\frac{L}{L_{0}}\right)^{2}a^{-2},
$$

**Variable / symbol key.** $F_{Q}$: fraction assigned to the gradual $Q$-release channel, set to $F_{Q} = 0$ in the locked row; $s_{Q}(z;p)$: gradual-release shape with fixed exponent $p = 2.75$; $e_{\eta}(z)$: spin-down shape, equal to 1 today; $L/L_{0}$: envelope angular momentum relative to today; $(1-F_{\eta})$: flat $\Phi_{7}$ lid floor when $F_{Q} = 0$.

The ruling therefore fixes four things at once: $F_{\eta} = 0.156213$, $F_{Q} = 0$, $\Omega_{\text{orb}} = 0.02$ in the ruling-12 brake form, and $z_{\text{coll}} = 0.6$. It also settles the earlier bookkeeping ambiguity between equal wall shares and matter-weighted shares, because it uses the already locked Ansatz-A ratio rather than an equal-share assumption. The cosmological friction from orbital and rotational angular momenta is kept in every expansion-history evaluation reported below.

**Plain-language explanation.** The author decided that one number which used to be adjusted to fit the data, the share of today’s dark energy that comes from the spin-down of rotation, is now fixed by the theory itself. It equals the fraction of all matter that sits in our own ("Prime") domain, about 15.6 percent. Because that number is no longer adjustable, the Superblock model now has exactly as many adjustable numbers as the standard cosmological model, which makes the comparison fair.

## Joint DESI DR2 + Pantheon+SH0ES + Planck 2018 evaluation

### Data and likelihood

The joint likelihood has $N = 1606$ data points:

- DESI DR2 baryon acoustic oscillations: the 13-point combined-tracer (ALL GCcomb) vector with its full $13\times 13$ covariance .

- Pantheon+SH0ES supernovae: 1590 supernovae with $z_{\text{HD}} > 0.01$, the full statistical-plus-systematic covariance, and the absolute magnitude $M_{B}$ analytically marginalised .

- **- Planck 2018: the three compressed distance priors $(R, \ell_{A}, \omega_{b})$ of Chen, Huang**: Wang (2019), derived from Planck 2018 TT,TE,EE+lowE .

The model comparison is computed with the information criteria $$\mathrm{AIC} = \chi^{2} + 2k, \qquad \mathrm{BIC} = \chi^{2} + k\ln N,
$$

**Variable / symbol key.** $\chi^{2}$: total chi-squared of the joint likelihood; $k$: number of free fitted parameters; $N = 1606$: number of data points; $\Delta$ values are relative to flat $\Lambda$CDM.

### Joint results

- **L4.3cmrrrrrrr Model**: $\chi^{2}$ | $k$ | $\Delta\chi^{2}$ | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ | $H_{0}$ | $\Omega_{m,\text{clust}}$
- **Flat $\Lambda$CDM**: 1420.7844 | 3 | — | — | — | 68.36 | 0.3015
- **CPL $w_{0}w_{a}$**: 1413.3840 | 5 | $-7.4004$ | $-3.4004$ | $+7.3626$ | 67.58 | 0.3106
- **Ruling 12, free $F_{\eta}$ $(=0.17606)$**: 1410.1894 | 4 | $-10.5950$ | $-8.5950$ | $-3.2135$ | 67.57 | 0.3121
- ****Ruling 12, locked** $\boldsymbol{F_{\eta} = 1/(1+R_{\text{SB}})}$ $(=0.156213)$**: **1410.5535** | **3** | $\mathbf{-10.2309}$ | $\mathbf{-10.2309}$ | $\mathbf{-10.2309}$ | **67.87** | **0.3096**

The locked best fit is $H_{0} = 67.8709~\text{km\,s}^{-1}\text{Mpc}^{-1}$, $\omega_{b} = 0.022385$, $\omega_{cb} = 0.141976$, $\Omega_{m,\text{clust}} = 0.30961$, and $r_{d} = 147.183$ Mpc. Its chi-squared splits into BAO $8.3327$, supernovae $1402.1035$, and compressed CMB $0.1173$. For comparison, flat $\Lambda$CDM splits into $12.0941$, $1405.7531$ and $2.9372$.

The one-dimensional profile of the free $F_{\eta}$ in the ruling-12 row has its minimum at $F_{\eta} = 0.17606$ with $\chi^{2} = 1410.1894$. The $\Delta\chi^{2} = 1$ interval is $0.17606\,(+0.03384/-0.03266)$, that is $[0.14340,\,0.20990]$. The locked value $0.156213$ lies $-0.61\sigma$ from the free optimum on the lower side, and only $+0.3641$ in $\chi^{2}$ above it. It is therefore well inside the $1\sigma$ margin.

Because the locked row has the same $k = 3$ as flat $\Lambda$CDM, its improvement is not reduced by any parameter penalty: $\Delta\chi^{2} = \Delta\mathrm{AIC} = \Delta\mathrm{BIC} = -10.2309$. The phrase "no extra free parameter beyond flat $\Lambda$CDM" is the accurate description. $H_{0}$, $\omega_{b}$ and $\omega_{cb}$ are still fitted, as they are in flat $\Lambda$CDM (Section 4).

### DESI DR2 alone

- **L6.2cmrrrrr Model**: $\chi^{2}$ | $k$ | $\Delta\chi^{2}$ | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$
- **Flat $\Lambda$CDM**: 10.2823 | 2 | — | — | —
- **CPL $w_{0}w_{a}$**: 5.6184 | 4 | $-4.6639$ | $-0.6639$ | $+0.4660$
- **Ruling 12, free $F_{\eta}$ ($=0.2443$)**: 5.9869 | 3 | $-4.2954$ | $-2.2954$ | $-1.7305$
- **Ruling 12, locked $F_{\eta} = 0.156213$**: 7.1369 | 2 | $-3.1454$ | $-3.1454$ | $-3.1454$

DESI DR2 alone still prefers the locked model over flat $\Lambda$CDM, but it prefers a larger free value, $F_{\eta} = 0.2443$. The joint result is therefore driven by the combination of the BAO, supernova and compressed CMB data, not by DESI alone. This is stated so that the DESI-only preference is not hidden.

### Template E status

The DESI BAO residual action remains assigned to Template E, the observational-residual template, so its $\chi^{2}_{\text{SB}}$ output stays `None`. The locked $k = 3$ row is scored in the joint model-comparison table only. A dedicated zero-parameter $\chi^{2}_{\text{SB}}$ scoring branch outside the Template E guard has not been added.

**Plain-language explanation.** Using real DESI, supernova and Planck data together, the Superblock model with the locked 15.6 percent value fits better than the standard model by about 10.2 points of chi-squared. Because both models now have the same number of adjustable settings, the usual penalties for extra settings do not reduce that advantage. The locked value is also close to the value the data would pick on their own, well within the error bar. DESI by itself leans toward a somewhat larger value, but still prefers the locked model over the standard one.

## Parameters still fitted: recall inventory

This section is the recall list requested by the author: what is locked, what is still fitted, and what remains open.

- **L3.6cmL4.6cmX Category**: Quantity | Status in this paper
  

- **Ansatz-A ratio**: $R_{\text{SB}} = 5.4015$ | Locked
- **Spin-down fraction**: $F_{\eta} = 1/(1+R_{\text{SB}}) = 0.156213$ | Locked by the 28 December 2026 ruling
- **Orbital friction**: $\Omega_{\text{orb}} = 0.02$ | Locked; ruling-12 brake form $(-L^{2}a^{-4})$
- **Gradual-release fraction**: $F_{Q} = 0$ | Locked in the locked row
- **Collapse scale**: $z_{\text{coll}} = 0.6$ | Fixed (not fitted)
- **Mass floor**: $\Delta = m_{\pi^{\pm}}\cdot 7/\pi \approx 310.986$ MeV | Locked live value
- **Neutrino mass**: $\textstyle\sum m_{\nu} = 0.06$ eV | Fixed standard value
  

- **Hubble constant**: $H_{0}$ (equivalently $h$) | Fitted; best fit $67.8709~\text{km\,s}^{-1}\text{Mpc}^{-1}$
- **Baryon density**: $\omega_{b}$ | Fitted; best fit $0.022385$
- **Baryon + cold dark matter density**: $\omega_{cb}$ | Fitted; best fit $0.141976$
- **Supernova absolute magnitude**: $M_{B}$ | Analytically marginalised (not counted in $k$)
  

- **Spin-down fraction**: $F_{\eta}$ | Still free in all other Superblock rows (free ruling-12 optimum $0.17606$)
- **Gradual-release fraction**: $F_{Q}$ | Fitted in the auxiliary row "lid+$Q$+$\eta$+brake"
- **Release exponent**: $p$ | Held at $2.75$ in that auxiliary row; not independently tested here
- **Brake amplitude**: $\omega_{\text{fr}}$ | Fitted in the auxiliary fitted-brake rows ($-a^{-3}$)
- **CPL parameters**: $w_{0}$, $w_{a}$ | Fitted only in the CPL reference row
- **Brake form**: ruling-12 $-L^{2}a^{-4}$ vs. $a^{-3}$ forms | Ruling-12 form used; the 26 December notes still list the brake form as an open author flag
- **Full CMB likelihood**: Planck TT/TE/EE+lensing $C_{\ell}$ | Not yet run
- **Growth of structure**: perturbation-level $f\sigma_{8}$ | Not yet tested
- **Early-universe certification**: Boltzmann treatment of the brake at recombination | Background-level CAMB check only (Section 5)
- **Template E score**: $\chi^{2}_{\text{SB}}$ | Remains `None`

**Plain-language explanation.** This table is the checklist to come back to later. Part (a) lists the numbers that are fixed by the theory. Part (b) lists the three numbers that are still adjusted to the data in the locked model, the same three that the standard model adjusts, plus one supernova calibration that is handled mathematically. Part (c) lists things that are still adjustable in other model variants, or checks that have not yet been done, such as the full Planck map analysis and the growth of cosmic structure.

## CAMB 2.0.5 sound-horizon and background verification

CAMB 2.0.5 was run at the locked best-fit background, with the same settings used for the earlier check at the free-$F_{\eta}$ background: $H_{0} = 100h$, $\omega_{b}$, $\omega_{c} = \omega_{cb} - \omega_{b}$, $\sum m_{\nu} = 0.06$ eV, $\Omega_{k} = 0$, $N_{\text{eff}} = 3.046$, $T_{\text{CMB}} = 2.7255$ K. The full-precision locked best fit is $h = 0.67870930796$, $\omega_{b} = 0.02238495908$, $\omega_{cb} = 0.14197602470$. CAMB computes a standard $\Lambda$CDM background. It does not contain the Superblock ledger or brake, so the comparison tests the engine’s standard background and sound-horizon calibration, plus the size of the late-time Superblock modification of the distance to last scattering.

The engine reports calibrated quantities. Its calibration constants are fixed once at the Planck 2018 fiducial: $r_{d} = 147.09$ Mpc and $100\,\theta_{*} = 1.04110$, and $\ell_{A} = 301.4707$ at the Planck TT,TE,EE+lowE best fit. The engine uses the Hu–Sugiyama and Eisenstein–Hu fitting formulae for $z_{*}$ and $z_{d}$. CAMB’s derived $D_{A*}$ is the comoving distance to last scattering in Gpc; it is compared directly with the engine’s $D_{M}(z_{*})$. The shift parameter and acoustic scale on the CAMB side are $$R = \sqrt{\omega_{m,\text{clust}}}\;\frac{100\,D_{M}(z_{*})}{c}, \qquad \ell_{A} = \pi\,\frac{D_{M}(z_{*})}{r_{*}},
$$

**Variable / symbol key.** $R$: CMB shift parameter; $\ell_{A}$: acoustic scale; $\omega_{m,\text{clust}} = \omega_{cb} + \omega_{\nu,0}$: physical clustering matter density including the neutrino density today; $D_{M}(z_{*})$: comoving distance to last scattering; $r_{*}$: comoving sound horizon at last scattering; $c$: speed of light.

| Quantity             | Engine SB | Engine $\Lambda$CDM | CAMB 2.0.5 | SB vs CAMB (ppm) | $\Lambda$CDM vs CAMB (ppm) |
|:---------------------|----------:|--------------------:|-----------:|-----------------:|---------------------------:|
| $r_{d}$ (Mpc)        | 147.18297 |           147.18297 |  147.18412 |          $-7.84$ |                    $-7.84$ |
| $100\,\theta_{*}$    | 1.0411286 |           1.0421595 |  1.0421880 |        $-1016.5$ |                    $-27.4$ |
| $D_{M}(z_{*})$ (Mpc) | 13881.859 |           13868.128 |  13867.685 |        $+1022.1$ |                    $+31.9$ |
| $R$                  |  1.748709 |            1.746979 |   1.746923 |        $+1022.1$ |                    $+31.9$ |
| $\ell_{A}$           |  301.4523 |            301.1541 |   301.4420 |          $+34.0$ |                   $-955.2$ |

CAMB 2.0.5 comparison at the locked background. "Engine SB" is the locked Superblock background. "Engine $\Lambda$CDM" is the engine run with the same $h$, $\omega_{b}$, $\omega_{cb}$ but a flat $\Lambda$CDM expansion history, which isolates the calibration from the late-time ledger.

Reading Table 1:

- **Sound horizon.** The engine’s $r_{d}$ is identical for the Superblock and $\Lambda$CDM backgrounds at these parameters (the early-universe brake is negligible, see below) and agrees with CAMB to $-7.84$ ppm. For reference, the same comparison gives $+33.0$ ppm at the joint $\Lambda$CDM best fit, $-5.52$ ppm at the free-$F_{\eta}$ ruling-12 best fit, and $-18.6$ ppm at the Planck 2018 fiducial.

- **Calibration of the engine’s $\Lambda$CDM background.** At the same densities, the engine’s $\Lambda$CDM $100\,\theta_{*}$, $D_{M}(z_{*})$ and $R$ agree with CAMB at the level of 27–32 ppm.

- **Late-time ledger effect.** The locked Superblock background changes $D_{M}(z_{*})$ by $+990$ ppm relative to the engine’s own $\Lambda$CDM background at the same densities, because the ledger and brake modify the expansion history at low redshift, which enters the integral out to $z_{*}$. This is a real model effect, not a calibration error. It moves $100\,\theta_{*}$ by $-989$ ppm and $\ell_{A}$ by $+990$ ppm relative to the engine $\Lambda$CDM background. At the free-$F_{\eta}$ best fit this late-time shift was much smaller, which is why the earlier free-$F_{\eta}$ comparison gave about $-2.1$ ppm in $100\,\theta_{*}$.

- **Acoustic scale $\ell_{A}$.** The engine’s reported $\ell_{A}$ carries its own calibration and differs from CAMB’s $\pi D_{M}(z_{*})/r_{*}$ by about $-955$ ppm even for the $\Lambda$CDM background. The $+34.0$ ppm agreement for the Superblock background is therefore partly a cancellation between that offset and the late-time ledger shift, and should not be read as a calibration accuracy of 34 ppm.

**Brake perturbation at recombination.** The fractional contribution of the ruling-12 brake to $h^{2}E^{2}(z)$ was evaluated at the locked background. As coded, the envelope table ends at $a = 10^{-3}$ ($z \approx 999$), so the coded brake shape is zero at $z = 1060$ and $z = 1090$. Continuing the envelope with a log–log extrapolation of $L(a)$ below $a = 10^{-3}$ (slope $1.3205$) gives $$\frac{\Delta\!\left(h^{2}E^{2}\right)_{\text{ruling-12}}}{h^{2}E^{2}(z)} \;=\; -3.31\times 10^{-7}\ (z = 1060), \qquad -3.14\times 10^{-7}\ (z = 1090).
$$

**Variable / symbol key.** $\Delta(h^{2}E^{2})_{\text{ruling-12}}$: brake term of Eq. [eq:brake]; $h^{2}E^{2}(z)$: total physical-density expansion term of the locked model at redshift $z$.

The total difference between the locked model and the $\Lambda$CDM background at the same densities is $-1.65\times 10^{-10}$ at $z = 1060$ and $-1.51\times 10^{-10}$ at $z = 1090$. The early universe is therefore effectively standard, and the sound horizon is not materially changed by the brake.

**Limitation.** CAMB checks the standard background and sound-horizon calibration only. A full Planck TT/TE/EE+lensing $C_{\ell}$ likelihood has not been run, and the compressed priors assume standard early-universe physics. The joint scores in Section 3 are therefore not yet certified by a full CMB likelihood.

**Plain-language explanation.** An independent, widely used cosmology code (CAMB) was run with the same densities as the locked Superblock best fit. It confirms the sound horizon, the ruler length used by the BAO measurements, to about 8 parts per million. The angle of the CMB acoustic peaks differs by about one part in a thousand, but that difference comes from the Superblock model’s own late-time expansion history changing the distance to the early universe, not from an error in the calculation. The rotational friction is negligible at the time of recombination. The full Planck likelihood, which compares the detailed CMB maps, has still not been run.

## Hierarchical R2 sound-horizon fix and the separate fixed-background diagnostic

Commit `8f639aa` of `George-Jumble/TauSuperblock` corrected the sound-horizon integral in the hierarchical R2 module: it uses the exact physical photon density $\omega_{\gamma}$, evaluates $\theta_{*}$ at $z_{*} = 1089.92$ with $r_{s}(z_{*})$, and supports the NumPy 2.x trapezoid function. Before the fix, the reference $\Lambda$CDM value of $\chi^{2}_{\theta_{*}}$ was $8333.71$. After the fix it is $4.95$.

The R2 subcommand is a separate fixed-background diagnostic. It holds $F_{\eta} = 0.26$, $F_{\Lambda} = 0.36$ and $p = 1.5$, uses a different brake term from the ruling-12 form, evaluates supernovae on 7 representative diagonal Pantheon+ bins, and uses the Planck $\theta_{*}$ prior as an approximate Gaussian. After the fix it gives:

| Component                      |      R2 | $\Lambda$CDM | Difference |
|:-------------------------------|--------:|-------------:|-----------:|
| DESI DR2 BAO (full covariance) |  159.16 |        29.87 |  $+129.29$ |
| Supernovae (7 diagonal bins)   | 1526.20 |      1569.83 |   $-43.62$ |
| $\chi^{2}_{\theta_{*}}$        |  983.45 |         4.95 |  $+978.50$ |
| Total                          | 2668.82 |      1604.65 | $+1064.17$ |

Fixed-background R2 diagnostic after `8f639aa`. This is not the locked ruling-12 joint fit.

The fixed-background R2 diagnostic remains $+1064.17$ worse than $\Lambda$CDM in total, with an R2 prediction $100\,\theta_{*} = 1.03138$ and $\chi^{2}_{\theta_{*}} = 983.45$. This diagnostic must not be confused with the locked ruling-12 joint fit of Section 3, which uses the full Pantheon+ covariance, the compressed CMB priors ($0.1173$ for the locked row), $F_{Q} = 0$, and the locked $F_{\eta} = 0.156213$.

**Plain-language explanation.** A calculation error in a separate, simpler test module was fixed, which brought the standard model’s CMB-angle score from an absurd 8334 down to about 5. That simpler test, run with fixed settings, still fits much worse than the standard model. It is a different calculation from the main joint fit reported above, and its poor result does not apply to the locked model.

## Superblock corpus advancement summary (24–28 December 2026)

This summary covers the session notes added after the 23 December 2026 corpus update (record 25570065). It reports what the notes say, without extending their claims.

### 24 December 2026: zero net linking

Two notes, *Observable Result of Zero Net Linking* and *Zero Net Linking Is Not Required to Be Closed for a High-Precision Model*, examine the negative-time mirror $\Theta: z \mapsto r_{M} - z$, which reverses the Hopf linking number, $\Theta\,Q_{\text{Hopf}}\,\Theta^{-1} = -Q_{\text{Hopf}}$. The seam projector $S_{\Sigma} = \tfrac12(I + R_{\Sigma})$ that selects residual spin is closed under this sign flip, so it retains the zero-net-linking subspace. The notes conclude that residual-angular-momentum gravity and the pure-glue mass gap remain compatible with a vanishing average linking number; no additional laboratory signal is required and none is contradicted. Leaving the zero-net-linking sector open does not add or remove a continuous free parameter, and closing it remains an optional, non-locking organisational choice. The 28 December 2026 sync note records that these two notes were pushed to the repository.

### 25 December 2026: spectral triples

The note *Exploration of Spectral Triples in Noncommutative Geometry* is an expository survey of Connes’ spectral triples $(\mathcal{A}, \mathcal{H}, D)$, the Connes distance formula, the reconstruction theorem, the noncommutative torus, matrix geometries, the almost-commutative Standard Model construction, and the spectral action. Its final sections list possible connections to multi-domain constructions as suggestions only. It does not lock any new Superblock result.

### 25 December 2026: Duda’s LdGS programme

The note *Session Analysis: Jarosław Duda’s LdGS Paper* reviews Duda’s Landau–de Gennes–Skyrme working paper, *From a grandparent SO(4) field to neutron stars* , whose file name identifies it as v5.0 (24 December 2026), together with the earlier framework . The note treats LdGS and Superblock as complementary: LdGS offers soliton, energy-integral and gate-verification methods at hadronic and nuclear scales, while Superblock starts from multi-domain geometry and locked scales. It records no conflict with $\Delta \approx 310.986$ MeV, and notes that LdGS uses an adjusted quark mass of about 480 MeV for different purposes. The suggested cross-checks are proposals, not results.

### 26 December 2026: FRB dispersion-measure residuals

Four notes analyse the FRB DM "Analyze DM Residuals by Path" run. After quality cuts, $N = 111$ bursts with spectroscopic host redshifts were kept (111/125). The baseline residual is $$D = \mathrm{DM}_{\text{obs}} - \mathrm{DM}_{\text{MW,ISM}}, \qquad B = 855\,z_{\text{host}} + 50, \qquad r = D - B,
$$

**Variable / symbol key.** $D$: extragalactic dispersion-measure excess ($\text{pc\,cm}^{-3}$); $\mathrm{DM}_{\text{obs}}$: observed dispersion measure; $\mathrm{DM}_{\text{MW,ISM}}$: Milky Way interstellar contribution (NE2001); $B$: linear Macquart-style baseline plus a fixed $50~\text{pc\,cm}^{-3}$ offset; $z_{\text{host}}$: spectroscopic host redshift; $r$: residual.

The engine reported verdict *inconclusive*, $\chi^{2}_{\text{SB}} = \texttt{None}$, and a baseline $\chi^{2}_{\Lambda} = 929.73$. The path-class weighted means were $+125.9 \pm 27.4$ (void centre, $n = 8$), $+141.7 \pm 30.7$ (boundary cross, $n = 6$), $-3.0 \pm 50.8$ (filament, $n = 1$) and $+167.7 \pm 8.9$ (outside footprint, $n = 96$), in $\text{pc\,cm}^{-3}$. The void-centre minus boundary-cross contrast is $-15.8 \pm 41.2$ ($-0.38\sigma$). The full Macquart-type likelihood with a void-path term gave $\beta_{v} = +0.033~\text{pc\,cm}^{-3}\text{Mpc}^{-1}$, $\Delta\chi^{2} = 0.23$, $p = 0.628$, and the PIT goodness of fit improved from $\chi^{2}/N = 8.53$ to $\chi^{2}_{\text{PIT}}/N = 1.16$ (KS $p = 0.706$). The re-examination note concludes that the data disfavour the retired "toll only at catalogued void walls" picture. An isotropic 4D multi-domain or $\Phi_{7}$ contribution remains possible but is currently degenerate with host-galaxy and IGM parameters, and no live 4D equation yet predicts an FRB residual.

### 26 December 2026: DESI DR2 scan and joint fit

The DESI DR2 scan note and the joint DESI+SN+Planck note record the free-parameter comparisons that preceded the 28 December ruling. On the joint likelihood, the ruling-12 row with free $F_{\eta} = 0.176$ gave $\chi^{2} = 1410.19$ ($k = 4$), $\Delta\mathrm{AIC} = -8.59$, $\Delta\mathrm{BIC} = -3.21$. The $+a^{-3}$ dust form was strongly disfavoured ($\Delta\chi^{2} = +149.47$) and the $-a^{-3}$ (11–17) form was disfavoured ($\Delta\chi^{2} = +62.76$). The notes state that Template E kept $\chi^{2}_{\text{SB}} = \texttt{None}$, and that a zero-parameter score would require locking $F_{\eta}$. The 28 December ruling supplies that lock.

### 28 December 2026: locked row and sound-horizon fix

The locked $k = 3$ row was added to `research-tool` (commit `6e2ff22`), and the R2 sound-horizon integral was corrected (commit `8f639aa`), as reported in Sections 3 and 6.

### Editorial notes

- The spectral-triples note and the Duda LdGS note carry the header date `2025-12-25`. The content and file dates show that both belong to 25 December 2026; the year is a typographical error.

- The repository file `CORPUS.md` still contains a stale floor line of $313.1$ MeV. The live locked floor used throughout this paper is $\Delta = m_{\pi^{\pm}}\cdot 7/\pi \approx 310.986$ MeV.

- All items above are read in the strict 4D frame. Retired five-dimensional material is mentioned only as retired.

**Plain-language explanation.** Between 24 and 28 December the project added notes showing that zero net topological linking does not spoil its existing precise matches; a survey of a mathematical framework called spectral triples; a review of an outside particle model by Jarosław Duda; an analysis of fast-radio-burst dispersion data that rules out an older "toll at void walls" idea but cannot yet test a Superblock prediction; and the DESI analyses that led to locking the 15.6 percent value. Two notes have a mistyped year in their date header.

## Conclusions

With $F_{\eta}$ locked to $1/(1+R_{\text{SB}}) = 0.156213$, the ruling-12 Superblock model has the same number of free parameters as flat $\Lambda$CDM and improves the joint DESI DR2 + Pantheon+SH0ES + compressed Planck 2018 fit by $10.2309$ in $\chi^{2}$, AIC and BIC. The locked value is within $1\sigma$ of the free optimum. CAMB 2.0.5 confirms the sound-horizon calibration at the locked background to about 8 ppm, while the acoustic-angle differences reflect the late-time ledger and the engine’s own $\ell_{A}$ calibration, as separated in Section 5. Open items remain: the full Planck $C_{\ell}$ likelihood, perturbation-level growth, the brake-form flag, and a dedicated $\chi^{2}_{\text{SB}}$ scoring branch.

**Plain-language explanation.** The locked Superblock model matches the combined data better than the standard model without using any extra adjustable settings. Some important checks are still to be done before this can be called fully confirmed.

## References

1. DESI Collaboration, M. Abdul-Karim et al., *DESI DR2 Results II: Measurements of Baryon Acoustic Oscillations and Cosmological Constraints*, Phys. Rev. D **112**, 083515 (2025), arXiv:2503.14738, doi:10.1103/tr6y-kpc6.
2. D. Brout et al., *The Pantheon+ Analysis: Cosmological Constraints*, Astrophys. J. **938**, 110 (2022), arXiv:2202.04077, doi:10.3847/1538-4357/ac8e04.
3. Planck Collaboration, N. Aghanim et al., *Planck 2018 results. VI. Cosmological parameters*, Astron. Astrophys. **641**, A6 (2020), arXiv:1807.06209, doi:10.1051/0004-6361/201833910.
4. L. Chen, Q.-G. Huang and K. Wang, *Distance priors from Planck final release*, JCAP **02** (2019) 028, arXiv:1808.05724, doi:10.1088/1475-7516/2019/02/028.
5. A. Lewis, A. Challinor and A. Lasenby, *Efficient Computation of Cosmic Microwave Background Anisotropies in Closed Friedmann–Robertson–Walker Models*, Astrophys. J. **538**, 473 (2000), arXiv:astro-ph/9911177, doi:10.1086/309179.
6. J.-P. Macquart et al., *A census of baryons in the Universe from localized fast radio bursts*, Nature **581**, 391 (2020), arXiv:2005.13161, doi:10.1038/s41586-020-2300-2.
7. J. Duda, *From a grandparent SO(4) field to neutron stars*, Zenodo (24 December 2026), file version v5.0, https://zenodo.org/records/25611348, doi:10.5281/zenodo.25611348.
8. J. Duda, *Framework for liquid crystal based particle models*, arXiv:2108.07896 (2021).
9. W. Brown (Wylde), *Corpus Advancement Update (19–23 December 2026)*, Superblock Cosmology, strict 4D, version 1, Zenodo (2026), doi:10.5281/zenodo.25570065.
10. W. Brown, retired 5D-era DESI evaluation record, Zenodo (17 June 2026), doi:10.5281/zenodo.20732543. Superseded by this v1; retained for provenance only.
