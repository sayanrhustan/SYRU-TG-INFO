"""ANSI color helpers with runtime enable/disable."""
import re


class _Color:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"


_enabled = True


def set_enabled(flag: bool) -> None:
    global _enabled
    _enabled = flag


def is_enabled() -> bool:
    return _enabled


def c(text, code) -> str:
    if not _enabled:
        return str(text)
    return f"{code}{text}{_Color.RESET}"


def strip_all(text: str) -> str:
    return re.sub(r"\033\[[0-9;]*m", "", text)


class C:
    RESET = _Color.RESET
    BOLD = _Color.BOLD
    DIM = _Color.DIM
    RED = _Color.RED
    GREEN = _Color.GREEN
    YELLOW = _Color.YELLOW
    BLUE = _Color.BLUE
    MAGENTA = _Color.MAGENTA
    CYAN = _Color.CYAN
    WHITE = _Color.WHITE
