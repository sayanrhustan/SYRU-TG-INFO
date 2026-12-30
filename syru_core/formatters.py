"""Format API responses for terminal display."""
from typing import Any, Dict, Optional

from .colors import C, c
from .ui import row, section, sep, info, warn
from .utils import get_flag, safe_json, extract_phone


def format_meta(resp: Dict[str, Any]) -> None:
    sep()
    section("META INFO")
    credits = resp.get("credits_remaining")
    if credits is not None:
        row("Credits", credits, C.GREEN)
    expires = resp.get("expires_at")
    if expires is not None:
        row("Expires", expires, C.GREEN)
    rt = resp.get("response_time_sec")
    if rt is not None:
        try:
            row("Response", f"{float(rt):.3f}s", C.YELLOW)
        except (TypeError, ValueError):
            row("Response", str(rt), C.YELLOW)


def format_tg(resp: Dict[str, Any]) -> Optional[str]:
    """Format TG response. Returns detected phone (if any)."""
    if not resp or not resp.get("success"):
        err = (resp or {}).get("error", "Unknown error")
        warn(f"TG lookup failed: {err}")
        return None

    data = resp.get("data", {}) or {}
    brand = str(resp.get("brand", "INTELX"))
    target = str(resp.get("target", data.get("query", "N/A")))
    status_val = str(data.get("status", "N/A"))
    is_ok = status_val.upper() == "SUCCESS"
    s_icon = "✅" if is_ok else "❌"

    sep(top=True)
    print(c(f"  │  ⚡ {brand} TG INFO", C.BOLD + C.CYAN))
    print(c(f"  │  🎯 Target: {target}", C.YELLOW))
    sep()

    section("TELEGRAM INFO")
    tg_fields = [
        ("query",      "Query",      C.YELLOW),
        ("status",     "Status",     C.GREEN if is_ok else C.RED),
        ("username",   "Username",   C.CYAN),
        ("user_id",    "User ID",    C.BLUE),
        ("tg_id",      "TG ID",      C.BLUE),
        ("first_name", "First Name", C.WHITE),
        ("last_name",  "Last Name",  C.WHITE),
    ]
    known = {k for k, _, _ in tg_fields}
    for key, label, color in tg_fields:
        v = data.get(key)
        if v in (None, "", "N/A"):
            continue
        if key == "status":
            row(label, f"{s_icon} {v}", color)
        else:
            row(label, v, color)

    extras = [(k, v) for k, v in data.items() if k not in known]
    if extras:
        sep()
        section("EXTRA")
        for k, v in extras:
            if isinstance(v, (dict, list)):
                v = safe_json(v)
            row(str(k).replace("_", " ").title(), v, C.WHITE)

    sep(bottom=True)
    format_meta(resp)
    return extract_phone(data) or extract_phone(resp)


def format_num(resp: Dict[str, Any]) -> None:
    if not resp or not resp.get("success"):
        err = (resp or {}).get("error", "Unknown error")
        warn(f"Number lookup failed: {err}")
        return

    data = resp.get("data", {}) or {}
    status_val = str(data.get("status", resp.get("status", "SUCCESS")))
    is_ok = status_val.upper() in ("SUCCESS", "TRUE", "OK")
    s_icon = "✅" if is_ok else "❌"

    country_raw = (
        data.get("country") or data.get("country_name") or
        data.get("country_code") or data.get("location") or
        resp.get("country") or ""
    )
    fl = get_flag(country_raw)

    sep(top=True)
    print(c("  │  📞 NUMBER INFO", C.BOLD + C.CYAN))
    sep()
    section("PHONE DETAILS")

    num_fields = [
        ("number",       "Number",       C.WHITE),
        ("mobile",       "Mobile",       C.WHITE),
        ("phone",        "Phone",        C.WHITE),
        ("country",      "Country",      C.GREEN),
        ("country_name", "Country",      C.GREEN),
        ("country_code", "Country Code", C.CYAN),
        ("carrier",      "Carrier",      C.MAGENTA),
        ("network",      "Network",      C.MAGENTA),
        ("region",       "Region",       C.BLUE),
        ("state",        "State",        C.BLUE),
        ("circle",       "Circle",       C.BLUE),
        ("location",     "Location",     C.BLUE),
        ("timezone",     "Timezone",     C.DIM),
        ("status",       "Status",       C.GREEN if is_ok else C.RED),
    ]

    known = {k for k, _, _ in num_fields}
    shown = set()
    for key, label, color in num_fields:
        if key in shown:
            continue
        v = data.get(key)
        if v in (None, "", "N/A"):
            continue
        if key in ("country", "country_name"):
            v = f"{v} {fl}"
        elif key == "status":
            v = f"{s_icon} {v}"
        row(label, v, color)
        shown.add(key)

    if not shown:
        info("(no fields returned)")

    extras = [(k, v) for k, v in data.items() if k not in known]
    if extras:
        sep()
        section("EXTRA")
        for k, v in extras:
            if isinstance(v, (dict, list)):
                v = safe_json(v)
            row(str(k).replace("_", " ").title(), v, C.WHITE)

    sep(bottom=True)
    format_meta(resp)
