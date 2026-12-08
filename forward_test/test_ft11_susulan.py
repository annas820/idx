import json
import os
import tempfile
import unittest

from forward_test import ft11_signal, ft11_susulan


def fake_days(n):
    days = {}
    for i in range(n):
        px = 100.0 + i
        days[f"202601{i + 1:02d}"] = {
            c: {"prev": px - 1, "open": px, "high": px + 2, "low": px - 2, "close": px, "volume": 1000.0,
                "value": 1e9, "freq": 10.0, "foreign_sell": 0.0, "foreign_buy": 2e6, "listed": 1e9}
            for c in ("AAAA", "BBBB", "CCCC", "DDDD", "EEEE", "FFFF")}
    return days


class Susulan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.sig = os.path.join(self.tmp.name, "sig")
        self.out = os.path.join(self.tmp.name, "susulan")
        os.makedirs(self.sig)

    def tearDown(self):
        self.tmp.cleanup()

    def test_only_missing_days_never_the_newest(self):
        with open(os.path.join(self.sig, "v11_20260115.json"), "w") as f:
            f.write("{}")
        made = ft11_susulan.backfill(fake_days(17), self.sig, self.out)
        self.assertEqual(made, ["20260114", "20260116"])
        self.assertEqual(os.listdir(self.sig), ["v11_20260115.json"])

    def test_no_look_ahead(self):
        days = fake_days(17)
        ft11_susulan.backfill(days, self.sig, self.out)
        with open(os.path.join(self.out, "v11_20260114.json")) as f:
            got = json.load(f)
        self.assertTrue(got.pop("susulan"))
        self.assertEqual(got, ft11_signal.build({d: days[d] for d in sorted(days)[:14]}))

    def test_rebuild_drops_day_that_is_no_longer_missing(self):
        ft11_susulan.backfill(fake_days(17), self.sig, self.out)
        with open(os.path.join(self.sig, "v11_20260114.json"), "w") as f:
            f.write("{}")
        ft11_susulan.backfill(fake_days(17), self.sig, self.out)
        self.assertNotIn("v11_20260114.json", os.listdir(self.out))

    def test_refuses_to_write_into_signals_folder(self):
        with self.assertRaises(ValueError):
            ft11_susulan.backfill(fake_days(17), self.sig, self.sig)


if __name__ == "__main__":
    unittest.main()
