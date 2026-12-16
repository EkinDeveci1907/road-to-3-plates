"""Unit tests: Monday's machine row and Thursday's cable row are two exercises (v6.4).

Before the Dec 2 plan, Thursday's row was logged as "Chest-supported / machine row", so the app treated it
as the close-grip cable row. Now the machine row is its own Monday exercise, and mixing them put Thursday's
cable row at 115 lbs off Monday's 120 x 8 when the last cable row was 160 x 10, 10.
"""
import pytest

from conftest import workout


def week():
    return [
        workout("2026-12-03", "upperB", "Upper B", [("Close-grip seated cable row", [(160, 10), (160, 10)])]),
        workout("2026-12-07", "upperA", "Upper A", [("Chest-supported / machine row", [(120, 8), (120, 8), (120, 8)])]),
    ]


@pytest.mark.unit
def test_thursday_cable_row_follows_the_last_cable_row(open_app):
    app = open_app("eko", sessions=week(), today="2026-12-13")

    t = app.target("upperB", "Close-grip seated cable row", "2026-12-17")

    assert t["w"] == 160
    assert "Dec 3" in t["why"]


@pytest.mark.unit
def test_monday_machine_row_follows_the_last_machine_row(open_app):
    app = open_app("eko", sessions=week(), today="2026-12-13")

    t = app.target("upperA", "Chest-supported / machine row", "2026-12-14")

    assert t["w"] == 120
