# Session 2026-11-30: Deriving a Multi-Domain N-Body Realization from the Corpus?

**Date:** 2026-11-30  
**Framework:** Live dual-channel residual-L Superblock / Mirron cosmology (Tau package hard-rejected)  
**Query:** Can we derive a multi-domain N-body realization from the corpus? If not, what information would be needed to do so?

## 1. Current Corpus Status on N-Body Realizations

The live corpus supplies:

- Schematic residual-L force under the dominant-glob rule (time-like channel normalized to laboratory \(G\)).
- Randomizing set as an inhomogeneous Poisson point process with hierarchical intensity modulation:
  \[
  \lambda_a(\mathbf{x})=\lambda_0\prod_{g=1}^{g_{\rm max}}\bigl(1+\alpha_g\,\Theta_{\rm dom}^{(g,a)}(\mathbf{x})\bigr)\times\mathcal{M}(\phi_a,\boldsymbol{\omega}).
  \]
- Six co-located domains; residual-L contributions sum for shared Mirron/Kerr structures (approximate \(6\times\) mass budget).
- Domain-phase orbital modulation \(\mathcal{M}\) and optional prior-aeon remnant seeds as phenomenological factors.
- Research-tool modules (SPARC, DESI, CMS, Casimir, bounce, geometry, neutron) implement phenomenological fits or planted diagnostics, not dynamical N-body evolution of discrete parcels.

No file in the repository (research_tool.py, sb_engine/*, Personal Files, CORPUS.md) contains a numerical N-body integrator, particle-mesh or tree-code implementation, operational algorithm for \(\Theta_{\rm dom}\) on discrete particles, or fixed numerical values for the intensity coefficients that would allow immediate extraction of a runnable multi-domain realization.

**Conclusion:** A multi-domain N-body realization cannot be derived (i.e., extracted ready-to-run) from the existing corpus. The corpus provides the conceptual skeleton and the statistical description of the initial intensity; it does not provide the dynamical engine.

### Complete key (this section)
- \(\lambda_a(\mathbf{x})\): modulated Poisson intensity in domain \(a\)
- \(\lambda_0\): base intensity
- \(\alpha_g\): hierarchical enhancement coefficients (phenomenological)
- \(\Theta_{\rm dom}^{(g,a)}\): dominant-glob indicator (schematic)
- \(\mathcal{M}(\phi_a,\boldsymbol{\omega})\): domain-phase orbital modulation (phenomenological)
- Research tool: diagnostic/phenomenological suite only

## 2. Information Required to Construct a Multi-Domain N-Body Realization

To turn the schematic into a numerical realization the following must be supplied (or chosen as free parameters to be constrained by data):

1. **Operational dominant-glob rule**  
   A discrete algorithm that, for a set of particles, identifies the largest coherent bound set and routes the residual-L force exclusively to its center of gravity. Candidates: friends-of-friends with hierarchical merging, or a force calculation that softens or suppresses contributions from sub-dominant subsets. Without this, \(\Theta_{\rm dom}\) remains non-computable.

2. **Explicit functional forms and numerical values (or priors)** for  
   - hierarchical coefficients \(\alpha_g\) (one per level \(g\)),  
   - domain-phase modulation \(\mathcal{M}(\phi_a,\boldsymbol{\omega})\) (functional dependence on the six phase offsets and any angular velocities),  
   - remnant-seed density and enhancement \(\alpha_0\), \(\lambda_{\rm rem}\).  
   These are currently free phenomenological parameters.

3. **Particle representation and co-location map**  
   - Equal-mass parcels \(m_0\) (nucleon-third or dressing-share scale) per domain, or a spectrum.  
   - Whether domain particles share identical comoving positions (strict co-location) or are sampled independently and then projected onto the shared macroscopic coordinates.  
   - How residual-L masses are summed across domains for the shared force calculation.

4. **Cosmological integration details**  
   - Comoving coordinates, Hubble drag, and scale-factor evolution consistent with the dual-channel split (time-like attraction + screened space-like push).  
   - Softening length, time-step criterion, and tree/PM opening angle.  
   - Screening prescription that keeps the space-like channel \(\eta\)-suppressed inside developing cores.

5. **Initial-condition generator**  
   Sampler that draws the inhomogeneous Poisson process for each of the six domains, applies the phase modulation, and optionally plants remnant seeds. Must be reproducible (seeded RNG).

6. **For gravitic-echo extraction (optional but relevant to prior query)**  
   - Multipole decomposition of the residual domain-centroid offsets \(\delta\mathbf{x}_a\).  
   - Coupling to a post-Newtonian or numerical-relativity waveform generator that can accept small time-dependent multipole perturbations on top of the leading monopole binary.

### Complete key (requirements)
- \(\Theta_{\rm dom}\): must become an algorithmic function on particle sets
- \(\alpha_g\), \(\mathcal{M}\), \(\lambda_{\rm rem}\): must be given numerical values or sampling distributions
- \(m_0\): parcel mass
- \(\delta\mathbf{x}_a\): domain-centroid offsets (output of the realization)
- Softening length, time-step \(\Delta t\), opening angle: standard N-body numerical parameters
- \(\eta\): space-like efficiency (screening rule needed)

## 3. Plain-language reading

The corpus tells us *how the sprinkling should be biased* (Poisson droplets that stick more tightly wherever a big clump already exists, with a six-fold phase twist) and *how gravity should pull* (only the biggest clump’s center of gravity feels the full laboratory-strength force). It does not hand us a working computer program that actually moves millions of droplets around under that rule, nor does it fix the numerical strength of the bias or the phase twist.

To build the program we need: (1) a concrete rule for “which clump is biggest” that a computer can apply to a list of particles, (2) numbers for how strongly the bias and the phase twist act, (3) a decision about whether the six rooms share exactly the same droplet positions or only the same floor plan, (4) the usual N-body housekeeping (how big a time step, how to handle cosmic expansion, how to soften close encounters), and (5) a way to start the droplets in the right random but biased pattern. Once those pieces exist, the same code can also measure the small misalignments that produce gravitic echoes.

## 4. Minimal Viable Path Forward (non-locking)

- Implement a single-domain prototype first: sample the modulated Poisson intensity, evolve under a simple hierarchical force (e.g., recursive friends-of-friends + monopole), and recover the expected residual-L halo profiles and low-halo outlier fraction.
- Extend to six domains by summing residual-L masses at each force evaluation while keeping particle lists independent.
- Constrain \(\alpha_g\) and \(\mathcal{M}\) against SPARC rotation curves and the observed rarity of low dark-halo systems.
- Only after the monopole dynamics are stable, add multipole extraction for echo estimates.

All of the above remains compatible with laboratory-\(G\) match via dominant-glob residual-L, dual-channel split, hard floor \(\Delta=313.1\,\mathrm{MeV}\), kinematic UPS, and Tau rejection. No new continuous free dark-matter density amplitude is introduced.

## 5. Status

The corpus does not contain a derivable multi-domain N-body realization. The information listed in §2 is required before such a realization can be constructed. The construction itself is a numerical engineering task consistent with existing locks; it does not alter the analytic skeleton.

**End of session record.**
