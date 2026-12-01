from enum import IntEnum


class RiskLevel(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


def level(score: int) -> RiskLevel:
    if score >= 70:
        return RiskLevel.HIGH
    if score >= 40:
        return RiskLevel.MEDIUM
    return RiskLevel.LOW


SYMPTOM_WEIGHTS = {
    "respiratory": 15,
    "sudden_death": 20,
    "diarrhea": 8,
    "swelling": 10,
    "none": 0,
}


def risk_score(birds: int, sick: int, deaths: int, symptoms: list[str]) -> int:
    if birds <= 0:
        return 0
    mortality = (deaths / birds) * 100
    morbidity = (sick / birds) * 100
    symptom_score = sum(SYMPTOM_WEIGHTS.get(s.strip().lower(), 5) for s in symptoms)
    score = mortality * 1.5 + morbidity * 0.8 + symptom_score
    return int(min(100, max(0, round(score))))
