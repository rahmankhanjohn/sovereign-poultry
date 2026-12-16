STRINGS = {
    "en": {
        "alert_high": "HIGH RISK: immediate inspection recommended",
        "alert_medium": "MEDIUM RISK: monitor closely",
        "alert_low": "LOW RISK: routine surveillance",
        "cert_title": "Disease-Free Surveillance Summary",
        "cert_title_disease": "Disease Present: Surveillance Summary",
    },
    "bn": {
        "alert_high": "উচ্চ ঝুঁকি: তাৎক্ষণিক পরিদর্শনের পরামর্শ দিন",
        "alert_medium": "মাঝারি ঝুঁকি: ভালোভাবে পর্যবেক্ষণ করুন",
        "alert_low": "কম ঝুঁকি: নিয়মিত পরিদর্শন",
        "cert_title": "রোগমুক্ত পর্যবেক্ষণ সারাংশ",
        "cert_title_disease": "রোগের উপস্থিতি: পর্যবেক্ষণ সারাংশ",
    },
}


def t(lang: str, key: str) -> str:
    return STRINGS.get(lang, STRINGS["en"]).get(key, key)
