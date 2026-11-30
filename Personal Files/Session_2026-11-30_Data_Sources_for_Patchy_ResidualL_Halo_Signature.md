# Session 2026-11-30: Data Sources for Patchy Residual-L Redshift Signature in Galactic Haloes

**Date:** 2026-11-30

**Question:** Is there a data source we can use to look for the patchy red/blue-shift signature in dark-matter (residual-L) haloes?

## Answer

Yes. The cleanest public data sets are high-quality HI and Hα rotation curves that already separate observed velocity from baryonic contributions.

### Primary recommendation
- **SPARC** (Spitzer Photometry and Accurate Rotation Curves): 175 late-type galaxies with 3.6 μm photometry and high-quality HI+Hα rotation curves. Public download: http://astroweb.case.edu/SPARC/
- Unified corpora that package SPARC + THINGS + LITTLE THINGS (+ WALLABY) are available on Zenodo (e.g. DOI 10.5281/zenodo.19563417).

The residual after subtracting the baryonic (disk + gas + bulge) rotation is precisely the velocity field that, under Superblock reading, is residual-L. Spatially resolved residuals already exist in the SPARC mass-model tables; a search for patchy or non-circular residual-L structure is a direct re-analysis of those residuals.

### Additional sources
- MaNGA integral-field Hα velocity maps (thousands of galaxies).
- THINGS / LITTLE THINGS HI cubes for high-resolution nearby systems.
- The existing research-tool SPARC module can be pointed at these residuals once the residual-L Doppler template is supplied.

### Complete key
- SPARC: public rotation-curve catalogue
- Residual-L: laboratory-\(G\) channel only

## Plain Language

Yes. The SPARC database already gives the observed rotation speed and the speed expected from the visible stars and gas for 175 galaxies. The difference is the residual that Superblock attributes to residual-L from co-located domains. Looking for patchy red-shift / blue-shift patterns means looking for non-circular or spatially varying structure in those already-published residuals. The data are free to download and the research tool already knows how to read them.

## Status

Public data available; no new observation required.

---

*Session recorded 2026-11-30.*