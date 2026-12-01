STRINGS = {
    "en": {
        "alert_high": "HIGH RISK: immediate inspection recommended",
        "alert_medium": "MEDIUM RISK: monitor closely",
        "alert_low": "LOW RISK: routine surveillance",
        "cert_title": "Disease-Free Compliance Certificate",
    },
    "bn": {
        "alert_high": "Uchcha jhuki: obilombe poridarshan dorkar",
        "alert_medium": "Majhari jhuki: gondh bhabe dekhun",
        "alert_low": "Kom jhuki: routine poridarshan",
        "cert_title": "Rogmukto compliance certificate",
    },
}


def t(lang: str, key: str) -> str:
    return STRINGS.get(lang, STRINGS["en"]).get(key, key)
