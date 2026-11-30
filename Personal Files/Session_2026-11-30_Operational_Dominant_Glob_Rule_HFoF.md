# Session 2026-11-30: Operational Dominant-Glob Rule via Hierarchical Friends-of-Friends

**Date:** 2026-11-30  
**Framework:** Live dual-channel residual-L Superblock / Mirron cosmology (Tau package hard-rejected)  
**Query:** Create an operational dominant-glob rule — a discrete algorithm that, for a set of particles, identifies the largest coherent bound set and routes the residual-L force exclusively to its center of gravity.

## 1. Design Goals

The algorithm must:

- Turn the schematic selector \(\Theta_{\rm dom}\) into a computable function on a finite particle list.
- Identify coherent bound sets by spatial proximity (Friends-of-Friends) at one or more hierarchical linking lengths.
- Select the largest (by mass) coherent set as the dominant glob.
- Route residual-L forces so that laboratory \(G\) is realized exclusively through the center of gravity of that dominant set (or of the largest set containing each particle in a hierarchical version).
- Remain compatible with equal-mass parcels, the modulated Poisson intensity, dual-channel residual-L, and the existing locks.

## 2. Single-Level Friends-of-Friends Dominant-Glob Algorithm (FoF-DG)

### Input
Particle set \(\mathcal{P} = \{(\mathbf{x}_i, m_i)\}_{i=1}^N\) with \(m_i = m_0\) (equal-mass idealization).  
Simulation volume \(V\) (or periodic box side \(L = V^{1/3}\)).  
Linking-length parameter \(b\) (dimensionless; conventional cosmological value \(b \approx 0.2\)).

### Steps
1. Mean inter-particle separation:
   \[
   \bar{d} = \bigl(V/N\bigr)^{1/3}.
   \]
2. Linking length:
   \[
   \ell = b\,\bar{d}.
   \]
3. Friends-of-Friends clustering: two particles \(i\) and \(j\) are friends if \(|\mathbf{x}_i - \mathbf{x}_j| < \ell\). Groups are the connected components of this relation. Denote the groups \(\{\mathcal{G}_s\}_{s=1}^{N_g}\).
4. Dominant glob:
   \[
   \mathcal{G}^* = \arg\max_s \sum_{i\in\mathcal{G}_s} m_i, \qquad
   M^* = \sum_{i\in\mathcal{G}^*} m_i, \qquad
   \mathbf{x}^* = \frac{1}{M^*}\sum_{i\in\mathcal{G}^*} m_i\mathbf{x}_i.
   \]
5. Residual-L force on every particle \(j\) (whether inside \(\mathcal{G}^*\) or not):
   \[
   \mathbf{F}_j = -G_{\rm lab}\, m_j\, M^*\, \frac{\mathbf{x}_j - \mathbf{x}^*}{|\mathbf{x}_j - \mathbf{x}^*|^3 + \epsilon_{\rm soft}^3},
   \]
   where \(\epsilon_{\rm soft}\) is a softening length (optional, to regularize the monopole).  

   Equivalently, in the pairwise form of the earlier corpus equation,
   \[
   \Theta_{\rm dom}(\mathbf{x}_j,\mathbf{x}_k) = 
   \begin{cases}
   1 & \text{if }k\in\mathcal{G}^*,\\
   0 & \text{otherwise}.
   \end{cases}
   \]
   The sum over \(k\in\mathcal{G}^*\) then collapses to the monopole above when the group is treated as concentrated at its center of gravity (or when the force is evaluated exactly and then replaced by the monopole for particles outside a softening sphere).

### Complete key
- \(\mathcal{P}\): particle set
- \(N\): number of particles
- \(m_0\), \(m_i\): equal parcel mass
- \(V\): simulation volume
- \(\bar{d}\): mean inter-particle separation
- \(b\): linking-length parameter (dimensionless)
- \(\ell\): absolute linking length
- \(\mathcal{G}_s\): FoF group \(s\)
- \(\mathcal{G}^*\): dominant glob (largest mass)
- \(M^*\): mass of dominant glob
- \(\mathbf{x}^*\): center of gravity of dominant glob
- \(G_{\rm lab}\): laboratory gravitational constant (time-like residual-L normalization)
- \(\mathbf{F}_j\): residual-L force on particle \(j\)
- \(\epsilon_{\rm soft}\): softening length
- \(\Theta_{\rm dom}\): dominant-glob selector (1 only for partners inside \(\mathcal{G}^*\))

### Plain language
Draw a sphere of fixed radius around every droplet. Any droplets that touch through a chain of overlapping spheres belong to the same clump. The clump that contains the most droplets is declared the dominant glob. Every droplet in the whole box — inside that clump or outside — is then pulled toward the center of mass of that single dominant clump with laboratory strength \(G\). Sub-dominant clumps exert no residual-L force. The result is that the largest coherent set monopolizes the gravitational pull, exactly as the dominant-glob rule requires.

## 3. Hierarchical Extension (HFoF-DG)

To realize the multi-level intensity modulation \(\prod_g(1+\alpha_g\Theta_{\rm dom}^{(g)})\):

1. Choose a decreasing sequence of linking parameters \(b_1 > b_2 > \dots > b_{g_{\rm max}}\) (larger \(b\) finds looser, larger-scale groups).
2. At each level \(g\) run FoF with \(\ell_g = b_g\bar{d}\) and identify the dominant group \(\mathcal{G}_g^*\) of that level, its mass \(M_g^*\) and center \(\mathbf{x}_g^*\).
3. Force on particle \(j\):
   \[
   \mathbf{F}_j = -G_{\rm lab}\, m_j \sum_{g=1}^{g_{\rm max}} w_g\, M_g^*\, \frac{\mathbf{x}_j - \mathbf{x}_g^*}{|\mathbf{x}_j - \mathbf{x}_g^*|^3 + \epsilon_{\rm soft}^3},
   \]
   where the weights \(w_g\) may be chosen proportional to \(\alpha_g\) or simply \(w_g = 1\) (the largest-scale term usually dominates).  

   Particles that belong to a tight sub-group still feel the larger-scale dominant centers, implementing the hierarchical cascade.

### Additional key
- \(b_g\): linking parameter at hierarchical level \(g\)
- \(\mathcal{G}_g^*\), \(M_g^*\), \(\mathbf{x}_g^*\): dominant glob, mass and center at level \(g\)
- \(w_g\): optional level weight
- \(g_{\rm max}\): deepest hierarchical level retained

### Plain language
First find the biggest loose clump (large linking length). Then, inside the same particle list, find the biggest tighter clump (smaller linking length), and so on. Every droplet is pulled toward the center of each of these successive dominant clumps, strongest toward the largest one. Accidental over-densities therefore amplify at every scale exactly as the modulated Poisson intensity requires.

## 4. Implementation Notes (non-locking)

- FoF can be realized with a union-find (disjoint-set) structure after a spatial hash or kd-tree neighbor search; complexity \(\mathcal{O}(N\log N)\) per level.
- Periodic boundary conditions are handled by the usual minimum-image convention inside the neighbor search.
- Softening \(\epsilon_{\rm soft}\sim 0.01\bar{d}\)–\(0.1\bar{d}\) prevents divergences when a particle sits near \(\mathbf{x}^*\).
- The same algorithm supplies the indicators \(\Theta_{\rm dom}^{(g)}(\mathbf{x})\) needed to raise the Poisson intensity for the next generation of particles or for on-the-fly refinement.
- Compatible with laboratory-\(G\) match (the prefactor remains \(G_{\rm lab}\)), dual-channel split (space-like channel still screened inside cores), hard floor, kinematic UPS, and Tau rejection.
- Does not introduce a continuous free dark-matter density amplitude.

## 5. Status

The FoF-DG (and its hierarchical extension HFoF-DG) is an operational discrete algorithm that realizes the dominant-glob rule. It can be coded directly and used as the force kernel of a future multi-domain N-body realization. All free numerical choices (\(b\), \(b_g\), \(\epsilon_{\rm soft}\), \(w_g\)) are phenomenological and can be constrained later against SPARC and low-halo outlier statistics.

**End of session record.**
