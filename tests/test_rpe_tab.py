"""System and unit tests: the RPE tab (the reference page that replaced Stats in v6.2)."""
import json

import pytest

from conftest import COPIES, workout

FRIEND = {"profile": {"bench": 135, "squat": 135, "start": [2026, 9, 26]}}


@pytest.mark.system
@pytest.mark.parametrize("copy", list(COPIES))
def test_rpe_tab_opens_in_every_copy_and_changes_nothing(open_app, copy):
    # Arrange: one saved workout on the phone
    done = [workout("2026-11-26", "upperB", "Upper B", [("Bench press – heavy set", [(250, 3)])])]
    app = open_app(copy, sessions=done, today="2026-12-03", storage=None if copy == "eko" else FRIEND)
    before = json.dumps(app.stored("sessions"), sort_keys=True)

    # Act
    app.page.locator('.tabs [data-tab="rpe"]').click()
    app.page.locator("h1", has_text="RPE").wait_for()
    text = app.page.inner_text("#main")

    # Assert: the chart, the rules and both tables are there; Stats is gone; nothing was saved
    assert "2 more reps." in text and "Up 5 lbs next week." in text
    assert "Bench: each RPE in lbs" in text and "Squat: each RPE in lbs" in text
    assert app.page.locator('.tabs [data-tab="stats"]').count() == 0
    assert json.dumps(app.stored("sessions"), sort_keys=True) == before
    assert app.errors == []


@pytest.mark.unit
def test_bench_table_uses_the_estimated_max_from_the_log(open_app):
    # Arrange: 250 x 3 is an estimated max of 275
    done = [workout("2026-11-26", "upperB", "Upper B", [("Bench press – heavy set", [(250, 3)])])]
    app = open_app("eko", sessions=done, today="2026-12-03")

    # Act
    app.page.locator('.tabs [data-tab="rpe"]').click()
    row = app.page.locator(".rpetab").first.locator("tbody tr").nth(2).inner_text().split()

    # Assert: 3 reps at RPE 7, 8, 9 and 10 (3, 2, 1 and 0 reps left)
    assert row == ["3", "230", "235", "245", "250"]


@pytest.mark.unit
@pytest.mark.parametrize("reps, left, expected", [(1, 0, 275), (3, 2, 236), (6, 3, 212)])
def test_rpe_load_turns_a_max_into_a_weight(open_app, reps, left, expected):
    # Arrange
    app = open_app("eko", sessions=[])

    # Act + Assert
    assert round(app.call("rpeLoad", 275, reps, left)) == expected
