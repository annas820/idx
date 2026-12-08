#!/usr/bin/env python3
"""Second paper book: Clo's discretionary picks (rules: ledger_clo/RULES.md). Same sizing and exits as ledger.py.

  ledger_clo.py pick   <ringkasan_dir> <ledger_clo_dir> <spec.json>   write today's pick (once, before the next open)
  ledger_clo.py report <ringkasan_dir> <ledger_clo_dir> <out_dir>     write ledger_clo.md (never creates a pick)
spec.json: {"note": "...", "orders": [{"symbol": "XXXX", "alasan": "...", "sumber": ["https://..."]}]}
Order of `orders` is the priority. Simulation only; standard library only.
"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone

try:
    from forward_test import ft11_signal, ft_eval, ledger
except ImportError:  # run as a script
    import ft11_signal
    import ft_eval
    import ledger

START = "20261208"
HOLIDAYS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "holidays.csv")


def next_open(date, holidays_path=HOLIDAYS):
    with open(holidays_path, encoding="utf-8") as f:
        off = {line[:10] for line in f if line[:2] == "20"}
    t = datetime.strptime(date, "%Y%m%d")
    while True:
        t += timedelta(days=1)
        if t.weekday() < 5 and t.strftime("%Y-%m-%d") not in off:
            return t.replace(hour=9, tzinfo=ledger.WIB)


def universe(days):
    dates = sorted(days)
    D, win = dates[-1], dates[-ft11_signal.WINDOW:]
    total = {c: sum(days[d][c]["value"] for d in win) for c, r in days[D].items()
             if r["value"] > 0 and all(c in days[d] for d in win)}
    return sorted(total, key=lambda c: -total[c])[: ft11_signal.UNIVERSE_N]


def make_pick(full_days, eval_days, ledger_dir, spec, now=None):
    now = now or datetime.now(timezone.utc)
    D = sorted(full_days)[-1]
    out = os.path.join(ledger_dir, "picks", f"pick_{D}.json")
    if D < START:
        raise ValueError(f"data {D} lebih lama dari awal buku {START}")
    if os.path.exists(out):
        raise ValueError(f"pick {D} sudah ada; tidak boleh ditimpa")
    if now >= next_open(D):
        raise ValueError("terlambat: bursa berikutnya sudah buka")
    gate = ft11_signal.build(full_days)
    wanted = spec.get("orders") or []
    if wanted and not gate.get("regime_ok"):
        raise ValueError("gerbang breadth tertutup: tidak boleh ada order")
    existing = ledger.load_orders(ledger_dir)
    held = {o["plan"]["symbol"] for o in existing
            if ft_eval.evaluate(o["plan"], eval_days)["status"] in ("terbuka", "menunggu_isi", "belum_ada_data")}
    uni = universe(full_days)
    plans, why = [], {}
    for i, o in enumerate(wanted):
        c = o["symbol"]
        if c not in uni:
            raise ValueError(f"{c} di luar universe 100 teramai")
        if c in held or c in why:
            raise ValueError(f"{c} sudah dipegang, menunggu, atau ganda")
        if not o.get("alasan", "").strip() or not any(s.startswith("http") for s in o.get("sumber") or []):
            raise ValueError(f"{c}: alasan dan tautan sumber wajib")
        a = ft11_signal.atr([full_days[d][c] for d in sorted(full_days) if c in full_days[d]])
        if not a:
            raise ValueError(f"{c}: data ATR kurang")
        close = full_days[D][c]["close"]
        why[c] = o
        plans.append({"symbol": c, "signal_date": D, "close": close, "atr": round(a, 2),
                      "limit": round(close - ft11_signal.LIMIT_ATR * a, 2), "valid_sessions": ft11_signal.VALID,
                      "stop_atr": ft11_signal.STOP_ATR, "target_atr": ft11_signal.TGT_ATR, "hold": ft11_signal.HOLD,
                      "cost": ft11_signal.COST, "ratio_5d": -i})  # priority only, removed below
    picks, skipped, equity = ledger.choose(plans, existing, eval_days, D) if plans else ([], [], None)
    for p in picks:
        del p["plan"]["ratio_5d"]
        p["alasan"] = why[p["plan"]["symbol"]]["alasan"]
        p["sumber"] = why[p["plan"]["symbol"]]["sumber"]
    pk = {"schema": "clo.ledger_clo.pick.v1", "signal_date": D, "created_at": now.isoformat(timespec="seconds"),
          "equity_at_close": equity, "regime_ok": bool(gate.get("regime_ok")),
          "note": spec.get("note") or ("ok" if picks else "tanpa pick"), "orders": picks, "skipped": skipped}
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "x", encoding="utf-8") as f:
        json.dump(pk, f, indent=1, ensure_ascii=False)
    return pk


def report(eval_days, ledger_dir, mech_dir):
    data, md = ledger.report(eval_days, ledger_dir)
    md = md.replace("# Buku simulasi Rp1 juta (LATIHAN, uang bayangan)",
                    "# Buku kedua: PILIHAN CLO Rp1 juta (diskresi, uang bayangan)")
    md = md.replace("`ledger/RULES.md`", "`ledger_clo/RULES.md`")

    def equity(d, upto):
        cash, _, pos, _ = ledger.state_at(ledger.load_orders(d), eval_days, upto)
        return cash + ledger.mark(pos, eval_days, upto)

    last = sorted(eval_days)[-1]
    if last >= START:
        mine = equity(ledger_dir, last) / equity(ledger_dir, START) - 1
        mech = equity(mech_dir, last) / equity(mech_dir, START) - 1
        md += (f"\n## Perbandingan sejak penutupan 8 Des\n- Pilihan Clo: {mine * 100:+.2f}%\n"
               f"- Buku mekanis: {mech * 100:+.2f}%\n")
    return md


def main(argv):
    if len(argv) != 5 or argv[1] not in ("pick", "report"):
        print(__doc__)
        return 0
    cmd, csv_dir, led = argv[1], argv[2], argv[3]
    eval_days = ft_eval.load_days(csv_dir)
    if cmd == "pick":
        with open(argv[4], encoding="utf-8") as f:
            spec = json.load(f)
        pk = make_pick(ft11_signal.load(csv_dir), eval_days, led, spec)
        print(json.dumps(pk, indent=1, ensure_ascii=False))
    else:
        mech = os.path.join(os.path.dirname(os.path.abspath(led)), "ledger")
        md = report(eval_days, led, mech)
        os.makedirs(argv[4], exist_ok=True)
        with open(os.path.join(argv[4], "ledger_clo.md"), "w", encoding="utf-8") as f:
            f.write(md)
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
