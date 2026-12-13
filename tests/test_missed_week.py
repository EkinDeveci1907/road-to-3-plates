"""Unit tests: coming back after a missed week (v6.4).

The week of Dec 7 2026 the way it really went: Wed Dec 2, Thu Dec 3, Fri Dec 4 and Mon Dec 7 were done,
Wed Dec 9, Thu Dec 10 and Fri Dec 11 were missed. The phone is opened on Sunday Dec 13.
A lift that would have gone up stays the same the first time back, then goes up again the time after.
"""
import pytest

from conftest import workout

SUN = "2026-12-13"


def with_rpe(w, rpe):
    """Tap the same RPE on every set of a workout."""
    for e in w["exercises"]:
        for s in e["sets"]:
            s["rpe"] = rpe
    return w


def real_week():
    return [
        with_rpe(workout("2026-12-02", "lowerA", "Lower A", [
            ("Squat – top set", [(245, 4)]),
            ("Romanian deadlift", [(160, 8), (160, 8), (160, 8)]),
            ("Cable lateral raise", [(15, 20), (15, 20), (15, 20)]),
        ]), 8),
        with_rpe(workout("2026-12-03", "upperB", "Upper B", [
            ("Bench press – volume", [(185, 6), (185, 6), (185, 6), (185, 6)]),
            ("DB lateral raise", [(25, 15), (25, 15), (25, 15)]),
        ]), 7),
        workout("2026-12-04", "lowerB", "Lower B", [("Hip thrust", [(360, 10), (360, 10)])]),
        with_rpe(workout("2026-12-07", "upperA", "Upper A", [
            ("Bench press – top set", [(230, 3)]),
            ("Incline DB press", [(70, 10), (70, 10), (70, 10)]),
            ("DB lateral raise", [(25, 15), (25, 15), (25, 15)]),
        ]), 8),
    ]


@pytest.mark.unit
def test_monday_bench_still_goes_up_after_a_normal_monday(open_app):
    app = open_app("eko", sessions=real_week(), today=SUN)

    t = app.target("upperA", "Bench press – top set", "2026-12-14")

    # 230 x 3 at RPE 8 last Monday, nothing missed on Mondays
    assert t["w"] == 235
    assert "missed" not in t["why"]


@pytest.mark.unit
def test_missed_squat_day_stays_at_the_last_weight(open_app):
    app = open_app("eko", sessions=real_week(), today=SUN)

    t = app.target("lowerA", "Squat – top set", "2026-12-16")

    # 245 x 4 at RPE 8 would be 250, but Wed Dec 9 was missed
    assert t["w"] == 245
    assert "missed this workout last week" in t["why"]


@pytest.mark.unit
def test_missed_volume_bench_and_other_rows_stay_too(open_app):
    app = open_app("eko", sessions=real_week(), today=SUN)

    vol = app.target("upperB", "Bench press – volume", "2026-12-17")
    rdl = app.target("lowerA", "Romanian deadlift", "2026-12-16")
    thrust = app.target("lowerB", "Hip thrust", "2026-12-18")

    assert vol["w"] == 185      # every set 6 reps at RPE 7 would be 190
    assert rdl["w"] == 160      # every set at the top of 6-8 would be 165
    assert thrust["w"] == 360   # every set at the top of 8-10 would be 365


@pytest.mark.unit
def test_an_exercise_done_on_monday_is_not_held_on_thursday(open_app):
    # DB lateral raise is on Monday and Thursday; Monday Dec 7 counts as the last time, so Thursday isn't a comeback
    app = open_app("eko", sessions=real_week(), today=SUN)

    t = app.target("upperB", "DB lateral raise", "2026-12-17")

    assert "missed" not in t["why"]


@pytest.mark.unit
def test_going_but_skipping_the_exercise_is_not_a_missed_week(open_app):
    # Wed Dec 9 logged, with the RDL skipped (0 x 0): he went, so the RDL goes up as normal
    week = real_week() + [workout("2026-12-09", "lowerA", "Lower A", [("Romanian deadlift", [(0, 0)])])]
    app = open_app("eko", sessions=week, today=SUN)

    t = app.target("lowerA", "Romanian deadlift", "2026-12-16")

    assert t["w"] == 165


@pytest.mark.unit
def test_weight_goes_up_again_the_time_after_coming_back(open_app):
    back = with_rpe(workout("2026-12-16", "lowerA", "Lower A", [("Squat – top set", [(245, 4)])]), 8)
    app = open_app("eko", sessions=real_week() + [back], today="2026-12-20")

    t = app.target("lowerA", "Squat – top set", "2026-12-23")

    assert t["w"] == 250
    assert "missed" not in t["why"]


@pytest.mark.unit
@pytest.mark.parametrize("copy", ["ahmed", "abby"])
def test_friends_get_the_same_rule(open_app, copy):
    app = open_app(copy, sessions=real_week(), today=SUN, storage={"profile": {"bench": 185, "squat": 185, "start": [2026, 10, 30]}})

    t = app.target("lowerA", "Squat – top set", "2026-12-16")

    assert t["w"] == 245
