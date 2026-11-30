# Session 2026-11-30: Explicit Functional Forms and Numerical Priors for Modulated-Poisson Coefficients

**Date:** 2026-11-30  
**Framework:** Live dual-channel residual-L Superblock / Mirron cosmology (Tau package hard-rejected)  
**Query:** Supply explicit functional forms and numerical values (or priors) for the hierarchical coefficients \(\alpha_g\), the domain-phase modulation \(\mathcal{M}(\phi_a,\boldsymbol{\omega})\), and the remnant-seed parameters \(\alpha_0\), \(\lambda_{\rm rem}\).

## 1. Design Goals

The forms must:

- Be simple, closed, and immediately usable inside the modulated intensity
  \[
  \lambda_a(\mathbf{x})=\lambda_0\Bigl(1+\alpha_0\sum_{\rm rem}\delta^{(3)}(\mathbf{x}-\mathbf{x}_{\rm rem})\Bigr)
  \prod_{g=1}^{g_{\rm max}}\bigl(1+\alpha_g\,\Theta_{\rm dom}^{(g,a)}(\mathbf{x})\bigr)
  \times\mathcal{M}(\phi_a,\boldsymbol{\omega}).
  \]
- Reproduce, at order of magnitude, the observed rarity of low dark-halo outliers (\(\sim 0.5\)–\(2\,\%\) in UDG/dwarf samples).
- Remain compatible with the FoF-DG / HFoF-DG dominant-glob rule, laboratory-\(G\) match, dual-channel split, hard floor, kinematic UPS, and Tau rejection.
- Treat all numerical coefficients as phenomenological (priors or example values) that can be refined against SPARC, cluster data, or a future N-body realization.

## 2. Hierarchical Coefficients \(\alpha_g\)

**Functional form (geometric decay):**
\[
\alpha_g=\alpha_1\,r^{g-1},\qquad g=1,2,\dots,g_{\rm max},
\]
with \(0<r<1\).

**Example values / priors:**
- \(\alpha_1\sim\mathcal{U}(1,5)\) (uniform prior) or fixed example \(\alpha_1=2\),
- \(r\sim\mathcal{U}(0.4,0.8)\) or fixed example \(r=0.6\),
- \(g_{\rm max}=4\)–\(6\) (sufficient to cover galaxy-to-cluster scales).

With \(\alpha_1=2\), \(r=0.6\), \(g_{\rm max}=5\):
\[
\alpha_g\in\{2,\,1.2,\,0.72,\,0.432,\,0.259\}.
\]
The product \(\prod(1+\alpha_g)\) therefore amplifies early levels strongly and saturates at large \(g\).

### Key
- \(\alpha_g\): relative intensity enhancement at hierarchical level \(g\)
- \(\alpha_1\): amplitude of the first (tightest or earliest) level
- \(r\): geometric decay ratio
- \(g_{\rm max}\): deepest level retained

### Plain language
The first accidental clump gets a strong boost (\(\alpha_1\sim 2\)). Each larger-scale clump gets a smaller boost (multiplied by \(0.6\) each time). The biggest effect therefore appears on the smallest scales that first become dominant; larger scales still help but less dramatically.

## 3. Domain-Phase Modulation \(\mathcal{M}(\phi_a,\boldsymbol{\omega})\)

Six discrete co-located domains labeled \(a=1,\dots,6\).  

**Functional form (static six-fold cosine):**
\[
\mathcal{M}(a)=1+\mu\cos\Bigl(\frac{2\pi a}{6}+\varphi\Bigr),
\]
where \(\varphi\) is a global phase offset (can be set to \(0\) without loss of generality by domain relabeling).  

Optional mild time dependence (if orbital motion is restored as a non-locking annotation):
\[
\mathcal{M}(a,t)=1+\mu\cos\Bigl(\frac{2\pi a}{6}+\omega t+\varphi\Bigr),
\]
with \(\omega\) small.

**Example values / priors:**
- \(\mu\sim\mathcal{U}(0.2,0.6)\) or fixed example \(\mu=0.4\),
- \(\varphi=0\) (example),
- \(\omega=0\) for a purely spatial modulation (recommended until N-body tests).

With \(\mu=0.4\):
\[
\mathcal{M}(a)\in\{1.4,\,1.2,\,0.8,\,0.6,\,0.8,\,1.2\}
\]
(cyclic). Three phases sit below \(1+\delta\) with \(\delta=0.3\), supplying a natural factor \(\sim 1/2\)–\(1/3\) in the low-halo probability.

### Key
- \(\mathcal{M}(a)\): domain-phase modulation factor for domain \(a\)
- \(\mu\): modulation amplitude
- \(\varphi\): global phase offset
- \(\omega\): optional angular frequency (set to \(0\) for static case)
- \(a=1,\dots,6\): domain index

### Plain language
Each of the six rooms has a fixed “packing preference.” Three rooms pack gas a bit faster (\(\mathcal{M}>1\)), three a bit slower (\(\mathcal{M}<1\)). The slow rooms are the ones that, if they also miss a remnant seed, end up as low dark-halo outliers.

## 4. Remnant-Seed Parameters \(\alpha_0\), \(\lambda_{\rm rem}\)

Remnants are sparse point-like enhancements (direct prior-aeon incorporation).

**Functional form:** already written as the sum of delta functions inside the intensity. The mean number density of remnant sites is \(\lambda_{\rm rem}\); each contributes an additive boost \(\alpha_0\).

**Example values / priors that yield \(P_{\rm low}\sim 1\,\%\):**
- \(\alpha_0\sim\mathcal{U}(10,100)\) or fixed example \(\alpha_0=30\),
- expected number of remnants per galaxy-scale volume \(\langle N_{\rm rem}\rangle=\lambda_{\rm rem}\mathcal{V}_g\sim 0.05\)–\(0.2\)  
  (so the Poisson void factor \(e^{-\langle N_{\rm rem}\rangle}\approx 0.8\)–\(0.95\)).

Combined with the phase factor \(\sim 1/3\) from \(\mathcal{M}\), the product sits near \(1\,\%\).

### Key
- \(\alpha_0\): dimensionless intensity boost at each remnant site
- \(\lambda_{\rm rem}\): number density of remnant sites
- \(\mathcal{V}_g\): characteristic galaxy-scale volume
- \(\langle N_{\rm rem}\rangle=\lambda_{\rm rem}\mathcal{V}_g\): mean remnant count per galaxy volume

### Plain language
A few leftover black-hole remnants from the previous aeon are scattered through the volume. Each one is a strong “head-start” magnet for residual-L globbing. Most galaxy-sized patches contain none; those empty patches that also sit in a slow domain phase stay almost pure baryonic. That double accident happens about one percent of the time.

## 5. Combined Example Set (ready for N-body)

| Parameter | Example value | Prior (uniform) |
|-----------|---------------|-----------------|
| \(\alpha_1\) | 2 | \(\mathcal{U}(1,5)\) |
| \(r\) | 0.6 | \(\mathcal{U}(0.4,0.8)\) |
| \(g_{\rm max}\) | 5 | 4–6 |
| \(\mu\) | 0.4 | \(\mathcal{U}(0.2,0.6)\) |
| \(\varphi\) | 0 | fixed |
| \(\omega\) | 0 | fixed (static) |
| \(\alpha_0\) | 30 | \(\mathcal{U}(10,100)\) |
| \(\langle N_{\rm rem}\rangle\) | 0.1 | \(\mathcal{U}(0.05,0.2)\) |

These values are non-locking phenomenological choices. They may be varied inside the priors when the FoF-DG force kernel is embedded in an N-body integrator and confronted with SPARC rotation curves or the observed low-halo fraction.

## 6. Status

Explicit functional forms and concrete numerical priors (plus a ready-to-use example set) are now defined for all previously free coefficients of the modulated Poisson intensity. They preserve laboratory-\(G\) match via the dominant-glob rule, dual-channel residual-L, hard floor, kinematic UPS, and Tau rejection. No continuous free dark-matter density amplitude is introduced.

**End of session record.**
