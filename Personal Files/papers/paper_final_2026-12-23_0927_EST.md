<!--
Superblock Cosmology (strict 4D) -- Corpus Advancement Update (19-23 Dec 2026)
FINAL MANUSCRIPT (2026-12-23 09:27 EST) -- standalone version 1 corpus-update record (author approved 23 Dec 2026); Zenodo draft only, not published
Standing Versioning Rule (author ruling, 2026-12-14):
  When a Superblock note or draft supersedes published material, derive its
  version number from the current published version of that material (check
  Zenodo first), e.g., notes on top of published v4 are v4.1, v4.2, ..., and
  the next published version is v5. All assistants must follow this rule.
Current Zenodo community check (2026-12-23, zenodo.org/communities/tau-superblock/):
  - Latest overall record: 10.5281/zenodo.25417017 (v1, 2026-12-19)
  - Particle-decay / Phi_7 scrape record: 10.5281/zenodo.25403104 (v1, 2026-12-18)
  - Colour confinement record: 10.5281/zenodo.25207439 (v4, 2026-12-14)
-->

# Corpus Advancement Update (19–23 December 2026): Hopf-Tower Topological Current, Six-Requirement Cosmic-Friction Scrape Scaffold, Lattice-Fixed Stress Ratio, and Dynamical String-Breaking Transfer

**Framework:** Superblock Cosmology, strict 4D (standalone version 1 corpus-update record)  
**Author:** William Brown (Wylde) — Independent | ORCID [0009-0004-1762-5792](https://orcid.org/0009-0004-1762-5792)  
**Date:** 23 December 2026 (09:16 EST)  
**Community:** https://zenodo.org/communities/tau-superblock/

---

## Abstract

This paper records and audits all advancements to the strictly 4D Superblock Cosmology corpus made between 19 December 2026 (following Zenodo record `10.5281/zenodo.25417017`) and 23 December 2026. Every item is explicitly separated into author locks, non-locking technical constructions, and repository audit clarifications. Four main developments are documented: (i) the 21 December 2026 author lock adopting the Lean-verified Hopf-tower topological current $J^\nu_{\mathrm{Hopf}} = \kappa\,\partial_\mu(Q_{\mathrm{Hopf}}\,{}^{*}F^{\mu\nu})$ of Alves da Silva (`10.5281/zenodo.25427265`) as an optional pure-glue current with no new continuous parameters while explicitly deferring any linking rule that forces $Q_{\mathrm{Hopf}} \neq 0$; (ii) the 23 December 2026 non-locking Six-Requirement Cosmic-Friction Scrape Scaffold, which replaces earlier hand-inserted $1/3$ and $\alpha_{\mathrm{total}}$ ansätze with explicit strong and electromagnetic Mirron-floor profiles, Route-2 geometric overlaps ($f_{\mathrm{scrape}} = 0.7205$ half-interval vs. $0.1801$ full-interval), a closed coupled diminution solution, dynamical virtual-partner re-absorption $\eta_{\mathrm{virt}}(x)$, a floor-clock width factorization $\Gamma_{\mathrm{calc}} = (\Delta/2)f_{\mathrm{scrape}}\mathcal{P}_{\mathrm{chan}} \approx 112.03\text{ MeV}$ at $\mathcal{P}_{\mathrm{chan}}=1$, and exact energy closure $E_{\mathrm{init}} = 1200.77\text{ MeV} = E_{\mathrm{final}}$ on $\rho(770)\to\pi^+\pi^-$; (iii) a lattice-QCD calibration of the strong-sector confining stress ratio at $R = r_M = 0.6345\text{ fm}$ ($R_\perp = 0.506 \pm 0.065$, giving $\beta_{\mathrm{bag}} = 0.247 \pm 0.033$ and Requirement #1 sign-flipped $\lambda_{\mathrm{vac}} = -0.328 \pm 0.057$) paired with zero-free-parameter $\mathrm{SU}(3)$ $P$-wave width ratios for $\rho(770)$, $K^*(892)$, and $\phi(1020)$ against PDG 2026 data; and (iv) elimination of the circular laboratory-lifetime input $\tau_{\mathrm{lab}}$ from the conduit transfer law using dynamical lattice-QCD string-breaking distances ($L_{\mathrm{break}} = 1.224$–$1.50\text{ fm}$). All essential 4D locks are preserved, retired 5D metric packages remain hard-rejected, and explicit non-claims are stated: this update does not constitute a first-principles derivation of the Yang–Mills mass gap.

**Plain-language summary:** This paper brings the Superblock Cosmology record up to date with everything accomplished between 19 and 23 December 2026. It keeps a strict wall between settled author rules and exploratory calculations, documents the newly adopted Hopf-tower topological current, summarizes the repaired six-part decay bookkeeping scaffold, fixes the confining stress parameter from published lattice QCD measurements, removes the circular lifetime input using lattice string breaking, and lists every open question honestly without overclaiming.

---

## 1. Summary of Corpus Advances Since 19 December 2026

The most recent published Zenodo deposit in the Superblock Cosmology community (https://zenodo.org/communities/tau-superblock/) prior to this update is record `10.5281/zenodo.25417017` (version 1, 19 December 2026), preceded by the particle-decay and $\Phi_7$ scrape study `10.5281/zenodo.25403104` (version 1, 18 December 2026) and the colour-confinement evaluation `10.5281/zenodo.25207439` (version 4, 14 December 2026). All work reported here operates strictly within the locked four-dimensional frame with six co-located domains ($D_u, D_d, D_c, D_s, D_t, D_b$), the Mirron on slot 8, residual-$L$ gravity matching laboratory $G$, cosmological orbital/rotational angular-momentum friction ($\Omega_{\mathrm{orb}} = 0.02$), floor-only Dynamic Refresh, and hard rejection of retired 5D metric packages.

| Category | Date / Source | Status and Summary |
|---|---|---|
| **Essential Author Locks (preserved)** | Standing 4D corpus (`24148446`, `24766246`, `25207439`) | Clock-derived mass floor $\Delta = m_{\pi^\pm}\cdot 7/\pi \approx 310.986\text{ MeV}$; $r_M = \hbar c/\Delta \approx 0.6345\text{ fm}$; $\tau_{\mathrm{tick}} = 2r_M/c \approx 4.233\times 10^{-24}\text{ s}$; $\Omega_{\mathrm{orb}} = 0.02$ cosmological friction; strict 4D, six co-located domains, Mirron on slot 8; retired 5D metric packages hard-rejected. |
| **New Author Lock** | 21 Dec 2026 (Hopf-tower lock note; `25427265`) | Hopf-tower charges of Alves da Silva adopted as an available optional topological current $J^\nu_{\mathrm{Hopf}} = \kappa\,\partial_\mu(Q_{\mathrm{Hopf}}\,{}^{*}F^{\mu\nu})$ on pure glue with no new continuous parameters; $Q_{\mathrm{Hopf}}=0$ remains admissible; linking rule forcing $Q_{\mathrm{Hopf}} \neq 0$ explicitly deferred. |
| **Non-Locking Technical Advances** | 23 Dec 2026 (Compiled Six-Requirement Scaffold + Secs. 7–9) | Explicit strong/EM Mirron-floor profiles (Req. #1); Route-2 geometric overlaps removing the $1/3$ ansatz (Req. #2); exact coupled diminution solution (Req. #3); dynamical $\eta_{\mathrm{virt}}(x)$ (Req. #4); floor-clock width factorization (Req. #5); exact $\rho(770)\to\pi^+\pi^-$ energy closure (Req. #6); lattice-fixed $\lambda_{\mathrm{vac}}$ / $\beta_{\mathrm{bag}}$ and SU(3) forward ratios (Sec. 8); dynamical string-breaking transfer removing $\tau_{\mathrm{lab}}$ (Sec. 9). |
| **Repository Sync & Audit Clarifications** | 20–23 Dec 2026 (`George-Jumble/TauSuperblock`) | Bidirectional GitHub/Drive catch-up sync completed; all 8 single-line stub files overwritten with full local notes on 23 Dec 2026 (commits `19a6ce8`–`403ec94`); code audit verified that `gw_echo.py` computes a 6-domain centroid-offset quadrupole signature rather than horizon-reflection echoes, preserving zero tidal Love number ($k_2 \equiv 0$). |

**Plain-language summary:** Every piece of new work since 19 December falls into one of three buckets: a single new author lock (adding the Hopf-tower topological current as an optional tool), a set of non-locking physics and math calculations that repair and extend the particle-decay scrape model, and repository housekeeping that replaced eight stub files and confirmed that the gravitational-wave echo module models six-domain quadrupole offsets rather than black-hole surface reflections.

---

## 2. 21 December 2026 Author Lock: Hopf-Tower Topological Current on Pure Glue

On 21 December 2026 the author locked the Hopf-tower construction of Alves da Silva (`10.5281/zenodo.25427265`, which provides Lean-verified integer Hopf-charge structures) into the live 4D Superblock Cosmology corpus as an available, optional topological current on the pure-glue sector:

$$
J^\nu_{\mathrm{Hopf}} = \kappa\,\partial_\mu\bigl(Q_{\mathrm{Hopf}}\,{}^{*}F^{\mu\nu}\bigr) \qquad (\text{author lock, 21 December 2026})
$$

*Key:* $J^\nu_{\mathrm{Hopf}}$ = optional topological four-current on pure-glue configurations; $\kappa$ = dimensionless topological coupling constant (no new continuous parameters introduced); $Q_{\mathrm{Hopf}}$ = integer Hopf charge (linking number of the pure-glue configuration, Lean-verified in `10.5281/zenodo.25427265`); ${}^{*}F^{\mu\nu} = \tfrac{1}{2}\varepsilon^{\mu\nu\rho\sigma}F_{\rho\sigma}$ = dual Yang–Mills field-strength tensor.

Three explicit boundaries govern this lock:
1. **Zero Hopf charge remains admissible.** Pure-glue configurations with $Q_{\mathrm{Hopf}} = 0$ remain valid colour singlets and are not required to be excluded for the existing pure-glue mass-gap bound $H \ge m_* > 0$.
2. **Conditional density bound only.** Any conditional lower bound relating Hopf density $\rho_{\mathrm{Hopf}}$ to Present-seam residual-$L$ density $\rho_{\mathrm{seam}}$,

$$
\rho_{\mathrm{Hopf}} \ge \frac{1}{3}\,\rho_{\mathrm{seam}} \qquad (\text{conditional on deferred linking rule; not locked})
$$

*Key:* $\rho_{\mathrm{Hopf}}$ = spatial density of Hopf topological charge; $\rho_{\mathrm{seam}}$ = spatial density of residual angular-momentum ($L$) deposits at the Present seam; $1/3$ = minimal non-contractible Hopf-section charge under a hypothetical linking rule.

holds *only* if a future linking rule is derived and locked. Earlier examinations (dual-channel partition, six-domain re-entry, seam-operator eigenspaces, TEP, hierarchical bonding, and colour-singlet condition) showed that none of the currently locked structures force $Q_{\mathrm{Hopf}} \neq 0$ on residual-$L$ seam crossings.
3. **Explicit deferral and zero parameter creep.** The linking rule forcing residual-$L$ seam deposits to carry minimal charge $1/3$ is explicitly deferred. All essential locks remain unchanged, with no new continuous parameters.

**Plain-language summary:** The Hopf tower is now officially on the books as a clean, Lean-verified topological label that pure-glue fields are allowed to carry. Crucially, carrying zero Hopf charge is still completely valid and does not break the existing mass-gap argument. Finding a physical rule that would force every residual angular-momentum deposit at the Present seam to carry a non-zero Hopf charge is deliberately left for future work.

---

## 3. Six-Requirement Cosmic-Friction Scrape Scaffold (23 December 2026, Non-Locking)

Following the 18 December 2026 particle-decay study (`10.5281/zenodo.25403104`), a six-part non-locking scaffold was compiled on 23 December 2026 to eliminate the un-derived $1/3$ equal-share factor and scale-ambiguous $\alpha_{\mathrm{total}}$ ansatz, and to verify exact energy conservation across the full decay ledger.

### 3.1 Requirement #1: Explicit Local Strong and EM Floor Profiles
The dominant strong chromoelectric flux-tube field on the Mirron floor uses a Gaussian transverse profile of width $w$ ($w_0 = 0.50\text{ fm}$ for light hadrons) and a sinusoidally modulated longitudinal mode $\sin(2\pi z/r_M)$ (covering-map ansatz $7 \equiv 1 \pmod 2$), normalized to $E_{\mathrm{tube},0} = \sigma_{\mathrm{eff}} r_M \approx 578.80\text{ MeV}$ ($\sigma_{\mathrm{eff}} = 0.18\text{ GeV}^2 \approx 0.9122\text{ GeV/fm}$), with the bounded electromagnetic counterpart capped at $\lesssim 5\%$. Its spatial stress tensor is:

$$
\sigma^{ij}_{\mathrm{strong}} = \rho_{\mathrm{strong}}\,\mathrm{diag}\bigl(-(1+\lambda_{\mathrm{vac}}),\; -(1+\lambda_{\mathrm{vac}}),\; +(1-\lambda_{\mathrm{vac}})\bigr) \qquad (\text{constructed in this work, not an author ruling})
$$

*Key:* $\sigma^{ij}_{\mathrm{strong}} = -T^{ij}_{\mathrm{strong}}$ = strong-sector spatial stress tensor (positive longitudinal tension along $z$, negative transverse outward pressure); $\rho_{\mathrm{strong}} = T_{00}$ = local strong energy density; $\lambda_{\mathrm{vac}}$ = dimensionless confining vacuum / QCD trace-anomaly stress parameter (calibrated in Section 4).

### 3.2 Requirement #2: Geometric Overlap Operators and Transverse Width Drift
Coupling the explicit strong profile to the Route-2 stopped-rebound overlap removes the hand-inserted $1/3$. Including the 2D transverse Gaussian overlap $T_{2\mathrm{D}}(w)$:

$$
T_{2\mathrm{D}}(w) = \frac{2 w w_0}{w^2 + w_0^2}, \qquad f_{\mathrm{scrape}}^{(\mathrm{B,half})}(w) = \left(\frac{8}{3\pi}\right)^2 T_{2\mathrm{D}}(w)^2 \approx 0.7205\,T_{2\mathrm{D}}(w)^2 \qquad (\text{constructed in this work, not an author ruling})
$$

*Key:* $T_{2\mathrm{D}}(w)$ = 2D transverse Gaussian overlap amplitude; $w$ = physical flux-tube width ($0.50\text{ fm}$ light, $0.38\text{ fm}$ charmonium, $0.35\text{ fm}$ bottomonium); $w_0 = 0.50\text{ fm}$ = reference light-hadron width; $f_{\mathrm{scrape}}^{(\mathrm{B,half})}$ = Route-2 Formulation B half-interval geometric scrape efficiency.

Across heavy flavours ($w \in [0.35, 0.50]\text{ fm}$), $f_{\mathrm{scrape}}^{(\mathrm{B,half})}(w)$ drifts downward by $\sim 12\%$, from $0.7205$ to $0.6361$ [estimate]. Against the $889.79\text{ MeV}$ lattice-tube lower bound ($f_{\mathrm{scrape}} \ge 0.349$), only Formulation B with half-interval normalization survives:

| Formulation | Normalization interval | $f_{\mathrm{scrape}}$ ($w = 0.50\text{ fm}$) [estimate] | Status vs. $\ge 0.349$ |
|---|---|---:|---|
| A (field-weighted) | Half-interval $[0, r_M/2]$ | $0.0648$ | Below |
| A (field-weighted) | Full-interval $[0, r_M]$ | $0.0162$ | Below |
| B (geometric) | Full-interval $[0, r_M]$ | $0.1801$ | Below |
| B (geometric) | Half-interval $[0, r_M/2]$ | $0.7205$ | Inside |

### 3.3 Requirements #3 and #4: Closed Diminution Solution and Dynamical $\eta_{\mathrm{virt}}$
Integrating the repaired scrape operator ($\gamma_s = f_{\mathrm{scrape}}\Gamma_{\mathrm{Mirron}}$) with a linearly declining conduit $E_{\mathrm{tube}}(t) = E_{\mathrm{tube},0}(1 - t/\tau_{\mathrm{lab}})$ yields:

$$
E_{\mathrm{transferred}}(x) = W_0\bigl(1 - e^{-x}\bigr) + E_{\mathrm{tube},0}\left(1 - \frac{1 - e^{-x}}{x}\right), \qquad x = f_{\mathrm{scrape}}\Gamma_{\mathrm{Mirron}}\tau_{\mathrm{lab}} \qquad (\text{constructed in this work, not an author ruling})
$$

*Key:* $E_{\mathrm{transferred}}(x)$ = total energy inverted over lifetime $\tau_{\mathrm{lab}}$; $W_0 = l_{\mathrm{sw}}(0) + v_{\mathrm{sw}}(0) = 310.99\text{ MeV}$ (for $v_0 = 0$); $E_{\mathrm{tube},0} = 578.80\text{ MeV}$; $x$ = dimensionless scrape number; $\Gamma_{\mathrm{Mirron}} = 1/\tau_{\mathrm{tick}}$ (working choice).

| Meson | $\tau_{\mathrm{lab}}$ (s) | $N_{\mathrm{ticks}}$ | $E_{\mathrm{transferred}}$ (half, $f=0.7205$) [estimate] | $E_{\mathrm{transferred}}$ (full, $f=0.1801$) [estimate] |
|---|---:|---:|---:|---:|
| $\rho(770)$ | $4.415\times 10^{-24}$ | $1.043$ | $336.15\text{ MeV}$ ($37.8\%$) | $104.36\text{ MeV}$ ($11.7\%$) |
| $K^*(892)$ | $1.281\times 10^{-23}$ | $3.025$ | $619.10\text{ MeV}$ ($69.6\%$) | $263.19\text{ MeV}$ ($29.6\%$) |
| $\phi(1020)$ | $1.549\times 10^{-22}$ | $36.60$ | $867.83\text{ MeV}$ ($97.5\%$) | $801.66\text{ MeV}$ ($90.1\%$) |
| $J/\psi$ | $7.108\times 10^{-21}$ | $1679$ | $889.31\text{ MeV}$ ($99.95\%$) | $887.87\text{ MeV}$ ($99.78\%$) |

In Requirement #4, the virtual-partner partition becomes dynamical:

$$
\eta_{\mathrm{virt}}(x) = \zeta_{\mathrm{couple}}\bigl(1 - e^{-x}\bigr), \qquad \zeta_{\mathrm{couple}} = \min\left[1,\; \frac{f_{\mathrm{scrape}} E_{\mathrm{available}} + 3\,\delta_{\mathrm{flavour}}}{3\,m_{\mathrm{virt}}c^2}\right] \qquad (\text{constructed in this work, not an author ruling})
$$

*Key:* $\eta_{\mathrm{virt}}(x)$ = fraction of virtual-partner rest energy inverted into decay products; $\zeta_{\mathrm{couple}}$ = equilibrium ceiling ($\approx 0.687$ half-interval, $0.172$ full-interval for $m_{\mathrm{virt}}c^2 = \Delta$, $\delta_{\mathrm{flavour}}=0$); $\delta_{\mathrm{flavour}}$ = optional flavour Lorentz correction; the factor of $3$ remains an un-derived counter-balance ansatz.

### 3.4 Requirements #5 and #6: Floor-Clock Width Factorization and Exact $\rho(770)\to\pi^+\pi^-$ Closure
Setting the intrinsic attempt frequency to $1/\tau_{\mathrm{tick}}$ factorizes the partial decay width as:

$$
\Gamma_{\mathrm{Mirron}} = \frac{1}{\tau_{\mathrm{tick}}}\,\mathcal{P}_{\mathrm{chan}}, \qquad \Gamma_{\mathrm{calc}} = \left(\frac{\Delta}{2}\right) f_{\mathrm{scrape}}\,\mathcal{P}_{\mathrm{chan}} \qquad (\text{constructed in this work, not an author ruling})
$$

*Key:* $\Gamma_{\mathrm{Mirron}}$ = effective Mirron interaction rate; $\tau_{\mathrm{tick}} = 2r_M/c \approx 4.233\times 10^{-24}\text{ s}$; $\mathcal{P}_{\mathrm{chan}} \in [0,1]$ = dimensionless per-bounce channel transmission probability; $\Delta/2 = \hbar/\tau_{\mathrm{tick}} \approx 155.49\text{ MeV}$; $f_{\mathrm{scrape}}$ = geometric scrape efficiency; $\Gamma_{\mathrm{calc}}$ = calculated partial width.

At $\mathcal{P}_{\mathrm{chan}} = 1$, half-interval normalization yields $\Gamma_{\mathrm{calc}} \approx 112.03\text{ MeV}$ [estimate] (within $25\%$ of $\Gamma_{\mathrm{exp}}(\rho) = 149.1\text{ MeV}$), while full-interval gives $28.01\text{ MeV}$ [estimate]. In Requirement #6, the $\rho(770)\to\pi^+\pi^-$ boundary-state ledger closes identically:

| Ledger component | Origin | Value (MeV) [estimate] |
|---|---|---:|
| $l_{\mathrm{sw}}(0)$ | Floor share $\Delta$ | $310.99$ |
| $E_{\mathrm{tube},0}$ | Lattice-informed strong conduit | $578.80$ |
| $m_{\mathrm{virt}}c^2$ | Virtual partner ($213.70$ coupled + $97.29$ uncoupled) | $310.99$ |
| **Total $E_{\mathrm{init}}$** | **Initial boundary sum** | **1200.77** |
| $E_{\mathrm{decay\ particles}} + E_{\Phi_7}^{\mathrm{residual}}$ | $E_{\mathrm{transferred}}(x)$ (clears $\Delta$ and $2m_\pi$) | $449.08$ |
| $E_{\mathrm{returned\ to\ unbound}}$ | $W(\tau_{\mathrm{lab}}) + (1 - \zeta_{\mathrm{couple}})m_{\mathrm{virt}}c^2$ | $751.69$ |
| **Total $E_{\mathrm{final}}$** | **Final boundary sum** | **1200.77** |

**Plain-language summary:** Requirements #1 through #6 replace the older rough guesses with a self-consistent decay bookkeeping machine. It drops the hand-inserted $1/3$ factor, isolates half-interval geometric overlap ($0.7205$) as the only version that clears the light-hadron energy floor, lands naturally at $112\text{ MeV}$ for an unsuppressed strong width (close to the $\rho(770)$ meson's $149\text{ MeV}$), and balances every MeV of energy on $\rho(770)\to\pi^+\pi^-$ with zero discrepancy.

---

## 4. Lattice-Fixed Confining Stress Ratio and Zero-Free-Parameter SU(3) Width Ratios

### 4.1 Calibrating $\lambda_{\mathrm{vac}}$ and $\beta_{\mathrm{bag}}$ from Lattice QCD
Interpolating the $\mathrm{SU}(3)$ Yang–Mills gradient-flow mid-plane stress-tensor measurements of Yanagihara et al. (2019, `arXiv:1803.05656`) and Yanagihara & Kitazawa (2019, `arXiv:1905.10056`, Table 2) to $R = r_M = 0.6345\text{ fm}$ gives $R_\perp \equiv \mathcal{T}_{rr}(0)/\mathcal{T}_{00}(0) = 0.506 \pm 0.065$ [estimate]:

$$
\lambda_{\mathrm{vac}} = \frac{R_\perp - 1}{R_\perp + 1} \approx -0.328 \pm 0.057, \qquad \beta_{\mathrm{bag}} = \frac{1 - R_\perp}{2} \approx 0.247 \pm 0.033, \qquad \frac{T^\mu{}_\mu}{\rho_{\mathrm{strong}}} = 2(1 - R_\perp) = 4\beta_{\mathrm{bag}} \approx 0.988 \pm 0.130 \qquad (\text{constructed in this work, not an author ruling})
$$

*Key:* $R_\perp \equiv \mathcal{T}_{rr}(0)/\mathcal{T}_{00}(0)$ = lattice mid-plane transverse-pressure-to-energy-density ratio; $\lambda_{\mathrm{vac}}$ = Requirement #1 stress-anisotropy parameter (negative because the confining vacuum squeezes inward); $\beta_{\mathrm{bag}} = B/\rho_{\mathrm{strong}}$ = positive confining bag-pressure fraction; $T^\mu{}_\mu/\rho_{\mathrm{strong}}$ = dimensionless Minkowski trace anomaly at $R = r_M = 0.6345\text{ fm}$.

| $Q\bar{Q}$ separation $R$ (fm) | $\mathcal{T}_{00}(0)$ ($\text{GeV/fm}^3$) | $\mathcal{T}_{rr}(0)$ ($\text{GeV/fm}^3$) | $R_\perp = \mathcal{T}_{rr}/\mathcal{T}_{00}$ | Req. #1 $\lambda_{\mathrm{vac}}$ [estimate] | $\beta_{\mathrm{bag}} = B/\rho$ [estimate] |
|---|---:|---:|---:|---:|---:|
| $0.46$ (lattice) | $13.4 \pm 0.2$ | $8.2 \pm 0.2$ | $0.612 \pm 0.018$ | $-0.241 \pm 0.014$ | $0.194 \pm 0.009$ |
| $0.6345 = r_M$ (interp.) | — | — | $0.506 \pm 0.065$ | $-0.328 \pm 0.057$ | $0.247 \pm 0.033$ |
| $0.92$ (lattice) | $4.5 \pm 0.9$ | $1.5 \pm 0.7$ | $0.333 \pm 0.169$ | $-0.500 \pm 0.190$ | $0.333 \pm 0.085$ |

### 4.2 Zero-Free-Parameter $\mathrm{SU}(3)$ $P$-Wave Width Ratios and Honest Attribution
Using the standard relativistic $P$-wave partial width with exact $\mathrm{SU}(3)$ flavour weights ($|c|^2 = 2$ for $\rho\to\pi\pi$, $3/2$ total for $K^*\to K\pi$, $2$ total for $\phi\to K\bar{K}$):

$$
\Gamma(V \to P_1 P_2) = \frac{g_V^2}{6\pi}\,|c_{V P_1 P_2}|^2\,\frac{p^3}{M_V^2}, \qquad p = \frac{\sqrt{\bigl(M_V^2 - (m_1+m_2)^2\bigr)\bigl(M_V^2 - (m_1-m_2)^2\bigr)}}{2 M_V} \qquad (\text{standard kinematics and SU(3)})
$$

*Key:* $g_V$ = universal $\mathrm{SU}(3)$ vector–pseudoscalar coupling ($g_{\rho\pi\pi} = \sqrt{2}\,g_V$); $c_{V P_1 P_2} = \mathrm{Tr}(V^\dagger [P_1, P_2])$ = exact $\mathrm{SU}(3)$ commutator weight; $p$ = daughter center-of-mass momentum; $M_V$ = parent mass; $m_1, m_2$ = daughter masses.

| Width Ratio | Bare $p^3/M^2$ [estimate] | Resid. | With $B_1(p r_M)$ [estimate] | Resid. | PDG 2026 |
|---|---:|---:|---:|---:|---:|
| $\Gamma(\rho^\pm\to\pi\pi) / \Gamma(K^{*\pm}\to K\pi)$ | $3.552$ | $+15.5\%$ | $2.790$ | $-9.2\%$ | $3.074$ |
| $\Gamma(\rho^0\to\pi\pi) / \Gamma(K^{*0}\to K\pi)$ | $3.433$ | $+9.7\%$ | $2.733$ | $-12.7\%$ | $3.130$ |
| $\Gamma(\rho^\pm\to\pi\pi) / \Gamma(\phi\to K\bar{K})$ | $48.54$ | $+15.8\%$ | $23.67$ | $-43.5\%$ | $41.92$ |
| $\Gamma(\rho^0\to\pi\pi) / \Gamma(\phi\to K\bar{K})$ | $48.20$ | $+16.3\%$ | $23.57$ | $-43.1\%$ | $41.45$ |
| $\Gamma(\phi\to K^+K^-) / \Gamma(\phi\to K_L^0 K_S^0)$ | $1.516$ | $+1.6\%$ | $1.463$ | $-1.9\%$ | $1.491$ |

**Honest attribution:** (1) The five width ratios come entirely from standard relativistic $P$-wave kinematics and $\mathrm{SU}(3)$ symmetry ($\Delta$, $\lambda_{\mathrm{vac}}$, and $f_{\mathrm{scrape}}$ cancel identically). (2) Lattice QCD fixes $4\beta_{\mathrm{bag}} \approx 0.99$ and the Mirron floor sets $(\Delta/2)f_{\mathrm{scrape}} = 112.03\text{ MeV}$, while the reduced matrix element $\mathcal{M}_{\mathrm{floor}}^2 = g_V^2/(3\pi f_{\mathrm{scrape}}) \approx 2.6$–$3.0$ ($2.612$ for $\rho^\pm$, $3.018$ for $K^{*\pm}$, $3.024$ for $\phi\to K\bar{K}$) remains empirical ($g_{\rho\pi\pi} \approx 6.0$). (3) Using the one-way operational Mirron rate $\Omega_M = c/r_M = 2/\tau_{\mathrm{tick}}$ reduces $\mathcal{P}_{\mathrm{strong}}(\rho^\pm)$ from $1.331$ to $0.665 < 1$, restoring strict probability normalization.

**Plain-language summary:** Published lattice QCD measurements fix the confining vacuum pressure inside a gluon flux tube at roughly $25\%$ of the local energy density at the Mirron scale (flipping the sign of Requirement #1's $\lambda_{\mathrm{vac}}$ because the vacuum squeezes inward). Standard two-body kinematics and $\mathrm{SU}(3)$ symmetry then match all five $\rho/K^*/\phi$ decay-width ratios to within $2$–$16\%$ with no fitted dials—though we state plainly that those ratios come from standard kinematics, while the Mirron floor sets the overall $\sim 100\text{ MeV}$ scale and still leaves the underlying coupling constant ($g_{\rho\pi\pi} \approx 6$) to be derived from first principles.

---

## 5. Eliminating $\tau_{\mathrm{lab}}$ via Dynamical QCD String Breaking

Replacing the circular $\tau_{\mathrm{lab}}$ input with the lattice-QCD string-breaking distances of Bulava et al. (2019, `arXiv:1902.04006`: $L_{\mathrm{break}}^{(u/d)} = 1.224 \pm 0.015\text{ fm}$, $L_{\mathrm{break}}^{(s)} = 1.293 \pm 0.016\text{ fm}$), Bali et al. (2005, `arXiv:hep-lat/0505012`: $1.25\text{ fm}$), and the $1.50\text{ fm}$ upper bracket yields the exact closed-form transfer law independent of $\tau_{\mathrm{lab}}$:

$$
x_{\mathrm{break}} = f_{\mathrm{scrape}}\,\frac{L_{\mathrm{break}} - r_M}{2 r_M \beta_{\mathrm{sep}}}, \qquad E_{\mathrm{transferred}}(x_{\mathrm{break}}) = W_0\bigl(1 - e^{-x_{\mathrm{break}}}\bigr) + E_{\mathrm{tube},0}\left(1 - \frac{1 - e^{-x_{\mathrm{break}}}}{x_{\mathrm{break}}}\right) \qquad (\text{constructed in this work, not an author ruling})
$$

*Key:* $x_{\mathrm{break}} = f_{\mathrm{scrape}}\Gamma_{\mathrm{Mirron}}t_{\mathrm{break}}$ = dimensionless dynamical scrape number (written for $\Gamma_{\mathrm{Mirron}} = 1/\tau_{\mathrm{tick}}$; multiply by $2$ for $\Omega_M = c/r_M$); $L_{\mathrm{break}}$ = lattice QCD string-breaking distance; $r_M \approx 0.6345\text{ fm}$; $\beta_{\mathrm{sep}} = v_{\mathrm{sep}}/c$; $W_0 = \Delta = 310.99\text{ MeV}$; $E_{\mathrm{tube},0} = 578.80\text{ MeV}$; $E_{\mathrm{returned}} = E_{\mathrm{available}} - E_{\mathrm{transferred}}$.

Independent RK4 integration ($N = 2000$ steps) matches the closed form to $< 7\times 10^{-13}\text{ MeV}$ across every benchmark row.

### Table A: Single-stretch breaking at round-trip rate $\Gamma_{\mathrm{Mirron}} = 1/\tau_{\mathrm{tick}}$ ($E_{\mathrm{available}} = 889.79\text{ MeV}$)

| Benchmark Scenario | $t_{\mathrm{break}}$ ($10^{-24}$ s) | $N_{\mathrm{ticks,break}}$ | Half $E_{\mathrm{trans}}$ (MeV) [estimate] | Half $E_{\mathrm{ret}}$ | Full $E_{\mathrm{trans}}$ [estimate] | Clears $\Delta$? |
|---|---:|---:|---:|---:|---:|---|
| $\rho(770)$, Bulava $u/d$ ($1.224\text{ fm}$), $\beta_{\mathrm{sep}}=1.00$ | $1.966$ | $0.4645$ | $175.35$ ($19.7\%$) | $714.44$ | $48.51$ ($5.5\%$) | Neither |
| $\rho(770)$, Bali ($1.250\text{ fm}$), $\beta_{\mathrm{sep}}=1.00$ | $2.053$ | $0.4850$ | $182.03$ ($20.5\%$) | $707.76$ | $50.58$ ($5.7\%$) | Neither |
| $\rho(770)$, Upper ($1.500\text{ fm}$), $\beta_{\mathrm{sep}}=1.00$ | $2.887$ | $0.6820$ | $242.25$ ($27.2\%$) | $647.54$ | $70.09$ ($7.9\%$) | Neither |
| $\rho(770)^\pm$, Bulava ($1.224\text{ fm}$), $\beta_{\mathrm{avg}}=0.935^*$ | $2.103$ | $0.4968$ | $185.84$ ($20.9\%$) | $703.95$ | $51.76$ ($5.8\%$) | Neither |
| $K^*(892)^\pm$, Bulava $u/d$ ($1.224\text{ fm}$), $\beta_{\mathrm{rel}}=0.965^*$ | $2.038$ | $0.4814$ | $180.85$ ($20.3\%$) | $708.94$ | $50.21$ ($5.6\%$) | Neither |
| $K^*(892)^\pm$, Bulava $s$ ($1.293\text{ fm}$), $\beta_{\mathrm{avg}}=0.698^*$ | $3.147$ | $0.7434$ | $259.64$ ($29.2\%$) | $630.15$ | $76.05$ ($8.5\%$) | Neither |
| $K^*(892)^\pm$, Upper ($1.500\text{ fm}$), $\beta_{\mathrm{avg}}=0.698^*$ | $4.136$ | $0.9771$ | $320.45$ ($36.0\%$) | $569.34$ | $98.26$ ($11.0\%$) | Half only |
| Decelerated stretch ($1.224\text{ fm}$, $\bar{\beta}_{\mathrm{sep}}=0.4645$) | $4.233$ | $1.0000$ | $325.99$ ($36.6\%$) | $563.80$ | $100.40$ ($11.3\%$) | Half only |

*Note ($^*$): Rows marked with an asterisk use the charged-channel daughter speeds in the parent rest frame: $\beta_{\mathrm{avg}} = 0.935$ for $\rho^\pm \to \pi^\pm\pi^0$, and $\beta_{\mathrm{avg}} = 0.698$, $\beta_{\mathrm{rel}} = 0.965$ for $K^{*\pm} \to K^0\pi^\pm$; all derived cells are recomputed from these speeds. For comparison, the neutral-channel speeds are $\beta_{\mathrm{avg}} = 0.930$ ($\rho^0 \to \pi^+\pi^-$) and $\beta_{\mathrm{avg}} = 0.695$, $\beta_{\mathrm{rel}} = 0.958$ ($K^{*0}$).*

### Table B: Single-stretch breaking at one-way rate $\Omega_M = c/r_M = 2/\tau_{\mathrm{tick}}$ ($\beta_{\mathrm{sep}} = 1.00$)

| Lattice $L_{\mathrm{break}}$ | $x_{\mathrm{break}}$ (Half) | Half $E_{\mathrm{trans}}$ (MeV) [estimate] | Full $E_{\mathrm{trans}}$ (MeV) [estimate] | Threshold status |
|---|---:|---:|---:|---|
| Bulava $u/d$ ($1.224\text{ fm}$) | $0.6694$ | $308.61$ ($34.7\%$) | $93.76$ ($10.5\%$) | Half clears $2m_\pi$; $0.8\%$ shy of $\Delta$ |
| Bali ($1.250\text{ fm}$) | $0.6989$ | $318.73$ ($35.8\%$) | $97.60$ ($11.0\%$) | Half clears both $2m_\pi$ and $\Delta$ |
| Bulava $s$ ($1.293\text{ fm}$) | $0.7477$ | $334.95$ ($37.6\%$) | $103.90$ ($11.7\%$) | Half clears both |
| Upper ($1.500\text{ fm}$) | $0.9828$ | $404.87$ ($45.5\%$) | $133.37$ ($15.0\%$) | Half clears both |

**Plain-language summary:** Replacing the measured particle lifetime with the lattice QCD string-breaking distance ($1.22$–$1.29\text{ fm}$) removes the circularity from Requirement #3 while still conserving energy to machine precision. Clearing the $311\text{ MeV}$ floor in a single light-speed stretch requires the one-way transit clock ($\Omega_M = c/r_M$) or string-tension deceleration; in every case, half-interval overlap survives while full-interval overlap fails by a factor of three, and $K^*(892)$ naturally requires about three bounces to reach its $633\text{ MeV}$ $K\pi$ threshold.

---

## 6. Remaining Open Items, Falsifiable Tests, and Explicit Non-Claims

1. **First-principles derivation of $\mathcal{P}_{\mathrm{chan}}$ and $g_{\rho\pi\pi}$:** Deriving $\mathcal{M}_{\mathrm{floor}}^2 \approx 2.6$–$3.0$, $\mathcal{P}_{\mathrm{EM}} \propto \alpha$, and $\mathcal{P}_{\mathrm{weak}} \propto (G_F\Delta^2)^2$ from the Requirement #1 profiles remains open.
2. **Boundary-condition proof for half- vs. full-interval normalization:** Settling $[0, r_M/2]$ ($0.7205$) vs. $[0, r_M]$ ($0.1801$) and testing the covering-map reduction $7 \equiv 1 \pmod 2 \implies \sin(2\pi z/r_M)$ remain open.
3. **Counter-balance factor of $3$ in Requirement #4:** Eliminating the inherited factor of $3$ in $\zeta_{\mathrm{couple}}$ remains open.
4. **2D transverse width drift across heavy flavours:** Testing the predicted $\sim 12\%$ $T_{2\mathrm{D}}(w)^2$ downward slope from light ($w = 0.50\text{ fm}$) to heavy ($w = 0.35\text{ fm}$) hadrons across $\rho(770)$, $K^*(892)$, $\phi(1020)$, $D^\pm$, $J/\psi$, and $\Upsilon(1S)$ remains an open falsifiable test.
5. **Deferred Hopf-tower linking rule:** Whether residual-$L$ seam crossings force $Q_{\mathrm{Hopf}} \neq 0$ (minimal charge $1/3$) remains deferred.
6. **Legacy codebase constant sync:** Older September 2026 notes/code referencing $313.1\text{ MeV}$ and $10.74$ await synchronization with the locked clock-derived floor $\Delta \approx 310.986\text{ MeV}$.

**Explicit non-claims:** This corpus update does *not* constitute a first-principles derivation of the Yang–Mills mass gap, does *not* claim that the $\mathrm{SU}(3)$ vector-meson width ratios originate from the Mirron floor rather than standard kinematics, and does *not* promote any non-locking calculation in Sections 3–5 to an author lock.

**Plain-language summary:** Six concrete physics and housekeeping tasks remain open, led by deriving the per-bounce channel probability from the local field shapes, proving the half-interval boundary condition, testing the predicted $12\%$ geometric drop in narrower heavy-quark flux tubes, and updating a few older $313.1\text{ MeV}$ code constants. None of the exploratory calculations here are locked rules, and this paper explicitly does not claim to derive the Yang–Mills mass gap.

---

## References

1. W. Brown (Wylde), *The Superblock Universe: Locked Geometry, Mirron Fabric, and a Falsification Protocol* (v6), Zenodo, 11 November 2026, https://doi.org/10.5281/zenodo.24148446.
2. W. Brown (Wylde), *The Dark-Energy Question in Superblock Cosmology: Supply, Horizon-Bound Drain, and the Felt Ledger* (review draft), Zenodo, 18 November 2026, https://doi.org/10.5281/zenodo.24353939.
3. W. Brown (Wylde), *Pressure Inversion, the Photonic Wave and the Fractal Tree of Superblocks: Superblock Cosmology in strict 4D (rulings of 2 December 2026)* (v2), Zenodo, 2 December 2026, https://doi.org/10.5281/zenodo.24766246.
4. W. Brown (Wylde), *Colour Confinement in Superblock Cosmology: An Analytical Evaluation* (v4), Zenodo, 14 December 2026, https://doi.org/10.5281/zenodo.25207439.
5. W. Brown (Wylde), *Particle Decay, Free-Quark Dissipation and the Full-Spectrum Channel Independence of the $\Phi_7$ Scrape* (strict 4D, v1), Zenodo, 18 December 2026, https://doi.org/10.5281/zenodo.25403104.
6. W. Brown (Wylde), *Six-Domain Black Hole Accretion, LISA Millihertz Mergers, and the Cosmic-Dawn 21 cm Trough* (strict 4D, v1), Zenodo, 19 December 2026, https://doi.org/10.5281/zenodo.25417017.
7. Superblock Cosmology Zenodo Community: https://zenodo.org/communities/tau-superblock/.
8. W. H. Alves da Silva, *Can one geometric structure connect electromagnetism, mass and gravity?*, Zenodo, 19 December 2026, https://doi.org/10.5281/zenodo.25427265.
9. R. Yanagihara, T. Iritani, M. Kitazawa, M. Asakawa, and T. Hatsuda, "Distribution of Stress Tensor around Static Quark–Anti-Quark from Yang–Mills Gradient Flow," *Phys. Lett. B* **789**, 210–214 (2019), `arXiv:1803.05656`.
10. R. Yanagihara and M. Kitazawa, "A study of storehouse of the QCD string tension with the energy-momentum tensor," *PTEP* **2019**, 093B02 (2019), `arXiv:1905.10056`.
11. J. Bulava, B. Hörz, F. Knechtli, V. Koch, G. Moir, C. Morningstar, and M. Peardon, "String breaking by light and strange quarks in QCD," *Phys. Lett. B* **793**, 493–498 (2019), `arXiv:1902.04006`.
12. G. S. Bali, H. Neff, T. Düssel, T. Lippert, and K. Schilling (SESAM Collaboration), "Observation of string breaking in QCD," *Phys. Rev. D* **71**, 114513 (2005), `arXiv:hep-lat/0505012`.
13. Particle Data Group (PDG), *Review of Particle Physics* (2026 edition, live API `pdgapi.lbl.gov`).
