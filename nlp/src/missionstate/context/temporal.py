"""Temporal phrase -> ``TimeWindow`` (mission-relative seconds, or absolute ISO-8601).

Assumptions (documented, DEC-024):
* ``t = 0`` is mission start. Bare clock times ("10:00", "10:00-11:00") are
  read as *mission-day clock* offsets, i.e. seconds since 00:00 of the mission
  day, which is the convention the acceptance tests use (A9: 10:00 -> 36000 s).
  They are **not** wall-clock datetimes.
* Only full ISO-8601 timestamps with an explicit offset become absolute windows.
* Anything not matched is ``UnsupportedError("temporal", phrase)``.
"""

import re
from datetime import datetime

from missionstate.context.vocabulary import UnsupportedError, normalize_text
from missionstate.schema.update import TimeWindow

_UNITS = {
    "s": 1, "sec": 1, "secs": 1, "second": 1, "seconds": 1,
    "m": 60, "min": 60, "mins": 60, "minute": 60, "minutes": 60,
    "h": 3600, "hr": 3600, "hrs": 3600, "hour": 3600, "hours": 3600,
}  # fmt: skip
_NUM = r"(\d+(?:\.\d+)?)"
_UNIT = r"(s|secs?|seconds?|m|mins?|minutes?|h|hrs?|hours?)"
_CLOCK = r"(\d{1,2}):(\d{2})"
_ISO = r"(\d{4}-\d{2}-\d{2}[tT]\d{2}:\d{2}(?::\d{2})?(?:[zZ]|[+-]\d{2}:\d{2}))"


def _seconds(num: str, unit: str) -> int:
    return round(float(num) * _UNITS[unit])


def _clock(h: str, m: str) -> int:
    hour, minute = int(h), int(m)
    if hour > 23 or minute > 59:
        raise UnsupportedError("temporal", f"{h}:{m}")
    return hour * 3600 + minute * 60


def parse_time_window(phrase: str) -> TimeWindow:
    """Deterministically map a temporal phrase to a ``TimeWindow``."""
    t = normalize_text(phrase)

    # absolute ISO-8601 range / start
    m = re.fullmatch(rf"(?:from |between )?{_ISO}(?: to | and |-|-){_ISO}", t)
    if m:
        return TimeWindow(absolute_start=_iso(m.group(1)), absolute_end=_iso(m.group(2)))
    m = re.fullmatch(rf"(?:at |from |starting (?:at )?)?{_ISO}(?: for {_NUM} ?{_UNIT})?", t)
    if m:
        dur = _seconds(m.group(2), m.group(3)) if m.group(2) else None
        return TimeWindow(absolute_start=_iso(m.group(1)), duration_s=dur)

    # clock range: 10:00-11:00 / from 10:00 to 11:00 / between 10:00 and 11:00
    m = re.fullmatch(rf"(?:from |between )?{_CLOCK}(?: ?(?:to|and|-|-|until|till) ?){_CLOCK}", t)
    if m:
        return TimeWindow(
            start_s=_clock(m.group(1), m.group(2)), end_s=_clock(m.group(3), m.group(4))
        )
    # clock start (+ optional duration)
    m = re.fullmatch(rf"(?:at |from |starting (?:at )?){_CLOCK}(?: for {_NUM} ?{_UNIT})?", t)
    if m:
        dur = _seconds(m.group(3), m.group(4)) if m.group(3) else None
        return TimeWindow(start_s=_clock(m.group(1), m.group(2)), duration_s=dur)
    # clock deadline
    m = re.fullmatch(rf"(?:by|before|until|till|no later than) {_CLOCK}", t)
    if m:
        return TimeWindow(end_s=_clock(m.group(1), m.group(2)))

    # relative: "for 30 seconds", "only for 5 min", "30 seconds only"
    m = re.fullmatch(rf"(?:only )?(?:for )?{_NUM} ?{_UNIT}(?: only)?", t)
    if m:
        return TimeWindow(duration_s=_seconds(m.group(1), m.group(2)))
    # relative start: "in 5 minutes", "after 10 minutes", "5 minutes from now"
    m = re.fullmatch(rf"(?:in|after) {_NUM} ?{_UNIT}|{_NUM} ?{_UNIT} from now", t)
    if m:
        num, unit = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        return TimeWindow(start_s=_seconds(num, unit))
    # relative start + duration: "in 5 minutes for 30 seconds"
    m = re.fullmatch(rf"(?:in|after) {_NUM} ?{_UNIT} for {_NUM} ?{_UNIT}", t)
    if m:
        return TimeWindow(
            start_s=_seconds(m.group(1), m.group(2)), duration_s=_seconds(m.group(3), m.group(4))
        )
    # relative deadline: "within 20 minutes", "in the next 20 minutes"
    m = re.fullmatch(rf"(?:within|in the next|inside) {_NUM} ?{_UNIT}", t)
    if m:
        return TimeWindow(end_s=_seconds(m.group(1), m.group(2)))
    # relative range in mission seconds: "from 100s to 200s"
    m = re.fullmatch(rf"from {_NUM} ?{_UNIT} to {_NUM} ?{_UNIT}", t)
    if m:
        return TimeWindow(
            start_s=_seconds(m.group(1), m.group(2)), end_s=_seconds(m.group(3), m.group(4))
        )
    raise UnsupportedError("temporal", phrase)


def _iso(text: str) -> datetime:
    return datetime.fromisoformat(text.upper().replace("Z", "+00:00"))
