import tempfile
import unittest
from datetime import datetime, timezone

from forward_test import ledger_clo

NOW = datetime(2026, 12, 8, 11, 0, tzinfo=timezone.utc)


def days(up=True):
    out = {}
    names = ["AAAA", "BBBB", "CCCC", "DDDD", "EEEE"]
    dates = ["202611%02d" % i for i in range(10, 25)] + ["20261207", "20261208"]
    for i, d in enumerate(dates):
        px = 100.0 + i if up else 200.0 - i
        prev = px - 1 if up else px + 1
        out[d] = {c: {"prev": prev, "open": px, "high": px + 2, "low": px - 2, "close": px, "volume": 1000.0,
                      "value": 1e9, "freq": 10.0, "foreign_sell": 0.0, "foreign_buy": 0.0, "listed": 1e9}
                  for c in names}
    return out


def spec(sym="AAAA", **kw):
    o = {"symbol": sym, "alasan": "uji", "sumber": ["https://example.com"]}
    o.update(kw)
    return {"orders": [o]}


class CloBook(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def pick(self, s, d=None, now=NOW):
        d = d or days()
        return ledger_clo.make_pick(d, d, self.dir, s, now=now)

    def test_pick_is_sized_and_written_once(self):
        pk = self.pick(spec())
        self.assertEqual(pk["orders"][0]["plan"]["symbol"], "AAAA")
        self.assertNotIn("ratio_5d", pk["orders"][0]["plan"])
        self.assertGreaterEqual(pk["orders"][0]["lots"], 1)
        with self.assertRaisesRegex(ValueError, "sudah ada"):
            self.pick(spec("BBBB"))

    def test_closed_gate_allows_only_an_empty_pick(self):
        with self.assertRaisesRegex(ValueError, "gerbang"):
            self.pick(spec(), d=days(up=False))
        self.assertEqual(self.pick({"orders": []}, d=days(up=False))["orders"], [])

    def test_late_pick_is_refused(self):
        with self.assertRaisesRegex(ValueError, "terlambat"):
            self.pick(spec(), now=datetime(2026, 12, 9, 2, 0, tzinfo=timezone.utc))

    def test_source_and_universe_are_required(self):
        with self.assertRaisesRegex(ValueError, "sumber"):
            self.pick(spec(sumber=[]))
        with self.assertRaisesRegex(ValueError, "universe"):
            self.pick(spec("ZZZZ"))

    def test_next_open_skips_holidays_and_weekend(self):
        self.assertEqual(ledger_clo.next_open("20261223").strftime("%Y%m%d"), "20261228")


if __name__ == "__main__":
    unittest.main()
