"""Negation safeguard: a negated instruction must never become its positive equivalent.

Deterministic and deliberately conservative. It does not try to work out the *scope* of a
negator. If the operator's words are negated, the only change that may be committed is adding
a restriction; anything else (new or changed tasks, removals, overrides, assignments) becomes a
clarification. The price is over-refusal of mixed instructions such as "survey A but do not
enter B", which the operator must send as two instructions.

Known limit: the check is a word list. Prohibitions phrased without any listed word
("leave Zone B alone", "skip patrolling") are not detected here.
"""

import re

_NEGATOR = re.compile(
    r"\b(?:not|no|never|without|nobody|nothing|none|neither|nor|except|excluding|cannot|"
    r"hold(?:ing)? off|refrain|forbid|forbidden|prohibit|prohibited|"
    r"dont|donot|cant|wont|shouldnt|mustnt|"
    r"doesnt|isnt|arent|neednt)\b|n['\u2019]t\b",
    re.IGNORECASE,
)
# Wording that contains a negator but does not negate any requested action.
_BENIGN = (
    re.compile(r"\bno later than\b", re.IGNORECASE),
    re.compile(r"\bno (?:longer|more) than (?=\d)", re.IGNORECASE),
    re.compile(r"\bnothing else(?: for now)?\b", re.IGNORECASE),
    # "We no longer need the X survey; abort it." - a reason followed by an explicit removal
    re.compile(
        r"\bwe no longer need\b[^;.]*[;.]\s*(?=(?:please )?(?:abort|cancel|drop|remove|scrap)\b)",
        re.IGNORECASE,
    ),
)
# Prohibitions phrased without a negator. "avoid" only counts as an instruction at the start, so
# "lift the avoid restriction" is not caught.
_PROHIBITIVE = re.compile(
    r"\b(?:stay|keep) (?:out of|away from)\b|\bsteer clear of\b|\bkeep clear of\b|"
    r"^(?:please )?avoid\b",
    re.IGNORECASE,
)
# "don't avoid X" / "do not stay within X": negating a restriction phrase reverses its meaning.
_REVERSED_RESTRICTION = re.compile(
    r"(?:\bdo not|\bdoes not|n['\u2019]t|\bdont|\bneed not|\bno need to|\bnot)\s+"
    r"(?:(?:need|have) to\s+)?"
    r"(?:avoid|stay out|keep out|steer clear|stay away|keep away|keep clear|"
    r"stay within|stay inside|keep within|remain)\b",
    re.IGNORECASE,
)


# Conditions cannot be represented in mission-state/v1. Task-ordering wording ("when that is
# done", "only once the survey ...", "until after ...") is deliberately not matched.
_CONDITIONAL = re.compile(
    r"\b(?:unless|if|provided|as long as|on condition|in case|depending on)\b|"
    r"\b(?:when|once|after|until|pending)\b[^.;]*?\b(?:confirm\w*|approv\w*|permission|"
    r"authori[sz]\w*|cleared|clearance|go-ahead)\b",
    re.IGNORECASE,
)
# "instead of A, do B" asks for two changes; only the second would be read.
_REPLACEMENT = re.compile(r"\b(?:instead of|rather than|in place of)\b", re.IGNORECASE)


# A question asks; it does not instruct. Only checked when something would otherwise be
# committed, so an unsupported request stays unsupported.
_QUESTION = re.compile(
    r"\?|^\s*(?:can|could|should|shall|would|will|may|do|does|did|is|are|was|were|has|have|"
    r"who|what|when|where|which|why|how)\b[^.!]*\?*\s*$",
    re.IGNORECASE,
)


def is_question(text: str) -> bool:
    return _QUESTION.search(text.strip()) is not None


def is_conditional(text: str) -> bool:
    return _CONDITIONAL.search(text) is not None


def is_replacement(text: str) -> bool:
    return _REPLACEMENT.search(text) is not None


def is_negated(text: str) -> bool:
    """True if ``text`` contains wording that negates something."""
    for pattern in _BENIGN:
        text = pattern.sub(" ", text)
    return _NEGATOR.search(text) is not None or is_prohibition(text)


def is_prohibition(text: str) -> bool:
    return _PROHIBITIVE.search(text.strip()) is not None


def reverses_restriction(text: str) -> bool:
    return _REVERSED_RESTRICTION.search(text) is not None
