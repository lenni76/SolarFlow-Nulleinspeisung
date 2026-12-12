"""Configuration shared by the UI and the controller."""

from __future__ import annotations

from datetime import datetime
from math import isfinite

DEFAULT_POLICY = {
    "capacity_wh": 2700,
    "grid_age_s": 30,
    "device_age_s": 120,
    "protect_morning": True,
    "zero_on_disable": False,
    "ac_entity": "",
}


def validate_policy(data):
    policy = {**DEFAULT_POLICY, **data}
    for key in ("grid_age_s", "device_age_s"):
        limit = policy[key]
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 3600:
            raise ValueError(f"Invalid {key}")
    for key in ("protect_morning", "zero_on_disable"):
        if not isinstance(policy[key], bool):
            raise ValueError(f"Invalid {key}")
    capacity = policy["capacity_wh"]
    if isinstance(capacity, bool) or not 1 <= float(capacity) <= 100000:
        raise ValueError("Invalid capacity")
    entity = policy["ac_entity"]
    if not isinstance(entity, str) or (entity and not entity.startswith("select.")):
        raise ValueError("Invalid AC entity")
    return policy


def check_age(reported: datetime, now: datetime, limit: int, entity: str) -> None:
    age = (now - reported).total_seconds()
    if not isfinite(age) or age < -2 or age > limit:
        raise ValueError(f"{entity}: report age {age:.1f} s, limit {limit} s")


def charging(mode: str) -> bool:
    if mode == "1 (charge)":
        return True
    if mode == "2 (discharge)":
        return False
    raise ValueError(f"Unknown AC mode: {mode}")
