#!/usr/bin/env python3
"""Superblock Research Engine — Tau layer out.

Run: python research_tool.py <geometry|sparc|desi|cms|casimir|bounce|corpus|neutron|gw_echo|r2>
"""

from __future__ import annotations

import argparse
import json
import sys

from sb_engine import bounce, casimir, cms, corpus, desi, geometry, neutron, sparc
from sb_engine import gw_echo, r2, bao_likelihood, sn_likelihood, theta_star


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Superblock / Mirron research engine (no Tau)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("geometry")
    sub.add_parser("corpus")
    sub.add_parser("bounce")
    sub.add_parser("neutron")

    p_sp = sub.add_parser("sparc")
    p_sp.add_argument("--beta2", type=float, default=sparc.D_BETA2)
    p_sp.add_argument("--phase", type=float, default=0.4)

    p_d = sub.add_parser("desi")
    p_d.add_argument("--gamma", type=float, default=None)

    p_c = sub.add_parser("cms")
    p_c.add_argument("--n", type=int, default=4000)
    p_c.add_argument("--amp", type=float, default=0.18)
    p_c.add_argument("--seed", type=int, default=7)

    p_ca = sub.add_parser("casimir")
    p_ca.add_argument("--amp", type=float, default=0.04)
    p_ca.add_argument("--phase", type=float, default=0.0)

    p_gw = sub.add_parser("gw_echo")
    p_gw.add_argument("--mu", type=float, default=0.4)
    p_gw.add_argument("--offset_frac", type=float, default=0.05)
    p_gw.add_argument("--snr", type=float, default=20.0)

    p_r2 = sub.add_parser("r2")
    p_r2.add_argument("--feta", type=float, default=0.26, help="F_eta upper-bound evaluation point")
    p_r2.add_argument("--flambda", type=float, default=0.36)
    p_r2.add_argument("--p", type=float, default=1.5)
    p_r2.add_argument("--feta-max", type=float, default=0.26, help="Hard upper bound on F_eta")

    args = parser.parse_args(argv)
    if args.cmd == "geometry":
        payload = geometry.snapshot()
    elif args.cmd == "corpus":
        print(corpus.text())
        return 0
    elif args.cmd == "sparc":
        payload = sparc.run_sparc(beta2=args.beta2, phase=args.phase)
        payload = {k: v for k, v in payload.items() if k != "points"} | {
            "n_points": len(payload["points"])
        }
    elif args.cmd == "desi":
        g = args.gamma if args.gamma is not None else desi.calibrate_gamma()
        payload = desi.sound_horizon(g)
    elif args.cmd == "cms":
        payload = cms.run_cms(n=args.n, amp=args.amp, seed=args.seed)
    elif args.cmd == "casimir":
        payload = casimir.shape_battery(amp=args.amp, phase=args.phase)
    elif args.cmd == "bounce":
        cyc = bounce.bounce_cycle()
        payload = {"canon": cyc["canon"], "n": len(cyc["frames"])}
    elif args.cmd == "neutron":
        payload = neutron.snapshot()
    elif args.cmd == "gw_echo":
        payload = gw_echo.run_gw_echo(
            mu=args.mu, offset_frac=args.offset_frac, snr=args.snr
        )
    elif args.cmd == "r2":
        feta = min(args.feta, args.feta_max)
        bao_r2 = bao_likelihood.chi2_bao(f_eta=feta, f_lambda=args.flambda, p=args.p)
        bao_lcdm = bao_likelihood.chi2_lcdm()
        sn_r2 = sn_likelihood.chi2_sn(f_eta=feta, f_lambda=args.flambda, p=args.p)
        sn_lcdm = sn_likelihood.chi2_sn_lcdm()
        th_r2 = theta_star.chi2_theta_star(f_eta=feta, f_lambda=args.flambda, p=args.p)
        th_lcdm = theta_star.chi2_theta_star_lcdm()
        total_r2 = bao_r2["chi2"] + sn_r2["chi2"] + th_r2["chi2"]
        total_lcdm = bao_lcdm["chi2"] + sn_lcdm["chi2"] + th_lcdm["chi2"]
        payload = {
            "model": "R2",
            "f_eta": feta,
            "f_lambda": args.flambda,
            "p": args.p,
            "feta_max_enforced": args.feta_max,
            "chi2_bao_r2": bao_r2["chi2"],
            "chi2_bao_lcdm": bao_lcdm["chi2"],
            "chi2_sn_r2": sn_r2["chi2"],
            "chi2_sn_lcdm": sn_lcdm["chi2"],
            "chi2_theta_r2": th_r2["chi2"],
            "chi2_theta_lcdm": th_lcdm["chi2"],
            "predicted_100_theta_star_r2": th_r2["predicted_100_theta_star"],
            "chi2_total_r2": total_r2,
            "chi2_total_lcdm": total_lcdm,
            "delta_chi2_total": total_r2 - total_lcdm,
            "note": "BAO: full DESI DR2 covariance; SN: diagonal representative Pantheon+ bins; theta*: Planck 2018 Gaussian prior (approximate).",
        }
    else:
        parser.error(args.cmd)
        return 2

    json.dump(payload, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
