from enum import IntEnum


class InvalidObservation(ValueError):
    """Raised when an observation cannot be scored."""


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


def validate(birds: int, sick: int, deaths: int) -> None:
    """Reject an observation that cannot be scored.

    Zero birds used to score 0, which read as a clean bill of health and
    produced a disease-free certificate. Counts that cannot describe a real
    flock are refused instead.
    """
    if birds <= 0:
        raise InvalidObservation("birds must be greater than zero")
    if sick < 0 or deaths < 0:
        raise InvalidObservation("sick and deaths cannot be negative")
    if sick > birds:
        raise InvalidObservation("sick cannot exceed birds")
    if deaths > sick:
        raise InvalidObservation("deaths cannot exceed sick")


def risk_score(birds: int, sick: int, deaths: int, symptoms: list[str]) -> int:
    validate(birds, sick, deaths)
    mortality = (deaths / birds) * 100
    morbidity = (sick / birds) * 100
    symptom_score = sum(SYMPTOM_WEIGHTS.get(s.strip().lower(), 5) for s in symptoms)
    score = mortality * 1.5 + morbidity * 0.8 + symptom_score
    return int(min(100, max(0, round(score))))
