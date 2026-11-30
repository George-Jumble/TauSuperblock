# Session 2026-11-30: Cosmological Integration Details for Dual-Channel Residual-L N-Body

**Date:** 2026-11-30  
**Framework:** Live dual-channel residual-L Superblock / Mirron cosmology (Tau package hard-rejected)  
**Query:** Define cosmological integration details: comoving coordinates, Hubble drag and scale-factor evolution consistent with the dual-channel split; softening length, time-step criterion and tree/PM opening angle; screening prescription that keeps the space-like channel \(\eta\)-suppressed inside developing cores.

## 1. Design Goals

The integrator must:

- Evolve equal-mass parcels on the shared macroscopic chart under the FoF-DG / HFoF-DG residual-L force already defined.
- Use comoving coordinates with the standard Hubble drag.
- Keep the time-like channel attractive and normalized to laboratory \(G\) via the dominant-glob monopole.
- Add a screened space-like contribution whose efficiency \(\eta\) accounts for the phenomenological outward push (dark-energy channel) without sourcing laboratory \(G\).
- Remain compatible with independent per-domain sampling, the coefficient set already defined, hard floor, kinematic UPS, and Tau rejection.

## 2. Comoving Coordinates, Hubble Drag and Scale-Factor Evolution

Particles are advanced in comoving coordinates \(\mathbf{x}\) (the shared macroscopic chart). Peculiar velocity \(\mathbf{v}=a\,d\mathbf{x}/dt\).

Equations of motion (leap-frog or equivalent second-order integrator):
\[
\frac{d\mathbf{x}}{dt}=\frac{\mathbf{v}}{a},
\]
\[
\frac{d\mathbf{v}}{dt}=-\frac{\dot{a}}{a}\mathbf{v}+\mathbf{a}_{\rm RL}.
\]

The residual-L acceleration is
\[
\mathbf{a}_{\rm RL}=\mathbf{a}_{+}+\mathbf{a}_{-},
\]
where
- \(\mathbf{a}_{+}\) is the time-like (attractive) monopole of the dominant glob already written in the FoF-DG rule:
  \[
  \mathbf{a}_{+}=-G_{\rm lab}\,M_{\rm RL}^*\,\frac{\mathbf{x}-\mathbf{x}^*}{|\mathbf{x}-\mathbf{x}^*|^3+\epsilon_{\rm soft}^3};
  \]
- \(\mathbf{a}_{-}\) is the space-like (outward) contribution, defined in §4 below.

Scale-factor evolution \(a(t)\) is supplied externally from the observed expansion history (or a standard flat \(\Lambda\)CDM integrator with \(\Omega_m,\Omega_\Lambda\) fixed to Planck values). It is not derived from the residual-L channels. The space-like term \(\mathbf{a}_{-}\) is a local modification on top of this background; its integrated effect on the global expansion is absorbed into the free efficiency \(\eta\) and is not recomputed inside the N-body run.

### Key
- \(\mathbf{x}\): comoving coordinate on the shared chart
- \(\mathbf{v}\): peculiar velocity
- \(a(t)\): scale factor (external input)
- \(\dot{a}/a\): Hubble parameter (Hubble drag term)
- \(\mathbf{a}_{\rm RL}=\mathbf{a}_{+}+\mathbf{a}_{-}\): total residual-L acceleration
- \(\mathbf{a}_{+}\): time-like attractive monopole (laboratory \(G\))
- \(\mathbf{a}_{-}\): space-like outward term (screened)
- \(G_{\rm lab}\): laboratory gravitational constant
- \(M_{\rm RL}^*\), \(\mathbf{x}^*\): summed residual-L mass and center of the dominant glob

### Plain language
Droplets move on an expanding coordinate grid. They feel the usual cosmic “drag” that slows peculiar motions as the universe expands, plus the residual-L pull toward the biggest clump. The overall expansion rate is taken from observations; the local outward push that represents dark energy is added on top and is turned off inside dense clumps.

## 3. Softening, Time-Step and Force Approximation

**Softening length** (already present in the monopole):
\[
\epsilon_{\rm soft}=0.05\,\bar{d},
\]
where \(\bar{d}=(V/N)^{1/3}\) is the mean inter-particle separation at the start of the run. This value may be varied inside \([0.01,0.1]\bar{d}\).

**Time-step criterion** (adaptive or fixed):
\[
\Delta t\le C\,\min_j\Biggl(\frac{\epsilon_{\rm soft}}{|\mathbf{v}_j|},\;\sqrt{\frac{\epsilon_{\rm soft}}{|\mathbf{a}_{\rm RL},j|}}\Biggr),
\]
with Courant-like factor \(C\sim 0.1\)–\(0.3\). A global minimum is taken across all particles.

**Force evaluation:**
- For modest \(N\) (\(\lesssim 10^5\) parcels per domain) the FoF-DG monopole is evaluated directly after the union-find grouping.
- For larger \(N\) a standard Barnes–Hut tree (opening angle \(\theta=0.5\)–\(0.7\)) or particle-mesh solver may replace the direct monopole sum while still identifying the dominant group via FoF on a coarse mesh. The opening-angle choice is a free numerical parameter.

### Key
- \(\epsilon_{\rm soft}\): softening length
- \(\bar{d}\): mean inter-particle separation
- \(\Delta t\): time step
- \(C\): Courant factor
- \(\theta\): Barnes–Hut opening angle (when a tree is used)

### Plain language
Close encounters are softened so the force does not explode. The time step is kept small enough that no droplet moves more than a fraction of the softening length in one step. For big simulations the computer can use a tree or a mesh to compute the pull of the dominant clump quickly.

## 4. Screening of the Space-Like Channel

The space-like acceleration is an outward push whose strength is controlled by the free efficiency \(\eta\):
\[
\mathbf{a}_{-}=\eta\,H_0^2\,(\mathbf{x}-\mathbf{x}_{\rm ref})\,f_{\rm screen}(\rho_{\rm loc}),
\]
where \(\mathbf{x}_{\rm ref}\) is a reference point (e.g., the dominant-glob center or the box center) and \(H_0\) sets the cosmological scale.

**Screening function** (suppresses the push inside developing cores):
\[
f_{\rm screen}(\rho_{\rm loc})=\frac{1}{1+(\rho_{\rm loc}/\rho_{\rm crit})^p},
\]
with example values \(\rho_{\rm crit}=10\,\bar{\rho}\), \(p=2\). Inside FoF groups whose density exceeds \(\rho_{\rm crit}\) one has \(f_{\rm screen}\to 0\), recovering the earlier corpus statement that the space-like channel is screened (\(\eta_{\rm eff}=0\)) inside cores. Outside groups \(f_{\rm screen}\to 1\).

The time-like channel \(\mathbf{a}_{+}\) is never screened.

### Key
- \(\mathbf{a}_{-}\): space-like acceleration
- \(\eta\): free efficiency of the space-like channel
- \(H_0\): Hubble constant (sets the scale of the outward term)
- \(f_{\rm screen}\): density-dependent screening function
- \(\rho_{\rm loc}\): local density (estimated from FoF group or kernel)
- \(\rho_{\rm crit}\): screening threshold density
- \(p\): screening sharpness

### Plain language
In empty regions a gentle outward push (the dark-energy channel) is added. As soon as a clump becomes dense the push is switched off, so laboratory-strength attraction continues to dominate inside galaxies and clusters. The strength of the push is a free dial \(\eta\).

## 5. Compatibility and Status

- Time-like channel continues to match laboratory \(G\) via the dominant-glob monopole.
- Space-like channel remains a phenomenological, screened account of the outward push; \(\eta\) stays free and is not derived.
- External \(a(t)\) keeps the global expansion consistent with observations without restoring a metric Tau cylinder or deriving \(\rho_\Lambda\).
- Softening, time-step and optional tree/PM parameters are standard numerical controls.
- Hard floor, kinematic UPS and Tau rejection are untouched.
- No continuous free dark-matter density amplitude is introduced.

The integration scheme is ready to be combined with the particle representation, coefficient set and FoF-DG force kernel already defined.

**End of session record.**
