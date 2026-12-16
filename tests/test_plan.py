"""Unit and system tests: the weekly plan itself (plan 6, Dec 2: the rebuilt week with RPE targets)."""
import pytest

from conftest import workout

FRIEND = {"profile": {"bench": 135, "squat": 135, "start": [2026, 9, 26]}}

PLAN = {
    "upperA": ["Bench press – top set", "Bench press – back-off sets", "Pull-ups", "Incline DB press",
               "Chest-supported / machine row", "DB lateral raise", "Reverse pec deck", "Overhead cable extension",
               "Incline DB curl"],
    "lowerA": ["Squat – top set", "Squat – back-off sets", "Romanian deadlift", "Seated leg curl", "Leg extension",
               "Seated calf raise", "Cable lateral raise", "Cable crunch"],
    "upperB": ["Bench press – volume", "Close-grip bench press", "Lat pulldown", "Close-grip seated cable row",
               "Cable fly", "DB lateral raise", "EZ-bar incline skull crusher", "Barbell / EZ-bar curl"],
    "lowerB": ["Barbell lunge", "Hip thrust", "Seated leg curl", "Leg extension", "Standing calf raise", "Single-arm lat pulldown",
               "Cable lateral raise", "Rope face pull", "Hammer curl", "Cable crunch"],
}
CUT = ["Bench press – wide grip", "Bench press – heavy set", "DB shoulder press", "Weighted dips", "Cable archer pull",
       "DB shrug", "Back extension (hyperextension)", "Decline sit-up", "Tricep pushdown", "Behind-the-body cable curl",
       "African curl", "Hip abductor machine", "Low-to-high cable fly", "Barbell row"]


def names(app, key):
    return app.page.evaluate("(k) => window.__r3p.workout(k).ex.map(x => x.name)", key)


def exercise(app, key, name):
    return app.page.evaluate("([k, n]) => window.__r3p.workout(k).ex.find(x => x.name === n)", [key, name])


@pytest.mark.unit
@pytest.mark.parametrize("copy", ["eko", "ahmed", "shayan", "pavle", "abby"])
def test_every_copy_has_the_rebuilt_week_in_order(open_app, copy):
    # Arrange
    app = open_app(copy, sessions=[], storage=None if copy == "eko" else FRIEND)

    # Act
    week = {key: names(app, key) for key in PLAN}

    # Assert: the four days in the audit's order, and nothing the audit cut
    assert week == PLAN
    for day in week.values():
        assert not set(day) & set(CUT)


@pytest.mark.unit
def test_side_delts_get_three_sets_on_all_four_days(open_app):
    # Arrange
    app = open_app("eko", sessions=[])

    # Act
    raises = [[e for e in app.page.evaluate("(k) => window.__r3p.workout(k).ex", key) if "lateral raise" in e["name"]]
              for key in PLAN]

    # Assert: one lateral raise a day, 3 sets each, 12 a week
    assert [len(day) for day in raises] == [1, 1, 1, 1]
    assert sum(day[0]["sets"] for day in raises) == 12


@pytest.mark.unit
def test_every_exercise_has_sets_reps_rest_and_a_target_effort(open_app):
    # Arrange
    app = open_app("eko", sessions=[], today="2026-12-07")

    # Act: every row the way the Today tab shows it
    rows = app.page.evaluate("""() => { const t = window.__r3p, d = '2026-12-07';
        return ['upperA','lowerA','upperB','lowerB'].map(k => t.workout(k).ex.map(x => t.resolveEx(x, t.weekIndex(d), d))); }""")

    # Assert
    for day in rows:
        for r in day:
            assert r["rest"] > 0 and r["sets"] >= 1 and r["reps"], r["name"]
            assert "RPE" in r["rpe"] or "left" in r["rpe"], r["name"]
            assert r["rpe"] in r["target"], r["name"]


@pytest.mark.unit
def test_dips_are_a_swap_for_close_grip_bench(open_app):
    # Arrange
    app = open_app("eko", sessions=[])

    # Act + Assert: the audit keeps dips as a swap, not as an extra pressing exercise
    assert "Weighted dips" in app.call("swaps", "Close-grip bench press")


@pytest.mark.system
def test_logging_barbell_lunges_on_friday(open_app):
    # Arrange: Friday
    app = open_app("eko", sessions=[], today="2026-12-04")
    page = app.page
    card = page.locator(".ex", has_text="Barbell lunge").first

    # Act: open the card, log 95 x 8, save
    card.locator(".ex__head").click()
    row = card.locator(".set").first
    row.locator('input[data-f="w"]').fill("95")
    row.locator('input[data-f="r"]').fill("8")
    row.locator('[data-act="check"]').click()
    page.locator("#finishBtn").click()
    page.locator('[data-act="confirmsave"]').click()
    page.locator("#toastMsg", has_text="Lower B saved").wait_for()

    # Assert
    saved = [s for s in app.stored("sessions") if s["id"] == "2026-12-04-lowerB"][0]
    lunge = [e for e in saved["exercises"] if e["name"] == "Barbell lunge"][0]
    assert lunge["sets"][0] == {"w": 95, "r": 8}
    assert app.errors == []


@pytest.mark.system
def test_the_grey_weight_is_logged_and_the_rpe_tapped_is_saved(open_app):
    # Arrange: Monday of the first full week on the new plan; nothing typed in
    app = open_app("eko", sessions=[], today="2026-12-07")
    page = app.page
    card = page.locator(".ex", has_text="Top set").first

    # Act: tick the top set as it is suggested, tap RPE 8.5, save (the first card is already open)
    if "open" not in card.get_attribute("class"):
        card.locator(".ex__head").click()
    box = card.locator('.set input[data-f="w"]').first
    grey = box.get_attribute("placeholder")
    card.locator('[data-act="check"]').first.click()
    card.locator('.rpe [data-v="8.5"]').first.click()
    page.locator("#finishBtn").click()
    page.locator('[data-act="confirmsave"]').click()
    page.locator("#toastMsg", has_text="Upper A saved").wait_for()

    # Assert: 230 x 3 went in from the grey numbers, with the RPE, and the export has it too
    saved = [s for s in app.stored("sessions") if s["id"] == "2026-12-07-upperA"][0]
    top = [e for e in saved["exercises"] if e["name"] == "Bench press – top set"][0]
    assert grey == "230"
    assert top["sets"][0] == {"w": 230, "r": 3, "rpe": 8.5}
    csv = app.call("toCsv")
    assert csv.splitlines()[0].endswith("note,rpe")
    assert any(line.endswith(",8.5") and "Bench press – top set" in line for line in csv.splitlines())
    assert app.errors == []


@pytest.mark.integration
def test_rpe_survives_a_csv_export_and_restore(open_app):
    # Arrange: one bench set with an RPE on it
    done = workout("2026-12-07", "upperA", "Upper A", [("Bench press – top set", [(230, 3)])])
    done["exercises"][0]["sets"][0]["rpe"] = 8
    app = open_app("eko", sessions=[done], today="2026-12-08")

    # Act
    back = app.page.evaluate("() => window.__r3p.sessionsFromCsv(window.__r3p.toCsv())")

    # Assert
    assert back[0]["exercises"][0]["sets"][0] == {"w": 230, "r": 3, "rpe": 8}


@pytest.mark.system
@pytest.mark.parametrize("copy, today", [("eko", "2026-12-03"), ("eko", "2026-12-07"), ("shayan", "2026-12-03")])
def test_bench_day_shows_the_forearm_reminder_once(open_app, copy, today):
    # Arrange: Thursday Dec 3 and Monday Dec 7 are bench days
    app = open_app(copy, sessions=[], today=today, storage=None if copy == "eko" else FRIEND)

    # Act
    grip = app.page.locator(".grip")

    # Assert: one reminder, on the first bench row, and the old drawing is gone
    assert grip.count() == 1
    assert grip.locator("svg").count() == 0
    assert "forearms are perpendicular to the floor" in grip.inner_text()
    assert app.errors == []


@pytest.mark.system
@pytest.mark.parametrize("today, cards", [("2026-12-07", 9), ("2026-12-09", 8), ("2026-12-03", 8), ("2026-12-04", 10)])
def test_every_exercise_card_shows_start_and_end_photos_and_steps(open_app, today, cards):
    # Arrange: one day of each workout
    app = open_app("eko", sessions=[], today=today)

    # Act
    count = app.page.locator("li.ex[data-ex]").count()
    hows = app.page.locator("li.ex[data-ex] figure.how")
    labels = app.page.locator("li.ex[data-ex] .how__pics span").all_inner_texts()
    repeats = 1 if today in ("2026-12-07", "2026-12-09") else 0   # the back-off row has steps but doesn't repeat the photos

    # Assert: every card has its steps; the photos are a Start and an End picture side by side (nothing fades)
    assert count == cards and hows.count() == cards
    assert labels == ["Start", "End"] * (cards - repeats)
    for k in range(cards):
        assert hows.nth(k).locator("li").count() >= 2
    assert app.errors == []


@pytest.mark.system
def test_short_rest_becomes_90_seconds_when_reps_fall_by_more_than_3(open_app):
    # Arrange: Thursday, dumbbell lateral raises (1 minute rest)
    app = open_app("eko", sessions=[], today="2026-12-03")
    page = app.page
    card = page.locator(".ex", has_text="Dumbbell lateral raise").first
    card.locator(".ex__head").click()
    rows = card.locator(".set")

    # Act: 15 reps, then only 10
    rows.nth(0).locator('input[data-f="r"]').fill("15")
    rows.nth(0).locator('[data-act="check"]').click()
    first = page.locator("#timer").inner_text()
    rows.nth(1).locator('input[data-f="r"]').fill("10")
    rows.nth(1).locator('[data-act="check"]').click()
    second = page.locator("#timer").inner_text()

    # Assert
    assert "1:00" in first and "1:30" in second
    assert app.errors == []
