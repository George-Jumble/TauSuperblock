# Session 2026-11-30: Particle Representation and Co-Location Map for Multi-Domain Residual-L N-Body

**Date:** 2026-11-30  
**Framework:** Live dual-channel residual-L Superblock / Mirron cosmology (Tau package hard-rejected)  
**Query:** Define the particle representation and co-location map: equal-mass parcels \(m_0\) (or spectrum) per domain; strict co-location versus independent sampling; and how residual-L masses are summed across domains for the shared force calculation.

## 1. Design Goals

The representation must:

- Realize six co-located domains that share macroscopic coordinates.
- Use equal-mass parcels consistent with the Poisson randomizing set.
- Allow independent sampling of the modulated intensity in each domain (so that domain-phase \(\mathcal{M}(a)\) and remnant seeds can differ).
- Sum residual-L masses across domains when evaluating the dominant-glob force (recovering the \(6\times\) mass-budget factor for shared Mirron/Kerr structures).
- Remain compatible with FoF-DG / HFoF-DG, the explicit coefficient forms already defined, laboratory-\(G\) match, dual-channel split, hard floor, kinematic UPS, and Tau rejection.

## 2. Parcel Mass \(m_0\)

**Choice:** equal-mass parcels, same value in every domain.

\[
m_i^{(a)}=m_0\qquad\text{for all particles }i\text{ and all domains }a=1,\dots,6.
\]

\(m_0\) is a numerical resolution parameter of the N-body realization, not the microscopic TEP floor. The hard floor \(\Delta=313.1\,\mathrm{MeV}\) remains the Compton dual of the Mirron radius \(r_M\) and does not set the parcel mass. In practice \(m_0\) is chosen so that a galaxy-scale volume contains \(\sim 10^3\)–\(10^5\) parcels (sufficient for FoF group finding). A mass spectrum can be introduced later as a non-locking extension; the equal-mass idealization is retained for the first implementation.

### Key
- \(m_0\): equal parcel mass (resolution parameter)
- \(m_i^{(a)}\): mass of particle \(i\) in domain \(a\)
- \(\Delta=313.1\,\mathrm{MeV}\): hard TEP floor (independent of \(m_0\))

### Plain language
Every droplet has the same mass. That mass is chosen for numerical convenience so that a galaxy-sized region contains thousands of droplets; it is not the tiny infrared energy scale of the Mirron.

## 3. Sampling and Co-Location Map

**Choice:** independent sampling per domain, followed by projection onto shared macroscopic coordinates.

For each domain \(a=1,\dots,6\):

1. Draw an independent inhomogeneous Poisson point process of intensity
   \[
   \lambda_a(\mathbf{x})=\lambda_0\Bigl(1+\alpha_0\sum_{\rm rem}\delta^{(3)}(\mathbf{x}-\mathbf{x}_{\rm rem})\Bigr)
   \prod_{g}\bigl(1+\alpha_g\,\Theta_{\rm dom}^{(g,a)}(\mathbf{x})\bigr)
   \times\mathcal{M}(a)
   \]
   (using the functional forms and example values already defined).
2. The resulting particle positions \(\{\mathbf{x}_i^{(a)}\}\) live on the common macroscopic coordinate chart. They are therefore co-located in the sense that all six sets inhabit the same 3-dimensional volume; they are not forced to occupy identical numerical coordinates.

Strict identity of coordinates (every domain having a particle at exactly the same points) is rejected: it would erase the independent Poisson realizations and the domain-phase modulation that generate residual centroid offsets (the gravitic echoes).

### Key
- \(\lambda_a(\mathbf{x})\): modulated intensity of domain \(a\)
- \(\mathbf{x}_i^{(a)}\): comoving position of particle \(i\) in domain \(a\)
- Shared macroscopic chart: the single 3-dimensional coordinate system on which all six particle sets are placed

### Plain language
Each of the six rooms is sprinkled independently with its own biased Poisson pattern (different phase preference, different remnant seeds). All sprinklings are laid down on the same floor plan. The droplets do not have to sit on top of one another; they only have to live in the same room coordinates.

## 4. Residual-L Mass Summation for the Shared Force

When the FoF-DG (or HFoF-DG) algorithm is run, groups are identified on the union of all particles from all domains (or, equivalently, FoF is performed once on the shared coordinates while tagging domain membership).

For any FoF group \(\mathcal{G}_s\) the residual-L mass that sources the time-like channel is the sum over domains:
\[
M_{\rm RL}(\mathcal{G}_s)=\sum_{a=1}^{6}\sum_{i\in\mathcal{G}_s^{(a)}}m_0,
\]
where \(\mathcal{G}_s^{(a)}\) denotes the particles of domain \(a\) that belong to the group.  

The dominant glob \(\mathcal{G}^*\) is the group of largest \(M_{\rm RL}\). Its center of gravity is the mass-weighted average using the same summed masses.  

The residual-L force on every particle (regardless of domain) is then the monopole of this summed dominant mass:
\[
\mathbf{F}_j=-G_{\rm lab}\,m_0\,M_{\rm RL}^*\,\frac{\mathbf{x}_j-\mathbf{x}^*}{|\mathbf{x}_j-\mathbf{x}^*|^3+\epsilon_{\rm soft}^3}.
\]
Because the six domains contribute additively to \(M_{\rm RL}^*\), shared Mirron/Kerr structures automatically receive the approximate \(6\times\) mass budget.

Sub-dominant groups in any domain contribute only through the hierarchical levels of HFoF-DG; they do not generate an independent residual-L force outside the dominant-glob rule.

### Key
- \(M_{\rm RL}(\mathcal{G}_s)\): residual-L mass of group \(s\) (summed over domains)
- \(\mathcal{G}_s^{(a)}\): particles of domain \(a\) inside group \(s\)
- \(M_{\rm RL}^*\), \(\mathbf{x}^*\): residual-L mass and center of the dominant glob
- \(G_{\rm lab}\): laboratory gravitational constant
- \(\mathbf{F}_j\): residual-L force on particle \(j\)

### Plain language
When the computer looks for the biggest clump it adds up the droplets from all six rooms that happen to lie inside the same linking sphere. The total weight of that multi-room clump is what pulls every droplet. Because six rooms contribute, the shared black-hole structures feel roughly six times the mass that a single room would supply.

## 5. Compatibility and Status

- Laboratory \(G\) remains the normalization of the time-like channel via the dominant-glob rule.
- Space-like channel stays screened inside cores (\(\eta\) free, unaffected).
- Hard floor, kinematic UPS, and Tau rejection are untouched.
- Independent per-domain sampling preserves the residual centroid offsets needed for gravitic echoes.
- Equal-mass parcels keep the first implementation simple; a spectrum is a later non-locking option.
- No continuous free dark-matter density amplitude is introduced.

The representation is ready to be paired with the FoF-DG force kernel and the coefficient set already defined.

**End of session record.**
