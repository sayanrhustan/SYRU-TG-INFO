"""Utility helpers: flags, phone extract, JSON save."""
import json
import re
from typing import Any, Optional

COUNTRY_FLAGS = {
    "india": "🇮🇳", "in": "🇮🇳", "indian": "🇮🇳",
    "pakistan": "🇵🇰", "pk": "🇵🇰",
    "bangladesh": "🇧🇩", "bd": "🇧🇩",
    "usa": "🇺🇸", "us": "🇺🇸", "united states": "🇺🇸",
    "uk": "🇬🇧", "gb": "🇬🇧", "united kingdom": "🇬🇧",
    "china": "🇨🇳", "cn": "🇨🇳",
    "russia": "🇷🇺", "ru": "🇷🇺",
    "uae": "🇦🇪", "ae": "🇦🇪", "united arab emirates": "🇦🇪",
    "saudi arabia": "🇸🇦", "sa": "🇸🇦",
    "nepal": "🇳🇵", "np": "🇳🇵",
    "sri lanka": "🇱🇰", "lk": "🇱🇰",
    "canada": "🇨🇦", "ca": "🇨🇦",
    "australia": "🇦🇺", "au": "🇦🇺",
    "germany": "🇩🇪", "de": "🇩🇪",
    "france": "🇫🇷", "fr": "🇫🇷",
    "italy": "🇮🇹", "it": "🇮🇹",
    "japan": "🇯🇵", "jp": "🇯🇵",
    "south korea": "🇰🇷", "kr": "🇰🇷",
    "malaysia": "🇲🇾", "my": "🇲🇾",
    "singapore": "🇸🇬", "sg": "🇸🇬",
    "indonesia": "🇮🇩", "id": "🇮🇩",
    "turkey": "🇹🇷", "tr": "🇹🇷",
    "iran": "🇮🇷", "ir": "🇮🇷",
    "iraq": "🇮🇶", "iq": "🇮🇶",
    "qatar": "🇶🇦", "qa": "🇶🇦",
    "kuwait": "🇰🇼", "kw": "🇰🇼",
    "oman": "🇴🇲", "om": "🇴🇲",
    "bahrain": "🇧🇭", "bh": "🇧🇭",
    "afghanistan": "🇦🇫", "af": "🇦🇫",
    "myanmar": "🇲🇲", "mm": "🇲🇲",
    "thailand": "🇹🇭", "th": "🇹🇭",
    "vietnam": "🇻🇳", "vn": "🇻🇳",
    "philippines": "🇵🇭", "ph": "🇵🇭",
    "brazil": "🇧🇷", "br": "🇧🇷",
    "mexico": "🇲🇽", "mx": "🇲🇽",
    "spain": "🇪🇸", "es": "🇪🇸",
    "netherlands": "🇳🇱", "nl": "🇳🇱",
    "poland": "🇵🇱", "pl": "🇵🇱",
    "ukraine": "🇺🇦", "ua": "🇺🇦",
    "south africa": "🇿🇦", "za": "🇿🇦",
    "nigeria": "🇳🇬", "ng": "🇳🇬",
    "egypt": "🇪🇬", "eg": "🇪🇬",
}

PHONE_KEYS = {
    "phone", "phone_number", "mobile", "number",
    "msisdn", "contact", "telephone", "phonenumber",
    "mobile_number", "contact_number",
}


def get_flag(country: Optional[str]) -> str:
    if not country:
        return "🌍"
    return COUNTRY_FLAGS.get(str(country).strip().lower(), "🌍")


def normalize_phone(value: str) -> str:
    return re.sub(r"\D", "", str(value or ""))


def extract_phone(data: Any) -> Optional[str]:
    """Recursively search a dict for a phone number."""
    if not isinstance(data, dict):
        return None
    for k, v in data.items():
        if k in PHONE_KEYS and v:
            s = str(v).strip()
            if s and s.lower() not in ("n/a", "null", "none"):
                digits = normalize_phone(s)
                if len(digits) >= 6:
                    return s
    for v in data.values():
        if isinstance(v, dict):
            found = extract_phone(v)
            if found:
                return found
    return None


def safe_json(obj: Any) -> str:
    try:
        return json.dumps(obj, ensure_ascii=False)
    except Exception:
        return str(obj)


def save_json(path: str, obj: Any) -> bool:
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
        return True
    except Exception:
        return False
