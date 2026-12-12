"""Limits and mode transitions, independent of physical devices."""

from dataclasses import replace
from datetime import UTC, datetime, time, timedelta

from custom_components.solarflow_zero_export.calculation import calculate
from custom_components.solarflow_zero_export.policy import charging, check_age, validate_policy
from tests.test_calculation import P

SETTINGS = replace(P, min_soc_shutdown=7, low_soc_output=160, reserve_hours=2.5)


def sample(soc, hour, grid=1200, actual=0, settings=SETTINGS):
    return calculate(
        grid_power=grid,
        current_output=actual,
        actual_output=actual,
        battery_soc=soc,
        integral_old=1500,
        last_error=0,
        now=time(hour),
        params=settings,
    )


def test_limits():
    assert sample(7, 9).final_output == 0
    assert sample(8, 9).final_output == 160
    assert sample(30, 9).final_output == 160
    assert sample(50, 9).final_output == 260
    assert sample(50, 9, settings=replace(SETTINGS, protect_morning=False)).final_output == 1000
    assert sample(99, 9).final_output == 1000
    assert sample(8, 9).integral == 0
    assert sample(50, 18, settings=replace(SETTINGS, capacity_wh=2000)).sustainable_output == 344


def test_report_and_mode():
    now = datetime.now(UTC)
    check_age(now - timedelta(seconds=30), now, 30, "grid")
    for age in (31, -10):
        try:
            check_age(now - timedelta(seconds=age), now, 30, "grid")
        except ValueError:
            continue
        raise AssertionError("Invalid timestamp accepted")
    assert charging("1 (charge)")
    assert not charging("2 (discharge)")
    assert validate_policy({})["zero_on_disable"] is False
    for func, value in ((charging, "unknown"), (validate_policy, {"grid_age_s": 0})):
        try:
            func(value)
        except ValueError:
            continue
        raise AssertionError("Invalid setting accepted")


def test_budget_matrix():
    for soc in range(101):
        for hour in (9, 18):
            for grid in range(-1200, 1201, 20):
                for actual in (0, 400, 1000):
                    limit = sample(soc, hour, grid, actual).final_output
                    assert 0 <= limit <= min(1000, max(0, actual + grid - 20))
                    if soc <= 7:
                        assert limit == 0
                    if soc <= 30:
                        assert limit <= 160
