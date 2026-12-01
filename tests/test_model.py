from sovereign_poultry.model import level, risk_score, RiskLevel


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
