import pytest

from providers.bloomberg_provider import normalize_bloomberg_history

RAW = {
    "series": [
        {
            "role": "instrument",
            "canonical_ticker": "AAPL",
            "provider_identifier": "AAPL US Equity",
            "observations": [
                {
                    "observation_date": "2026-09-01",
                    "open_value": 249.2,
                    "high_value": 251.5,
                    "low_value": 248,
                    "close_value": 250,
                    "volume_value": 38000000,
                }
            ],
        }
    ]
}


def test_normalize_bloomberg_history_returns_canonical_rows():
    assert normalize_bloomberg_history(RAW, "AAPL") == [
        {
            "date": "2026-09-01",
            "ticker": "AAPL",
            "open": 249.2,
            "high": 251.5,
            "low": 248.0,
            "close": 250.0,
            "volume": 38000000,
        }
    ]


def test_normalize_bloomberg_history_rejects_unknown_ticker():
    with pytest.raises(ValueError):
        normalize_bloomberg_history(RAW, "SP500")
