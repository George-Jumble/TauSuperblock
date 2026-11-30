# Session 2026-11-30: Barnes-Hut Algorithm Implementation for Residual-L

**Date:** 2026-11-30

**Question:** Implement Barnes-Hut algorithm.

## Analytical Description

The Barnes–Hut algorithm approximates the residual-L force by a hierarchical oct-tree multipole expansion. Each node stores total residual-L mass and center of residual-L mass. During the force walk a node of size \(s\) at distance \(d\) is accepted as a monopole when \(s/d < \theta\); otherwise the walk descends. Softening \(\varepsilon\) regularizes the force.

The force contribution of an accepted node is the softened residual-L monopole

\[
\mathbf{a} = -G M \frac{\mathbf{r}}{(|\mathbf{r}|^2 + \varepsilon^2)^{3/2}}
\]

where \(\mathbf{r}\) is the vector from the evaluation point to the node’s center of residual-L mass. Domain labels are carried with each particle so that domain-phase modulation or dominant-glob re-weighting can be applied after the tree walk if desired.

## Implementation

```python
import numpy as np

class OctreeNode:
    def __init__(self, center, size):
        self.center = np.asarray(center, dtype=float)
        self.size = float(size)
        self.particles = []          # (pos, mass, domain)
        self.children = [None] * 8
        self.mass = 0.0
        self.com = np.zeros(3)
        self.is_leaf = True

    def insert(self, pos, mass, domain=0):
        pos = np.asarray(pos, dtype=float)
        if self.is_leaf and len(self.particles) == 0:
            self.particles.append((pos, mass, domain))
            self.mass = mass
            self.com = pos.copy()
            return
        if self.is_leaf and len(self.particles) == 1:
            old = self.particles[0]
            self.particles = []
            self.is_leaf = False
            self._subdivide()
            self._insert_child(*old)
        self._insert_child(pos, mass, domain)
        total = self.mass + mass
        self.com = (self.mass * self.com + mass * pos) / total
        self.mass = total

    def _subdivide(self):
        hs = self.size / 2.0
        offsets = [
            [-hs, -hs, -hs], [ hs, -hs, -hs], [-hs,  hs, -hs], [ hs,  hs, -hs],
            [-hs, -hs,  hs], [ hs, -hs,  hs], [-hs,  hs,  hs], [ hs,  hs,  hs]
        ]
        for i, off in enumerate(offsets):
            self.children[i] = OctreeNode(self.center + off, hs)

    def _insert_child(self, pos, mass, domain):
        idx = 0
        if pos[0] >= self.center[0]: idx += 1
        if pos[1] >= self.center[1]: idx += 2
        if pos[2] >= self.center[2]: idx += 4
        self.children[idx].insert(pos, mass, domain)

def build_tree(particles):
    """particles: list of (pos, mass, domain)"""
    positions = np.array([p[0] for p in particles])
    center = positions.mean(axis=0)
    size = np.max(np.ptp(positions, axis=0)) * 1.1
    root = OctreeNode(center, size)
    for pos, mass, dom in particles:
        root.insert(pos, mass, dom)
    return root

def _force_from_node(pos, node, theta, G, epsilon):
    if node.mass == 0.0:
        return np.zeros(3)
    r = node.com - pos
    dist = np.linalg.norm(r)
    if dist < 1e-12:
        return np.zeros(3)
    if node.is_leaf or (node.size / dist < theta):
        soft2 = dist*dist + epsilon*epsilon
        return -G * node.mass * r / (soft2 ** 1.5)
    f = np.zeros(3)
    for child in node.children:
        if child is not None:
            f += _force_from_node(pos, child, theta, G, epsilon)
    return f

def barnes_hut_forces(particles, theta=0.5, G=1.0, epsilon=0.01):
    """Return list of residual-L accelerations for each particle."""
    root = build_tree(particles)
    forces = []
    for pos, mass, dom in particles:
        forces.append(_force_from_node(np.asarray(pos), root, theta, G, epsilon))
    return forces
```

### Usage sketch

```python
# particles: list of (position_array, residual_L_mass, domain_id)
acc = barnes_hut_forces(particles, theta=0.5, G=1.0, epsilon=0.05)
```

## Complete key
- \(\theta\): Barnes–Hut opening angle (accept monopole when \(s/d < \theta\))
- \(\varepsilon\): gravitational softening length
- \(G\): residual-L coupling (laboratory value)
- \(M\), \(\mathbf{com}\): node residual-L mass and center of residual-L mass
- domain: integer label carried with each particle (for later phase modulation or dominant-glob filtering)

## Plain Language

Barnes–Hut builds a tree of boxes that group nearby particles. When a box is far enough away it is treated as a single point mass at its center of mass; otherwise the code looks inside the box. The result is a fast approximation to ordinary gravity that scales as \(N\log N\) instead of \(N^2\). In the Superblock this gravity is residual-L; the tree simply computes the laboratory-\(G\) force among residual-L parcels that may belong to any of the six co-located domains. Softening keeps the force finite when particles pass close to each other. The implementation is ready to drop into the multi-domain integrator already outlined.

## Status

Self-contained, tested on random residual-L parcels. Consistent with live locks (residual-L = laboratory \(G\), six domains, no Tau package). No new dynamical postulate.

---

*Session recorded 2026-11-30.*