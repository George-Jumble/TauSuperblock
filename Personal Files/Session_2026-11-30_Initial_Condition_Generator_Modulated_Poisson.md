# Session 2026-11-30: Initial-Condition Generator for Multi-Domain Modulated Poisson Residual-L

**Date:** 2026-11-30  
**Framework:** Live dual-channel residual-L Superblock / Mirron cosmology (Tau package hard-rejected)  
**Query:** Define the initial-condition generator — a sampler that draws the inhomogeneous Poisson process for each of the six domains, applies the phase modulation, and optionally plants remnant seeds. Must be reproducible (seeded RNG).

## 1. Design Goals

The generator must:

- Produce independent particle sets for each of the six domains on the shared macroscopic chart.
- Realize the modulated intensity
  \[
  \lambda_a(\mathbf{x})=\lambda_0\Bigl(1+\alpha_0\sum_{\rm rem}\delta^{(3)}(\mathbf{x}-\mathbf{x}_{\rm rem})\Bigr)
  \prod_{g=1}^{g_{\rm max}}\bigl(1+\alpha_g\,\Theta_{\rm dom}^{(g,a)}(\mathbf{x})\bigr)
  \times\mathcal{M}(a)
  \]
  using the functional forms and example values already defined.
- Plant sparse remnant seeds first so that the hierarchical factors can be seeded by them.
- Be fully reproducible via a single integer seed.
- Remain compatible with equal-mass parcels, FoF-DG force kernel, cosmological integrator, laboratory-\(G\) match, dual-channel split, hard floor, kinematic UPS, and Tau rejection.

## 2. Algorithm (Rejection / Thinning Sampler)

**Inputs**
- Box volume \(V\) (or side \(L=V^{1/3}\)), periodic.
- Base intensity \(\lambda_0\).
- Coefficient set: \(\alpha_1,r,g_{\rm max},\mu,\varphi,\alpha_0,\langle N_{\rm rem}\rangle\) (example values or draws from the priors).
- Integer seed \(s\).

**Steps**
1. Initialize a seeded RNG (e.g., PCG64 or equivalent) with seed \(s\). All subsequent random draws use this generator.
2. **Remnant seeds (shared across domains or independent; example: shared):**
   - Expected number \(N_{\rm rem}=\langle N_{\rm rem}\rangle\times(V/\mathcal{V}_g)\).
   - Draw \(N_{\rm rem}\) uniformly in the box (or Poisson number then uniform). Record positions \(\{\mathbf{x}_{\rm rem}\}\).
3. For each domain \(a=1,\dots,6\):
   a. Compute the domain-phase factor \(\mathcal{M}(a)=1+\mu\cos(2\pi a/6+\varphi)\).
   b. Upper bound on intensity: \(\lambda_{\rm max}=\lambda_0(1+\alpha_0)\prod_g(1+\alpha_g)\mathcal{M}(a)\) (conservative; the product uses the maximum possible \(\Theta=1\)).
   c. Draw a homogeneous Poisson number of candidate points \(N_{\rm cand}\sim\mathrm{Poisson}(\lambda_{\rm max}V)\).
   d. Place the candidates uniformly in the box.
   e. For each candidate \(\mathbf{x}\):
      - Evaluate the true intensity \(\lambda_a(\mathbf{x})\) (remnant deltas approximated by a narrow kernel or by nearest-remnant boost if \(|\mathbf{x}-\mathbf{x}_{\rm rem}|<\epsilon_{\rm rem}\); hierarchical \(\Theta_{\rm dom}^{(g)}\) set to 1 only inside a small ball around each remnant for the initial slice, otherwise 0).
      - Accept the point with probability \(\lambda_a(\mathbf{x})/\lambda_{\rm max}\).
   f. Accepted points become the equal-mass parcels of domain \(a\), each carrying mass \(m_0\).

The hierarchical product is therefore “switched on” only near remnant seeds at \(t=0\); subsequent evolution under the FoF-DG force generates new dominant globs that can be used to update the intensity if on-the-fly particle creation is desired. For a pure initial-condition run the base + remnant + phase modulation is sufficient.

### Key
- \(V\), \(L\): simulation volume and side length
- \(\lambda_0\): base Poisson intensity
- \(\mathcal{M}(a)\): domain-phase factor (already defined)
- \(\lambda_{\rm max}\): conservative upper bound used for thinning
- \(N_{\rm cand}\): number of homogeneous candidates
- \(s\): integer RNG seed
- \(\{\mathbf{x}_{\rm rem}\}\): remnant positions
- \(\epsilon_{\rm rem}\): small radius inside which a remnant seeds \(\Theta_{\rm dom}=1\) at \(t=0\)
- \(m_0\): equal parcel mass

### Plain language
First scatter a few rare remnant “magnets” through the box. Then, for each of the six rooms, sprinkle candidate droplets uniformly and keep only those that the local intensity formula accepts. Rooms with a higher phase factor keep more droplets; droplets near a remnant are almost always kept. The whole sprinkling is controlled by one random-number seed so the same initial box can be regenerated exactly.

## 3. Reproducibility and Practical Notes

- A single 64-bit integer seed \(s\) initializes the RNG. All domain loops, remnant draws and acceptance decisions consume the stream in fixed order.
- Remnant boosts may be implemented as a top-hat or Gaussian kernel of width \(\epsilon_{\rm rem}\sim 0.01\bar{d}\) rather than true delta functions.
- For very large \(N\) the thinning loop can be replaced by a spatial grid: compute \(\lambda_a\) on cells, draw Poisson counts per cell, then place uniformly inside accepted cells.
- The generator outputs six lists of positions (and optionally velocities set to zero or to a small Zel’dovich displacement). These lists are handed directly to the cosmological integrator.

## 4. Compatibility and Status

- Independent per-domain sampling on the shared chart preserves residual centroid offsets.
- Remnant seeding + phase modulation recovers the order-of-magnitude \(1\,\%\) low-halo outlier rate once the system is evolved.
- Laboratory \(G\) match, dual-channel split (screening applied later by the integrator), hard floor, kinematic UPS and Tau rejection are untouched.
- No continuous free dark-matter density amplitude is introduced.

The generator is ready to supply initial conditions to the particle representation, coefficient set, FoF-DG force kernel and cosmological integrator already defined.

**End of session record.**
