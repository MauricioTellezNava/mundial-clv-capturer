import pytest
from capturer import consensus


def test_devig_decimal_odds():
    out = consensus.devig_decimal([2.0, 3.5, 4.0])
    assert sum(out) == pytest.approx(1.0)
    assert out[0] > out[1] > out[2]


def test_consensus_median_across_books():
    books = [
        (0.50, 0.30, 0.20),
        (0.54, 0.28, 0.18),
        (0.52, 0.29, 0.19),
    ]
    out = consensus.consensus(books)
    assert out == pytest.approx((0.52, 0.29, 0.19), abs=1e-6)


def test_consensus_renormalizes_after_median():
    out = consensus.consensus([(0.6, 0.3, 0.3), (0.4, 0.2, 0.1)])
    assert sum(out) == pytest.approx(1.0)
