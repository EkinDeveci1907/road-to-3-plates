"""System tests for v5.12: the app after the 11-week table is over, and the small Today fixes."""
import pytest

from conftest import workout

# Eko's plan starts Monday Sep 28, so week 11 ends on Sunday Dec 13
HEAVY = workout("2026-12-10", "upperB", "Upper B", [("Bench press – heavy set", [(250, 3)])])


def open_tab(app, tab):
    app.page.locator(f'.tabs button[data-tab="{tab}"]').click()
    app.page.wait_for_timeout(400)


@pytest.mark.system
@pytest.mark.parametrize("today, label", [("2026-12-07", "Week 11 of 11"), ("2026-12-14", "Week 12"), ("2027-01-04", "Week 15")])
def test_week_number_keeps_counting_after_week_11(open_app, today, label):
    # Act
    app = open_app("eko", sessions=[HEAVY], today=today)

    # Assert
    assert app.page.inner_text("#weeks") == label
    assert app.errors == []


@pytest.mark.system
def test_top_set_list_keeps_rolling_after_week_11(open_app):
    # Arrange: Monday of week 13
    app = open_app("eko", sessions=[HEAVY], today="2026-12-21")

    # Act
    open_tab(app, "progress")
    rows = app.page.locator(".road li")
    text = app.page.inner_text(".road")

    # Assert: last 8 weeks, this week, next 2. This week is marked, September is gone.
    assert rows.count() == 11
    assert "This week" in app.page.inner_text(".road li.now")
    assert "Dec 21" in app.page.inner_text(".road li.now")
    assert "Jan 4" in text
    assert "Sep 28" not in text
    assert "Top sets" in app.page.inner_text("#rb-h")
    assert app.errors == []


@pytest.mark.system
def test_top_set_list_during_the_block_starts_at_week_1(open_app):
    # Arrange: week 8
    app = open_app("eko", sessions=[], today="2026-11-18")

    # Act
    open_tab(app, "progress")

    # Assert
    assert "Sep 28" in app.page.inner_text(".road li >> nth=0")
    assert "This block" in app.page.inner_text("#rb-h")


@pytest.mark.system
def test_back_off_row_shows_its_own_last_sets(open_app):
    # Arrange: Monday, after a Monday with a top set and back-off sets
    last = workout("2026-11-16", "upperA", "Upper A", [("Bench press – top set", [(240, 3)]),
                                                        ("Bench press – back-off sets", [(205, 6), (205, 6)])])
    app = open_app("eko", sessions=[last], today="2026-11-23")

    # Act
    rows = app.page.locator(".ex[data-ex] .ex__sub")

    # Assert
    assert "240" in rows.nth(0).inner_text()
    assert "205" in rows.nth(1).inner_text()


@pytest.mark.system
def test_a_skipped_set_is_not_counted_as_a_set(open_app):
    # Arrange: one real set and one 0 x 0
    done = workout("2026-11-16", "upperA", "Upper A", [("Barbell row", [(120, 8), (0, 0)])])
    app = open_app("eko", sessions=[done], today="2026-11-16")

    # Assert: the bar at the bottom says 1 set
    assert "1 set" in app.page.inner_text("#finishMeta")
    assert "2 sets" not in app.page.inner_text("#finishMeta")


@pytest.mark.system
def test_cannot_log_a_workout_on_a_future_day(open_app):
    # Arrange
    app = open_app("eko", sessions=[], today="2026-11-18")
    date = app.page.locator('input[data-f="date"]')

    # Act
    date.fill("2026-11-25")

    # Assert
    assert date.input_value() == "2026-11-18"
    assert app.page.evaluate("() => window.__r3p.state().drafts.lowerA.date") == "2026-11-18"


@pytest.mark.system
def test_no_rest_timer_after_the_last_set_of_the_workout(open_app):
    # Arrange: Wednesday, every set but the last one already ticked
    app = open_app("eko", sessions=[], today="2026-11-18")
    page = app.page
    page.evaluate("""() => {
        const d = window.__r3p.state().drafts;
        Object.values(d.lowerA.ex).forEach(e => e.sets.forEach(s => { s.w = '100'; s.r = '8'; s.done = true; }));
        const names = Object.keys(d.lowerA.ex), last = d.lowerA.ex[names[names.length - 1]];
        last.sets[last.sets.length - 1].done = false;
        d.lowerA.startedAt = Date.now();
        localStorage.setItem('r235.drafts', JSON.stringify(d));
    }""")
    page.reload()
    page.wait_for_function("() => window.__r3p")

    # Act: tick the one set that's left
    page.locator(".ex.open .set:not(.is-done) [data-act='check']").click()

    # Assert
    assert "show" not in page.locator("#timer").get_attribute("class")
    assert "End workout" in page.inner_text("#toastMsg")
    assert app.errors == []


@pytest.mark.system
def test_friday_has_no_cable_lateral_raise_and_typed_sets_are_kept(open_app):
    # Arrange: a Friday workout in progress from before the update, with a cable lateral raise set typed in
    draft = {"lowerB": {"date": "2026-12-04", "created": "2026-12-04", "startedAt": 1, "swap": {}, "extra": [],
                        "ex": {"Cable lateral raise": {"sets": [{"w": "15", "r": "12", "done": True}], "note": ""}}}}

    # Act
    app = open_app("eko", sessions=[], today="2026-12-04", storage={"drafts": draft})
    plan = app.page.evaluate("() => window.__r3p.workout('lowerB').ex.map(x => x.name)")

    # Assert: gone from the plan, the typed set shows as an added exercise, and it is still a swap
    assert "Cable lateral raise" not in plan
    assert plan[:3] == ["DB shoulder press", "Cable archer pull", "Barbell lunge"]
    assert "Cable lateral raise" in app.page.inner_text("#main")
    assert "Cable lateral raise" in app.call("swaps", "DB lateral raise")
    assert app.errors == []
