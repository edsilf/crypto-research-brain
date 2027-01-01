"""Synthetic tests for tradable_bars.py. No price data is loaded."""
import numpy as np
import tradable_bars as tb


def test_mask():
    ph = [False, True, False, False, False, False]
    v = [10.0, 5.0, 0.0, -1.0, np.nan, 3.0]
    m = tb.tradable_mask(ph, v)
    assert m.tolist() == [True, False, False, False, False, True], m
    assert tb.tradable_mask(None, [1, 0]).tolist() == [True, False]
    assert tb.tradable_mask([0.0, 1.0, np.nan], [1, 1, 1]).tolist() == [True, False, False]


def test_entry_skip():
    m = np.array([True, False, False, True])
    assert tb.resolve_entry(m, 0) == 0
    assert tb.resolve_entry(m, 1) is None
    assert tb.resolve_entry(m, 2) is None
    assert tb.resolve_entry(m, 3) == 3
    assert tb.resolve_entry(m, 9) is None


def test_exit_defer():
    m = np.array([True, False, False, True, False, False])
    nxt = tb.next_tradable(m)
    assert nxt.tolist() == [0, 3, 3, 3, 6, 6, 6], nxt
    assert tb.resolve_exit(m, 0, nxt) == 0
    assert tb.resolve_exit(m, 1, nxt) == 3
    assert tb.resolve_exit(m, 2, nxt) == 3
    assert tb.resolve_exit(m, 4, nxt) is None  # no tradable bar remains: leave open
    assert tb.resolve_exit(m, 5, nxt) is None
    last = tb.last_tradable(m)
    assert last.tolist() == [0, 0, 0, 3, 3, 3], last
    assert tb.mark_price_index(m, 5, last) == 3
    assert tb.mark_price_index(np.array([False, True]), 0) == -1


def test_verify():
    masks = {"XRP": np.array([True, False, True])}
    fills = [dict(coin="XRP", i=0, kind="entry"), dict(coin="XRP", i=1, kind="entry"),
             dict(coin="XRP", i=2, kind="exit"), dict(coin="BTC", i=0), dict(coin="XRP", i=7)]
    bad = tb.verify_fills(fills, masks)
    assert len(bad) == 3, bad
    assert tb.verify_fills(fills[:1], masks) == []


def test_aggregate():
    ts = np.array([0, 3600, 7200, 10800, 14400, 18000, 21600, 25200])
    ph = [True, True, True, True, True, False, False, False]
    v = [0, 0, 0, 0, 0, 2.0, 1.0, 1.0]
    keys, ok = tb.aggregate_tradable(ts, ph, v, 14400)
    assert keys.tolist() == [0, 14400]
    assert ok.tolist() == [False, True]


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
    print("ALL PASS")
