#!/usr/bin/env python3
"""Fill the v1.1 DRAFT days that ft11_signal.py never computed (it only computes the newest day).

For every session with enough data that has no signals_v11/v11_<D>.json, except the newest one, run the SAME
ft11_signal.build on the data up to D only (no look-ahead) and write it to a SEPARATE folder, marked "susulan".
ledger.py never reads that folder, so a backfilled day can never become an order in the Rp1 juta book.
Reporting only. Usage: ft11_susulan.py <ringkasan_dir> <signals_dir> <susulan_dir> <out_dir>
"""
import glob
import json
import os
import statistics as st
import sys

try:
    from forward_test import ft11_signal, ft_eval
except ImportError:  # run as a script
    import ft11_signal
    import ft_eval

OPEN_STATES = {"terbuka", "menunggu_isi", "belum_ada_data"}


def backfill(days, sig_dir, out_dir):
    if os.path.abspath(sig_dir) == os.path.abspath(out_dir):
        raise ValueError("susulan folder must differ from the signals folder")
    dates = sorted(days)
    os.makedirs(out_dir, exist_ok=True)
    for old in glob.glob(os.path.join(out_dir, "v11_*.json")):
        os.remove(old)  # derived data: always rebuilt from the day files
    made = []
    for i, D in enumerate(dates[:-1]):
        if i + 1 < ft11_signal.MIN_SESSIONS or os.path.exists(os.path.join(sig_dir, f"v11_{D}.json")):
            continue
        res = ft11_signal.build({d: days[d] for d in dates[: i + 1]})
        res["susulan"] = True
        with open(os.path.join(out_dir, f"v11_{D}.json"), "w", encoding="utf-8") as f:
            json.dump(res, f, indent=1, ensure_ascii=False)
        made.append(D)
    return made


def totals(report):
    """Mean over signal days (EVAL_SPEC unit) of signal and control net, for all days and for finished days."""
    out = {}
    for name, done_only in (("semua", False), ("selesai", True)):
        rows = [r for r in report
                if r["signals"]["mean_net"] is not None and r["controls"]["mean_net"] is not None
                and not (done_only and OPEN_STATES & (set(r["signals"]["counts"]) | set(r["controls"]["counts"])))]
        if rows:
            s = st.mean(r["signals"]["mean_net"] for r in rows)
            c = st.mean(r["controls"]["mean_net"] for r in rows)
            out[name] = (len(rows), s, c, s - c)
        else:
            out[name] = (0, None, None, None)
    return out


def render(eval_days, sig_dir, out_dir, made):
    on_time = ft_eval.build(eval_days, sig_dir)
    late = ft_eval.build(eval_days, out_dir)
    L = ["# Penilaian v1.1 dengan hari susulan (LATIHAN, spec DRAF; hanya untuk penilaian)",
         "- Susulan = hari yang tidak dihitung tepat waktu, dihitung kemudian dengan aturan yang sama dan data sampai hari itu saja.",
         "- Buku Rp1 juta tidak membaca hari susulan. Di bawah 20 hari sinyal tidak ada klaim (EVAL_SPEC).",
         f"- Hari susulan: {len(made)}, yang punya sinyal: {len(late)} ({', '.join(r['date'] for r in late) or '-'})", "",
         "| Kelompok | Hari | Sinyal | Kontrol acak | Selisih |", "|---|---|---|---|---|"]
    groups = (("Tepat waktu", on_time), ("Susulan", late),
              ("Gabungan", sorted(on_time + late, key=lambda r: r["date"])))
    for label, rep in groups:
        for name, (n, s, c, d) in totals(rep).items():
            L.append(f"| {label} ({name}) | {n} | {ft_eval.pct(s)} | {ft_eval.pct(c)} | {ft_eval.pct(d)} |")
    return "\n".join(L) + "\n"


def main(argv):
    if len(argv) != 5:
        print(__doc__)
        return 0
    made = backfill(ft11_signal.load(argv[1]), argv[2], argv[3])
    md = render(ft_eval.load_days(argv[1]), argv[2], argv[3], made)
    os.makedirs(argv[4], exist_ok=True)
    with open(os.path.join(argv[4], "eval_v11_susulan.md"), "w", encoding="utf-8") as f:
        f.write(md)
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
