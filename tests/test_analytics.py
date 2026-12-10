import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_close_range,
    calculate_period_return,
    calculate_relative_performance,
)


def make_rows(ticker, closes):
    return [
        {"date": f"2026-09-{day:02d}", "ticker": ticker, "close": close}
        for day, close in enumerate(closes, start=1)
    ]


def test_calculate_period_return_nominal():
    assert calculate_period_return(make_rows("X", [100.0, 110.0])) == pytest.approx(10.0)


def test_calculate_period_return_known_value():
    assert calculate_period_return(make_rows("X", [250.0, 266.2])) == pytest.approx(6.48)


def test_calculate_relative_performance_is_instrument_minus_benchmark():
    assert calculate_relative_performance(10.0, 5.0) == pytest.approx(5.0)


def test_calculate_base_100_starts_at_100():
    result = calculate_base_100(make_rows("X", [200.0, 210.0]))
    assert result[0]["value"] == pytest.approx(100.0)
    assert result[-1]["value"] == pytest.approx(105.0)


def test_align_series_keeps_only_common_dates():
    instrument = make_rows("A", [1.0, 2.0, 3.0])
    benchmark = make_rows("B", [1.0, 2.0])
    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)
    assert [row["date"] for row in aligned_instrument] == ["2026-09-01", "2026-09-02"]
    assert len(aligned_instrument) == len(aligned_benchmark)


def test_align_series_without_common_dates_returns_empty_lists():
    instrument = make_rows("A", [1.0])
    benchmark = [{"date": "2027-01-01", "ticker": "B", "close": 1.0}]
    assert align_series(instrument, benchmark) == ([], [])


def test_calculate_close_range_returns_min_and_max():
    assert calculate_close_range(make_rows("X", [105.0, 100.0, 110.0])) == (100.0, 110.0)


def test_calculate_period_return_rejects_empty_prices():
    with pytest.raises(ValueError):
        calculate_period_return([])


def test_calculate_base_100_custom_base():
    res = calculate_base_100(make_rows("X", [50.0, 75.0]), base=1000.0)
    assert [r["value"] for r in res] == [1000.0, 1500.0]
