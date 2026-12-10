"""The plan catalogue."""

from __future__ import annotations

from dataclasses import dataclass

from billing.errors import BadRequest


@dataclass(frozen=True)
class Plan:
    code: str
    name: str
    monthly_cents: int


CATALOG: dict[str, Plan] = {
    plan.code: plan
    for plan in (
        Plan("basic", "Basic", 1900),
        Plan("team", "Team", 4900),
        Plan("business", "Business", 12900),
    )
}


def get_plan(code: str) -> Plan:
    """Return the plan with this code; an unknown code is a bad request."""
    try:
        return CATALOG[code]
    except KeyError:
        raise BadRequest(f"unknown plan {code!r}") from None
