"""Unit tests: a top set that beats the planned reps (v6.4).

Mon Dec 7 2026 the plan asked for a triple and the top set went 225 x 6 at RPE 8. Plain +5 would make
the next triple 230, about RPE 5. Beating the reps by 2 or more at RPE 8 or easier now uses the app's
own RPE calculator instead, never more than 20 lbs over last time.
"""
import pytest

from conftest import workout

MON = "2026-12-14"


def top_set(weight, reps, rpe):
    w = workout("2026-12-07", "upperA", "Upper A", [("Bench press – top set", [(weight, reps)])])
    w["exercises"][0]["sets"][0]["rpe"] = rpe
    return [w]


@pytest.mark.unit
def test_six_reps_on_a_triple_day_uses_the_rpe_calculator(open_app):
    app = open_app("eko", sessions=top_set(225, 6, 8), today="2026-12-13")

    t = app.target("upperA", "Bench press – top set", MON)

    # 225 x 6 at RPE 8 is an estimated max of 285; 3 reps at RPE 8 off that is about 245
    assert t["w"] == 245
    assert "6 reps when the plan asked for 3" in t["why"]


@pytest.mark.unit
def test_one_extra_rep_is_still_plus_five(open_app):
    app = open_app("eko", sessions=top_set(225, 4, 8), today="2026-12-13")

    t = app.target("upperA", "Bench press – top set", MON)

    assert t["w"] == 230


@pytest.mark.unit
def test_a_typo_can_not_jump_more_than_20_lbs(open_app):
    # 12 reps logged by mistake would put the triple at about 285
    app = open_app("eko", sessions=top_set(225, 12, 8), today="2026-12-13")

    t = app.target("upperA", "Bench press – top set", MON)

    assert t["w"] == 245
    assert "20 lbs" in t["why"]


@pytest.mark.unit
def test_extra_reps_that_were_hard_do_not_count(open_app):
    # RPE 9: harder than 8, so the same weight, extra reps or not
    app = open_app("eko", sessions=top_set(225, 6, 9), today="2026-12-13")

    t = app.target("upperA", "Bench press – top set", MON)

    assert t["w"] == 225
