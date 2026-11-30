# Session 2026-11-30: Exploration of N-body Simulation Techniques for Co-located Residual-L Dynamics

**Date:** 2026-11-30

**Question:** Explore N-body simulation techniques.

## Analytical Survey

Standard N-body techniques for collisionless gravitational systems map directly onto the Superblock residual-L multi-domain engine. Residual-L supplies the laboratory-\(G\) force; the six domains contribute additive residual-L masses on shared macroscopic coordinates. The dominant-glob rule (HFoF-DG) and domain-phase modulation enter as modifications to the force evaluation or to the particle masses.

### Core force solvers

1. **Direct summation (Particle-Particle, PP)**  
   Exact (up to softening)
   \[
   \mathbf{a}_i = -G\sum_{j\neq i}m_j\frac{\mathbf{x}_i-\mathbf{x}_j}{(|\mathbf{x}_i-\mathbf{x}_j|^2+\varepsilon^2)^{3/2}}
   \]
   Cost \(O(N^2)\). Suitable for the reduced six-body problem of domain centroids or for small hierarchical subsets. Softening \(\varepsilon\) regularizes close encounters and matches the earlier operational choice \(\varepsilon_\mathrm{soft}=0.05\,\bar{d}\).

2. **Barnes–Hut tree**  
   Hierarchical oct-tree multipole expansion. A cell of size \(s\) at distance \(d\) is accepted when \(s/d < \theta\) (opening angle, typically \(\theta=0.5\)). Cost \(O(N\log N)\). Natural host for the dominant-glob rule: the tree walk can be restricted or re-weighted once HFoF-DG has identified the largest coherent bound set.

3. **Particle-Mesh (PM)**  
   Density assignment to a grid, Poisson solve by FFT, force interpolation. Cost \(O(N + N_g\log N_g)\). Ideal for the long-range residual-L field and for the screened space-like channel \(\mathbf{a}_-\). Periodic boundary conditions are automatic.

4. **Hybrid TreePM / P\(^3\)M**  
   Long-range force by PM (or TreePM split), short-range correction by tree or direct sum. Standard for cosmological volumes. In the Superblock setting the long-range piece carries the dual-channel residual-L (time-like monopole + screened space-like push); the short-range piece carries the hierarchical and domain-phase corrections.

### Integrators and cosmological specifics

- Leapfrog (kick-drift-kick) is symplectic and second-order; widely used in TreePM codes (Gadget, etc.).
- Comoving coordinates with Hubble drag:
  \[
  \frac{d\mathbf{x}}{dt}=\frac{\mathbf{p}}{a^2 m},\qquad
  \frac{d\mathbf{p}}{dt}=-a m\nabla\Phi
  \]
  already specified in the earlier cosmological-integration session. The scale factor \(a(t)\) is external (background expansion); residual-L supplies \(\Phi\).
- Softening, adaptive time-steps, and tree opening angle remain free numerical parameters; priors already given (\(\theta=0.5\), \(\varepsilon_\mathrm{soft}=0.05\,\bar{d}\)).

### Mapping onto Superblock components

| Superblock element | N-body realization |
|--------------------|--------------------|
| Residual-L time-like channel | Newtonian force with laboratory \(G\) |
| Dominant-glob rule (HFoF-DG) | Tree-walk pruning or force re-routing to largest coherent set |
| Domain-phase modulation \(\mathcal{M}(\phi_a,\boldsymbol{\omega})\) | Time-dependent mass or force multiplier per domain |
| Six co-located domains | Additive residual-L masses on shared coordinates; residual offsets \(\boldsymbol{\delta x}_a\) generate multipoles |
| Screened space-like channel | Long-range PM force with efficiency \(\eta\) and screening function \(f_\mathrm{screen}\) |
| Initial conditions | Modulated inhomogeneous Poisson sampler (already defined) |

### Complete key
- \(N\): number of residual-L particles (parcels of mass \(m_0\))
- \(\varepsilon\): gravitational softening length
- \(\theta\): Barnes–Hut opening angle
- \(a(t)\): cosmological scale factor
- \(\mathbf{a}_-\): screened space-like residual-L acceleration
- HFoF-DG: hierarchical friends-of-friends dominant-glob selector
- TreePM: hybrid tree + particle-mesh force solver

## Plain Language

N-body codes are the standard way astronomers simulate how gravity gathers matter into galaxies and clusters. The same toolbox works for the Superblock. We can use a fast “tree” method or a grid method (or a mix of both) to compute the ordinary gravity that residual-L produces. The six domains simply add their residual-L masses together on the same spatial coordinates; the dominant-glob rule tells the code which clump is allowed to feel the force; and the gentle outward push of the space-like channel is added as a long-range correction that is switched off inside dense regions. Everything we have already defined—particle masses, co-location offsets, initial Poisson sampling, screening—drops straight into these existing algorithms.

## Status

No new dynamical postulate. The techniques are the standard collisionless N-body methods; residual-L supplies the force law that matches laboratory \(G\). Fully consistent with live locks.

---

*Session recorded 2026-11-30.*