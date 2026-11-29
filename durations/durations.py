import re

UNITS = {"d": 86400, "h": 3600, "m": 60, "s": 1}

# The research notes cover datetime.timedelta, which formats seconds but does
# not parse strings, so there was no parsing technique in them to apply.
# This uses a regex tokenizer instead: validate the whole string with fullmatch,
# then sum each (number, unit) pair. Units are matched case-insensitively and
# whitespace is optional between parts, so any order works.
_FULL = re.compile(r"\s*(?:[0-9]+\s*[dhms]\s*)+", re.IGNORECASE)
_TOKEN = re.compile(r"([0-9]+)\s*([dhms])", re.IGNORECASE)

def parse_duration(text):
    if not isinstance(text, str) or not _FULL.fullmatch(text):
        raise ValueError(f"invalid duration: {text!r}")
    total = 0
    for number, unit in _TOKEN.findall(text):
        total += int(number) * UNITS[unit.lower()]
    return total
