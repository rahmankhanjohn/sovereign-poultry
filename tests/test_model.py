import pytest

from sovereign_poultry.model import InvalidObservation, level, risk_score, RiskLevel


def test_low_risk():
    score = risk_score(birds=1000, sick=1, deaths=0, symptoms=[])
    assert score < 20
    assert level(score) == RiskLevel.LOW


def test_high_risk_mortality():
    score = risk_score(birds=100, sick=40, deaths=30, symptoms=["respiratory", "sudden_death"])
    assert score >= 70
    assert level(score) == RiskLevel.HIGH


def test_deterministic():
    a = risk_score(500, 10, 5, ["diarrhea"])
    b = risk_score(500, 10, 5, ["diarrhea"])
    assert a == b


def test_zero_birds_is_rejected():
    """Zero birds used to score 0, which read as a clean bill of health."""
    with pytest.raises(InvalidObservation):
        risk_score(0, 0, 0, [])


def test_sick_above_birds_is_rejected():
    with pytest.raises(InvalidObservation):
        risk_score(10, 20, 0, [])


def test_deaths_above_sick_is_rejected():
    with pytest.raises(InvalidObservation):
        risk_score(100, 5, 10, [])


def test_negative_counts_are_rejected():
    with pytest.raises(InvalidObservation):
        risk_score(100, -1, 0, [])
