# Superblock Research Engine

Interactive research suite for **Superblock / Mirron** theory (William Brown).
The Gatlin Tau Universe / Tav Topology layer is **out of the live corpus**.

**Entry point:** `research_tool.py`

This tree replaces the July 2026 Tau-Superblock console. Live analyses use
Superblock / Mirron only. Always say **Mirron**, never soliton.

## What is live

- Six co-located 3+1D domains on an internal supersphere
- V_orb Scheme A (PDG increments on m_u; E6 ⊂ E8 axes)
- Mirron / Planck–Kerr 2-surface, r_M = ħc / Δ ≈ 0.6345 fm
- TEP floor Δ = m_π± · 7/π ≈ 310.986 MeV
- 8-phase clockwork Aut(O) ≅ G₂
- CCC bounce + Mirron / Planck–Kerr dynamic refresh
- SPARC emergent DM, DESI sound horizon, CMS 7-fold clockwork, Casimir shape tests
- Locked spin-down dark-energy share (author ruling, 2026-12-28): F_η = 1 / (1 + R_SB) = 1 / (1 + 5.4015) ≈ 0.156213, with the orbital-friction brake Ω_orb = 0.02. This is recorded here and in the published [DESI paper](<Personal Files/papers/DESI_DR2_Published_Locked_Feta_and_Corpus_Update--Session_2026-12-28.md>); the older diagnostic modules retain their own evaluation settings.

## Key for the mass floor and dark-energy share

- Δ: clock-derived mass floor. m_π± = 139.57039 MeV: charged-pion mass. 7/π: half-bounce clock factor.
- r_M: Mirron radius. ħc: reduced Planck constant times the speed of light.
- F_η: fraction of present-day dark energy carried by the Prime rotational spin-down channel. R_SB = 5.4015: Ansatz-A ratio of hidden-domain matter to Prime-domain matter.
- Ω_orb = 0.02: orbital/rotational angular-momentum friction that slows expansion.

In plain language, the smallest mass scale now uses your 14 December 2026 ruling, and the share of dark energy carried by rotational spin-down uses your 28 December 2026 ruling.

## What is out

- τ = 7 h⁻¹ Mpc compact S¹, 142857 KK comb, RGC-as-cosmological-backend
- Entire 2026-09-21 7 Mpc 5D / seventh-phase aside
- Φ₇ pin-drop / Coleman bounce rewrite
- WilfiCon eTB/eWS as a module
- Casimir bound-energy residual search (dropped 2026-09-15)

See `CORPUS.md`.

## Quick start

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python research_tool.py --help
python research_tool.py geometry
python research_tool.py sparc
python research_tool.py desi --gamma 10.74
python research_tool.py cms
python research_tool.py casimir
python research_tool.py bounce
python research_tool.py corpus
```

## Layout

```
research_tool.py   # CLI
sb_engine/         # Superblock engines (no Tau)
CORPUS.md          # IN / OUT / HOLD ledger
Personal Files/    # archive-only notes, not live inputs
```

## License

Research code. Dataset artifacts are not in the repo.
