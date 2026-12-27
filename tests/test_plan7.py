"""Plan 7 (v7.0): the five-day week that starts Monday Dec 28 2026, and that updating to it loses nothing."""
import re

import pytest

from conftest import COPIES, REPO, workout

FRIEND = {"bench": 155, "squat": 185, "bwGoal": 165, "heightIn": 70, "age": 21, "start": [2026, 9, 26], "joined": "2026-10-26"}

# day key -> (weekday, [(exercise, sets, reps)]) in the order Eko does them
PLAN = {
    "upper": ("Mon", [("Incline DB press", 3, "6–10"), ("Pull-ups", 3, "6–8"), ("Low-to-high cable fly", 3, "10–15"),
                      ("Seated wide-grip row", 3, "8–10"), ("Cable lateral raise", 4, "12–15"), ("Reverse pec deck", 3, "10–15"),
                      ("Cable crunch", 2, "10–15"), ("Decline sit-up", 2, "8–12")]),
    "legs": ("Tue", [("Squat", 3, "5–6"), ("Leg extension", 3, "10–12"), ("Romanian deadlift", 3, "6–8"),
                     ("Seated leg curl", 3, "8–12"), ("Hip adductor machine", 2, "10–15"), ("Hip abductor machine", 2, "12–15"),
                     ("Standing calf raise", 3, "12–15"), ("Toe raise (against a wall)", 1, "15–25"),
                     ("Back extension (hyperextension)", 2, "10–15")]),
    "arms": ("Wed", [("Machine shoulder press", 3, "6–10"), ("Lat pulldown", 3, "10–12"), ("Weighted dips", 2, "6–10"),
                     ("DB lateral raise", 5, "10–15"), ("Incline DB curl", 3, "8–12"), ("EZ-bar incline skull crusher", 3, "8–10"),
                     ("One-arm DB preacher curl", 3, "8–12")]),
    "push": ("Fri", [("Bench press", 3, "5–7"), ("Incline DB press", 3, "8–12"), ("DB lateral raise", 5, "10–15"),
                     ("Chest fly machine", 2, "12–15"), ("EZ-bar incline skull crusher", 3, "8–10"), ("Tricep pushdown", 3, "10–12")]),
    "pull": ("Sat", [("Lat pulldown", 3, "8–10"), ("One-arm cable row", 3, "8–12"), ("Single-arm lat pulldown", 2, "10–12"),
                     ("Rope face pull", 2, "12–15"), ("One-arm DB preacher curl", 3, "8–12"), ("EZ-bar reverse curl", 2, "10–12"),
                     ("Cable crunch", 2, "10–15"), ("Decline sit-up", 2, "8–12"), ("Russian twist (medicine ball)", 2, "15–25")]),
}
DATES = {"upper": "2026-12-28", "legs": "2026-12-29", "arms": "2026-12-30", "push": "2027-01-01", "pull": "2027-01-02"}
FIRST = {
    "upper": [70, 45, 25, 140, 20, 90, 75, 10], "legs": [225, 175, 160, 145, 110, 180, 180, 0, 45],
    "arms": [60, 150, 40, 25, 30, 70, 25], "push": [205, 65, 25, 120, 70, 85], "pull": [165, 60, 55, 75, 25, 40, 75, 10, 10],
}


def bench(date, w, reps, rpe=8):
    done = workout(date, "push", "Push", [("Bench press", [(w, r) for r in reps])])
    for s in done["exercises"][0]["sets"]:
        s["rpe"] = rpe
    return done


@pytest.mark.unit
@pytest.mark.parametrize("copy", list(COPIES))
def test_every_copy_has_the_five_days_in_order(open_app, copy):
    # Arrange + Act: every row the way the Today tab shows it
    app = open_app(copy, sessions=[], today="2026-12-28", storage={"profile": FRIEND})
    week = app.page.evaluate("""(dates) => { const t = window.__r3p; return t.workouts().map(w => [w.key, w.day,
        w.ex.map(x => { const r = t.resolveEx(x, t.weekIndex(dates[w.key]), dates[w.key]); return [r.name, r.sets, r.reps, r.rest, r.rpe, (r.steps||[]).length]; })]); }""", DATES)

    # Assert
    assert [w[0] for w in week] == list(PLAN)
    for key, day, rows in week:
        assert day == PLAN[key][0]
        assert [tuple(r[:3]) for r in rows] == PLAN[key][1], key
        for r in rows:
            assert 60 <= r[3] <= 180 and r[4].startswith("RPE ") and r[5] >= 2, r[0]
    assert app.errors == []


@pytest.mark.unit
def test_eko_starts_on_the_weights_from_the_plan(open_app):
    app = open_app("eko", sessions=[workout("2026-12-24", "upperB", "Upper B", [("Lat pulldown", [(165, 10), (165, 8)]), ("DB lateral raise", [(25, 10)])])], today="2026-12-28")
    for key, (_, rows) in PLAN.items():
        got = [float(app.box_weight(key, name, DATES[key])) for name, _, _ in rows]
        assert got == FIRST[key], key


@pytest.mark.unit
def test_friends_start_from_their_own_logs_never_ekos_weights(open_app):
    # Arrange: a friend who benched 135 x 5 and never did the wide-grip row
    logs = [workout("2026-12-14", "upperA", "Upper A", [("Bench press – top set", [(135, 5)]), ("Incline DB press", [(40, 10)])])]
    app = open_app("ahmed", sessions=logs, today="2026-12-28", storage={"profile": FRIEND})

    # Act + Assert
    assert app.target("push", "Bench press", "2027-01-01")["w"] == 120   # 135 x 5 -> max 158 -> 7 reps with 2 left
    assert app.target("upper", "Incline DB press", "2026-12-28")["w"] <= 40
    assert app.target("upper", "Seated wide-grip row", "2026-12-28") is None
    card = app.page.locator("li.ex", has_text="Seated wide-grip row").first
    card.locator(".ex__head").click()
    assert "First time: start light" in card.inner_text()
    assert app.errors == []


@pytest.mark.unit
def test_days_before_the_new_plan_keep_the_old_schedule(open_app):
    app = open_app("eko", sessions=[], today="2026-12-28")
    days = {d: app.call("planOn", d) for d in ("2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25", "2026-12-26", "2026-12-27",
                                                "2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01", "2027-01-02", "2027-01-03")}
    assert list(days.values()) == ["upperA", None, "lowerA", "upperB", "lowerB", None, None, "upper", "legs", "arms", None, "push", "pull", None]


@pytest.mark.system
def test_the_weekend_before_shows_the_new_week_and_marks_nothing_missed(open_app):
    app = open_app("eko", sessions=[workout("2026-12-24", "upperB", "Upper B", [("Lat pulldown", [(165, 10)])])], today="2026-12-26")
    body = app.page.inner_text("body")
    assert "New plan, starts Monday, December 28." in body and "Next up: Upper Monday" in body
    assert "isn’t logged yet" not in body
    app.page.click('[data-day="6"]')                     # Saturday can be opened even though today is a rest day
    app.page.locator("#main h1", has_text="Pull").wait_for()
    assert app.errors == []


@pytest.mark.unit
def test_two_days_with_different_reps_keep_their_own_weight(open_app):
    # Arrange: Monday 70 x 10, 10, 10 (top of 6-10) and Friday 65 x 9
    logs = [workout("2026-12-28", "upper", "Upper", [("Incline DB press", [(70, 10), (70, 10), (70, 10)])]),
            workout("2027-01-01", "push", "Push", [("Incline DB press", [(65, 9), (65, 9), (65, 8)])]),
            workout("2026-12-30", "arms", "Shoulders and arms", [("Lat pulldown", [(150, 12), (150, 12), (150, 12)])]),
            workout("2027-01-02", "pull", "Pull", [("Lat pulldown", [(165, 9), (165, 8), (165, 8)])])]
    app = open_app("eko", sessions=logs, today="2027-01-04")

    # Act + Assert: Monday goes up from Monday, Friday stays from Friday
    assert app.target("upper", "Incline DB press", "2027-01-04")["w"] == 75
    assert app.target("push", "Incline DB press", "2027-01-08")["w"] == 65
    assert app.target("arms", "Lat pulldown", "2027-01-06")["w"] == 155
    assert app.target("pull", "Lat pulldown", "2027-01-09")["w"] == 165


@pytest.mark.unit
@pytest.mark.parametrize("reps, rpe, want", [((7, 7, 7), 8, 210), ((7, 7, 6), 8, 205), ((7, 7, 7), 9.5, 205), ((4, 4, 4), 9, 200), ((7, 7), 8, 205), ((7, 7, 7), None, 210)])
def test_bench_goes_up_only_when_all_three_sets_hit_7(open_app, reps, rpe, want):
    app = open_app("eko", sessions=[bench("2027-01-01", 205, reps, rpe)], today="2027-01-04")
    assert app.target("push", "Bench press", "2027-01-08")["w"] == want


@pytest.mark.unit
def test_going_up_in_weight_is_not_a_drop_but_two_real_drops_give_a_lighter_week(open_app):
    # Up 5 lbs with fewer reps, then one rep less at that weight: only one drop
    fine = [bench("2027-01-01", 205, (7, 7, 7)), bench("2027-01-08", 210, (5, 5, 5)), bench("2027-01-15", 210, (5, 4, 4))]
    app = open_app("eko", sessions=fine, today="2027-01-18")
    assert app.target("push", "Bench press", "2027-01-22")["w"] == 210
    # Same weight, fewer reps, twice in a row
    drop = [bench("2027-01-01", 205, (7, 6, 6)), bench("2027-01-08", 205, (6, 6, 5)), bench("2027-01-15", 205, (5, 5, 5))]
    app = open_app("eko", sessions=drop, today="2027-01-18")
    got = app.page.evaluate("() => window.__r3p.mainTarget('benchMain', '2027-01-22')")
    after = app.page.evaluate("() => window.__r3p.mainTarget('benchMain', '2027-01-29')")
    assert (got["w"], got["sets"]) == (185, 2) and "Lighter week" in got["why"]
    assert (after["w"], after["sets"]) == (205, 3)


@pytest.mark.system
@pytest.mark.parametrize("copy", list(COPIES))
def test_updating_to_plan7_keeps_every_saved_thing(open_app, copy):
    # Arrange: a phone from v6.4 with workouts from both older plans, weigh-ins, food, numbers and a workout typed in but never saved
    before = {
        "sessions": [workout("2026-09-16", "old", "Arms + shoulders (old plan)", [("Dips", [(0, 10), (30, 15)], "Go harder next time")]),
                     workout("2026-12-14", "upperA", "Upper A", [("Bench press – top set", [(155, 5)]), ("Pull-ups", [(0, 9)], "felt good")]),
                     workout("2026-12-18", "lowerB", "Lower B", [("Barbell lunge", [(70, 8)])])],
        "bw": [{"date": "2026-12-20", "lbs": 151.5}],
        "checks": {"2026-12-25": {"protein": 120, "creatine": True}},
        "profile": FRIEND,
        "drafts": {"lowerA": {"date": "2026-12-23", "created": "2026-12-23", "ex": {"Squat – top set": {"sets": [{"w": "185", "r": "5", "done": True}], "note": ""}}, "swap": {}, "extra": []}},
    }

    # Act: open the new version, look at every tab and every day
    app = open_app(copy, storage=dict(before, seeded=True, seedv=2), today="2026-12-28")
    for tab in ("rpe", "progress", "history", "food", "today"):
        app.page.click(f'.tabs button[data-tab="{tab}"]')
    for day in range(7):
        app.page.click(f'[data-day="{day}"]')

    # Assert: byte for byte the same
    for key in ("sessions", "bw", "checks", "profile"):
        assert app.stored(key) == before[key], key
    assert app.stored("drafts")["lowerA"] == before["drafts"]["lowerA"]

    # The unsaved old workout is offered, opens, and saves under its own old day
    app.page.click('[data-act="openpast"]')
    assert app.page.locator("#main h1").inner_text() == "Lower A"
    app.page.click("#finishBtn")
    if not app.page.locator('[data-act="confirmsave"]').count():
        app.page.click("#finishBtn")
    app.page.click('[data-act="confirmsave"]')
    app.page.locator("#toastMsg", has_text="Lower A saved").wait_for()
    after = app.stored("sessions")
    assert after[:3] == before["sessions"] and after[3]["id"] == "2026-12-23-lowerA"
    assert after[3]["exercises"][0]["sets"][0]["w"] == 185
    assert app.errors == []


@pytest.mark.system
def test_an_old_workout_can_still_be_edited(open_app):
    app = open_app("eko", sessions=[workout("2026-12-14", "upperA", "Upper A", [("Pull-ups", [(45, 6), (45, 5)])])], today="2026-12-28")
    page = app.page
    page.click('.tabs button[data-tab="history"]')
    page.click('[data-date="2026-12-14"]')
    page.click('[data-act="edit"]')
    card = page.locator("li.ex", has_text="Weighted pull-ups").first
    if "open" not in card.get_attribute("class"):
        card.locator(".ex__head").click()
    card.locator('input[data-f="r"]').nth(1).fill("6")
    page.click("#finishBtn")
    page.click('[data-act="confirmsave"]')
    page.locator("#toastMsg", has_text="Changes saved").wait_for()
    saved = app.stored("sessions")
    assert len(saved) == 1 and saved[0]["id"] == "2026-12-14-upperA" and saved[0]["title"] == "Upper A"
    assert [s["r"] for s in saved[0]["exercises"][0]["sets"]] == [6, 6]


@pytest.mark.system
@pytest.mark.parametrize("key", list(PLAN))
def test_log_and_save_each_new_day_and_get_it_back_from_the_export(open_app, key):
    # Arrange
    app = open_app("eko", sessions=[workout("2026-12-14", "upperA", "Upper A", [("Pull-ups", [(45, 6)])])], today=DATES[key])
    page = app.page

    # Act: tick every set with the grey numbers, then save
    n = page.locator("li.ex[data-ex]").count()
    for i in range(n):
        card = page.locator(f'li.ex[data-ex="{i}"]')
        if "open" not in card.get_attribute("class"):
            card.locator(".ex__head").click()
        for c in card.locator('[data-act="check"]').all():
            c.click()
    page.click("#finishBtn")
    page.click('[data-act="confirmsave"]')
    page.locator("#toastMsg", has_text="saved").wait_for()

    # Assert: every planned set is saved, next to the old workout, and the CSV brings it all back under the same day
    saved = app.stored("sessions")
    new = [s for s in saved if s["id"] == f"{DATES[key]}-{key}"][0]
    assert len(saved) == 2
    assert [(e["name"], len(e["sets"])) for e in new["exercises"]] == [(a, b) for a, b, _ in PLAN[key][1]]
    assert [e["sets"][0]["w"] or 0 for e in new["exercises"]] == FIRST[key]
    back = app.page.evaluate("() => window.__r3p.sessionsFromCsv(window.__r3p.toCsv())")
    assert sorted(s["id"] for s in back) == sorted(s["id"] for s in saved)
    assert app.errors == []


@pytest.mark.system
def test_rest_days_of_the_old_week_are_not_marked_missed(open_app):
    app = open_app("eko", sessions=[workout("2026-12-01", "old", "x", [("Squat", [(95, 5)])])], today="2026-12-28")
    app.page.click('.tabs button[data-tab="history"]')
    for d in ("2026-12-08", "2026-12-12", "2026-12-15", "2026-12-19", "2026-12-22", "2026-12-26", "2026-12-27"):
        assert app.page.locator(f'[data-date="{d}"] i.miss').count() == 0, d
    for d in ("2026-12-29", "2026-12-30", "2027-01-01", "2027-01-02"):
        assert app.page.locator(f'[data-date="{d}"] i.plan').count() == 1, d


@pytest.mark.system
def test_old_bench_history_still_counts_for_progress_and_new_bests(open_app):
    logs = [workout("2026-12-07", "upperA", "Upper A", [("Bench press – top set", [(225, 6)])])]
    app = open_app("eko", sessions=logs, today="2027-01-01")
    card = app.page.locator('li.ex[data-ex="0"]')
    card.locator('[data-act="check"]').first.click()      # 205 x 5 is not a new best over 225 x 6
    assert app.page.locator(".pr").count() == 0
    app.page.click('.tabs button[data-tab="progress"]')
    assert "from 225 lbs × 6" in app.page.inner_text("#main").replace("\u00a0", " ")
    assert app.errors == []


@pytest.mark.build
def test_the_new_version_reaches_every_phone():
    want = re.search(r"const VERSION = 'r3p-v(\d+)'", (REPO / "sw.js").read_text(encoding="utf-8")).group(1)
    assert int(want) >= 50
    for folder in ("ahmed", "shayan", "pavle", "abby"):
        assert f"-v{want}'" in (REPO / folder / "sw.js").read_text(encoding="utf-8"), folder
        assert "WORKOUTS7" in (REPO / folder / "index.html").read_text(encoding="utf-8"), folder
