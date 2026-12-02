"""Unit tests: the suggested weights and "last time" on the Today tab.

Each test puts a few workouts on a fresh phone, then asks the app for one number.
Dates: Mon Nov 16, Wed Nov 18 and Thu Nov 19 2026 are in the same training week; Nov 11 and 12 are the week before.
"""
import pytest

from conftest import workout

WED = "2026-11-18"
THU = "2026-11-19"


@pytest.mark.unit
def test_estimated_max_matches_the_csv_export(open_app):
    # Arrange
    app = open_app("eko", sessions=[])

    # Act
    est = app.call("e1rm", 185, 5)

    # Assert: 185 x 5 is about 216 in the export's est_max_lbs column
    assert round(est) == 216


@pytest.mark.unit
def test_next_week_goes_up_5_but_same_week_stays(open_app):
    # Arrange
    app = open_app("eko", sessions=[])
    this_week = app.call("weekIndex", WED)

    # Act
    after_last_week = app.call("plusFive", {"date": "2026-11-11", "w": 100}, this_week)
    after_monday = app.call("plusFive", {"date": "2026-11-16", "w": 100}, this_week)

    # Assert
    assert after_last_week == 105
    assert after_monday == 100


@pytest.mark.unit
def test_a_skipped_day_does_not_count_for_the_target(open_app):
    # Arrange: leg extensions done on Nov 4 (every set at 12), skipped on Nov 11 (logged as 0 x 0)
    app = open_app("eko", sessions=[
        workout("2026-11-04", "lowerA", "Lower A", [("Leg extension", [(195, 12), (195, 12)])]),
        workout("2026-11-11", "lowerA", "Lower A", [("Leg extension", [(0, 0), (0, 0)], "Machine broken")]),
    ])

    # Act
    t = app.target("lowerA", "Leg extension", WED)

    # Assert: 195 + 5, not 0 + 5
    assert t["w"] == 200


@pytest.mark.unit
def test_last_time_shows_the_last_day_you_actually_did_it(open_app):
    # Arrange: same as above, the Nov 11 sets are 0 x 0
    app = open_app("eko", sessions=[
        workout("2026-11-04", "lowerA", "Lower A", [("Hip abductor machine", [(195, 12), (195, 12)])]),
        workout("2026-11-11", "lowerA", "Lower A", [("Hip abductor machine", [(0, 0), (0, 0)], "Skipped today")]),
    ])

    # Act
    last = app.call("lastDone", {"name": "Hip abductor machine"}, WED)

    # Assert
    assert last["date"] == "2026-11-04"


@pytest.mark.unit
def test_sets_of_2_reps_or_fewer_do_not_count(open_app):
    # Arrange: an off day at 225 x 2, the real working weight the week before was 205 x 6
    app = open_app("eko", sessions=[
        workout("2026-11-04", "lowerA", "Lower A", [("Leg extension", [(205, 6)])]),
        workout("2026-11-11", "lowerA", "Lower A", [("Leg extension", [(225, 2)])]),
    ])

    # Act
    last = app.call("lastWorking", ["Leg extension"], WED)

    # Assert
    assert last["w"] == 205
    assert last["skip"] == "2026-11-11"


@pytest.mark.unit
@pytest.mark.parametrize("reps, expected", [([12, 12, 11], 35), ([15, 15, 15], 35), ([20, 20, 20], 40), ([10, 12, 12], 30)])
def test_small_lifts_earn_the_next_5_lbs_with_reps(open_app, reps, expected):
    # Arrange: dumbbell lateral raise, 12-15 reps, done last week at 35 lbs
    app = open_app("eko", sessions=[
        workout("2026-11-12", "upperB", "Upper B", [("DB lateral raise", [(35, r) for r in reps])]),
    ])

    # Act
    t = app.target("upperB", "DB lateral raise", THU)

    # Assert: same weight until every set hits 15 and then 20 (5 lbs is a 14% jump here), then + 5;
    # a first set under 12 means 5 lighter
    assert t["w"] == expected


@pytest.mark.unit
def test_wednesday_rdl_is_barbell_and_carries_on_from_the_barbell_numbers(open_app):
    # Arrange: barbell RDLs on Nov 4 and Nov 11 (the whole bar), dumbbell ones before that
    app = open_app("eko", sessions=[
        workout("2026-10-28", "lowerA", "Lower A", [("Romanian deadlift", [(75, 6), (75, 6)], "Dumbbells this time")]),
        workout("2026-11-04", "lowerA", "Lower A", [("Romanian deadlift", [(135, 6), (135, 6)], "Did this on squat barbell")]),
        workout("2026-11-11", "lowerA", "Lower A", [("Romanian deadlift", [(140, 8), (140, 8)])]),
    ])

    # Act
    wednesday = app.page.evaluate("() => window.__r3p.workout('lowerA').ex.map(x => x.name)")
    t = app.target("lowerA", "Romanian deadlift", WED)

    # Assert: straps now, so it's the barbell RDL right after squats, at 140 + 5
    assert "DB Romanian deadlift" not in wednesday
    assert wednesday.index("Romanian deadlift") == wednesday.index("Squat – back-off sets") + 1
    assert t["w"] == 145


OLD_GRIP = [
    workout("2026-11-26", "upperB", "Upper B", [
        ("Bench press – heavy set", [(250, 3)]), ("Bench press – volume", [(215, 6), (215, 6)]),
        ("Incline DB press", [(85, 6), (80, 6)]), ("Weighted dips", [(50, 8)])]),
    workout("2026-11-30", "upperA", "Upper A", [
        ("Bench press – top set", [(255, 1)]), ("Bench press – back-off sets", [(215, 6), (215, 6)]),
        ("Pull-ups", [(45, 10), (45, 7), (45, 5)]), ("Reverse pec deck", [(88, 12), (88, 12)])]),
]
MON = "2026-12-07"
NEXT_MON = "2026-12-14"


def with_rpe(session, rpe):
    for e in session["exercises"]:
        for x in e["sets"]:
            x["rpe"] = rpe
    return session


@pytest.mark.unit
def test_first_week_of_the_new_plan_starts_lighter_on_the_new_grip(open_app):
    # Arrange: the last benches on the old grip were 250 x 3 and 255 x 1
    app = open_app("eko", sessions=OLD_GRIP, today="2026-12-03")

    # Act
    volume = app.target("upperB", "Bench press – volume", "2026-12-03")
    close = app.target("upperB", "Close-grip bench press", "2026-12-03")
    top = app.target("upperA", "Bench press – top set", MON)
    back = app.target("upperA", "Bench press – back-off sets", MON)
    pullups = app.target("upperA", "Pull-ups", MON)
    incline = app.target("upperA", "Incline DB press", MON)

    # Assert: the audit's starting weights, not last week's numbers plus 5
    assert (volume["w"], close["w"], top["w"], back["w"]) == (195, 170, 230, 205)
    assert (pullups["w"], incline["w"]) == (35, 70)


@pytest.mark.unit
def test_rpe_calculator_sets_the_start_from_the_best_recent_set(open_app):
    # Arrange: the same logs on a friend's phone, which has no built-in first weights
    app = open_app("shayan", sessions=OLD_GRIP, today="2026-12-03", storage={"profile": {"bench": 135, "squat": 135, "start": [2026, 9, 26]}})

    # Act
    top = app.target("upperA", "Bench press – top set", MON)
    incline = app.target("upperA", "Incline DB press", MON)
    deck = app.target("upperA", "Reverse pec deck", MON)
    grey = app.box_weight("upperA", "Incline DB press", MON)

    # Assert: 250 x 3 is an estimated max of 275, and 3 reps at RPE 8 off that is 235.
    # 85 x 6 is about 102; 10 reps with 1-2 left off that is about 75. 88 x 12 gives 80 for 15 reps.
    assert top["w"] == 235 and "RPE calculator" in top["why"]
    assert incline["w"] == 75 and "RPE calculator" in incline["why"]
    assert deck["w"] == 80
    assert grey == "75"


@pytest.mark.unit
@pytest.mark.parametrize("reps, rpe, expected", [(3, 8, 235), (3, 7, 235), (3, None, 230), (3, 8.5, 230), (3, 9, 230),
                                                 (3, 9.5, 220), (2, 9, 220), (1, None, 220)])
def test_top_set_follows_the_reps_and_rpe_you_logged(open_app, reps, rpe, expected):
    # Arrange: Monday's paused top set was 230
    done = workout(MON, "upperA", "Upper A", [("Bench press – top set", [(230, reps)])])
    if rpe is not None:
        with_rpe(done, rpe)
    app = open_app("eko", sessions=OLD_GRIP + [done], today=NEXT_MON)

    # Act
    top = app.target("upperA", "Bench press – top set", NEXT_MON)

    # Assert: RPE 8 or easier goes up 5, 8.5-9 or no RPE tapped repeats, over 9 or a missed rep drops 10
    assert top["w"] == expected


@pytest.mark.unit
@pytest.mark.parametrize("reps, rpe, expected", [([6, 6, 6, 6], 7, 200), ([6, 6, 6, 6], 7.5, 200), ([6, 6, 6, 6], None, 195),
                                                 ([6, 6, 6, 6], 8, 195), ([6, 6, 6, 5], 7, 195), ([6, 6, 5, 4], 8, 190),
                                                 ([6, 6, 6, 6], 9.5, 190)])
def test_volume_sets_go_up_only_when_they_felt_easy(open_app, reps, rpe, expected):
    # Arrange: Thursday's 4 x 6 at 195
    done = workout("2026-12-03", "upperB", "Upper B", [("Bench press – volume", [(195, r) for r in reps])])
    if rpe is not None:
        with_rpe(done, rpe)
    app = open_app("eko", sessions=OLD_GRIP + [done], today="2026-12-10")

    # Act
    volume = app.target("upperB", "Bench press – volume", "2026-12-10")

    # Assert
    assert volume["w"] == expected


@pytest.mark.unit
def test_squat_top_set_and_back_offs_use_the_same_rules(open_app):
    # Arrange: first squat day on the new plan, 240 x 4 at RPE 8 and back-offs at RPE 7
    done = workout("2026-12-09", "lowerA", "Lower A", [("Squat – top set", [(240, 4)]), ("Squat – back-off sets", [(215, 6), (215, 6)])])
    done["exercises"][0]["sets"][0]["rpe"] = 8
    for x in done["exercises"][1]["sets"]:
        x["rpe"] = 7
    app = open_app("eko", sessions=[done], today="2026-12-16")

    # Act
    first = app.page.evaluate("() => { const t = window.__r3p; return t.mainTarget('squatTop', '2026-12-09').w; }")
    top = app.target("lowerA", "Squat – top set", "2026-12-16")
    back = app.target("lowerA", "Squat – back-off sets", "2026-12-16")

    # Assert
    assert first == 240
    assert (top["w"], back["w"]) == (245, 220)


@pytest.mark.unit
@pytest.mark.parametrize("reps, expected", [([10, 10, 10], 75), ([10, 9, 8], 70), ([6, 6, 6], 65)])
def test_accessories_on_the_new_plan_use_double_progression(open_app, reps, expected):
    # Arrange: incline dumbbell press, 8-10 reps, 70s on the first Monday
    done = workout(MON, "upperA", "Upper A", [("Incline DB press", [(70, r) for r in reps])])
    app = open_app("eko", sessions=OLD_GRIP + [done], today=NEXT_MON)

    # Act
    incline = app.target("upperA", "Incline DB press", NEXT_MON)

    # Assert: the old 85s no longer decide anything
    assert incline["w"] == expected


@pytest.mark.unit
def test_page_shows_weight_reps_and_effort_for_an_accessory(open_app):
    # Arrange
    app = open_app("eko", sessions=OLD_GRIP, today=MON)

    # Act
    card = app.page.locator(".ex", has_text="Incline dumbbell press").first.inner_text()

    # Assert: 70 lbs x 8-10 with 1-2 reps left, 3 sets
    assert "70" in card and "8–10" in card and "1–2 reps left" in card and "3 sets" in card
    assert app.errors == []


@pytest.mark.unit
def test_the_day_of_the_plan_change_is_already_on_the_new_plan(open_app):
    # Arrange: Wednesday Dec 2, the day the plan changed; the last squat day was 245 x 4
    old = workout("2026-11-25", "lowerA", "Lower A", [("Squat – top set", [(245, 4)]), ("Squat – back-off sets", [(225, 6), (225, 6)]),
                                                     ("Seated calf raise", [(150, 15), (125, 20), (125, 20)])])
    app = open_app("eko", sessions=[old], today="2026-12-02")

    # Act
    top = app.target("lowerA", "Squat – top set", "2026-12-02")
    back = app.target("lowerA", "Squat – back-off sets", "2026-12-02")
    calves = app.target("lowerA", "Seated calf raise", "2026-12-02")

    # Assert: the new plan's first weights, not last week's numbers plus 5
    assert (top["w"], back["w"], calves["w"]) == (240, 215, 125)


def top_set(date, w, reps, rpe):
    done = workout(date, "upperA", "Upper A", [("Bench press – top set", [(w, reps)]), ("Bench press – back-off sets", [(205, 5), (205, 5), (205, 5)])])
    return with_rpe(done, rpe)


@pytest.mark.unit
def test_bench_cycle_goes_triples_doubles_single_then_triples_again(open_app):
    # Arrange: week 6 (Jan 11) was a triple at 250, RPE 8, with back-offs at RPE 7.5
    app = open_app("eko", sessions=[top_set("2027-01-11", 250, 3, 8)], today="2027-01-18")

    # Act: week 7 is the first doubles week
    top = app.page.evaluate("() => window.__r3p.mainTarget('benchTop', '2027-01-18')")
    back = app.page.evaluate("() => window.__r3p.mainTarget('benchBack', '2027-01-18')")

    # Assert: 250 x 3 at RPE 8 is an estimated max of about 292; a double at RPE 8 off that is about 255.
    # Back-offs go from 5 reps to 4.
    assert (top["reps"], top["w"], top["rpe"]) == ("2", 255, "RPE 8")
    assert (back["reps"], back["sets"]) == ("4", 3)
    assert "Doubles block (week 7 of 13)" in top["why"]


@pytest.mark.unit
def test_week_13_is_one_heavy_single_with_no_back_off_sets(open_app):
    # Arrange: week 12 (Feb 22) was a double at 265, RPE 8
    app = open_app("eko", sessions=[top_set("2027-02-22", 265, 2, 8)], today="2027-03-01")

    # Act
    top = app.page.evaluate("() => window.__r3p.mainTarget('benchTop', '2027-03-01')")
    monday = app.page.locator("li.ex[data-ex] .ex__name").all_inner_texts()
    after = open_app("eko", sessions=[top_set("2027-03-01", 280, 1, 9)], today="2027-03-08")
    again = after.page.evaluate("() => window.__r3p.mainTarget('benchTop', '2027-03-08')")

    # Assert: a single at RPE 9, the back-off row is gone that day, and the next week is triples again
    assert (top["reps"], top["rpe"]) == ("1", "RPE 9") and top["w"] == 280
    assert len(monday) == 8 and not any("back-off" in m for m in monday)
    assert (again["reps"], again["rpe"]) == ("3", "RPE 8") and again["w"] == 255
    assert app.errors == [] and after.errors == []


@pytest.mark.unit
def test_pivot_week_after_the_bench_estimate_drops_two_mondays_in_a_row(open_app):
    # Arrange: 235 x 3 at RPE 8, then the same weight at RPE 9, then at RPE 9.5: the estimate fell twice
    hist = [top_set("2026-12-07", 235, 3, 8), top_set("2026-12-14", 235, 3, 9), top_set("2026-12-21", 235, 3, 9.5)]
    app = open_app("eko", sessions=hist, today="2026-12-28")

    # Act: Monday Dec 28 is the pivot week; Jan 4 is back to normal
    top = app.page.evaluate("() => window.__r3p.mainTarget('benchTop', '2026-12-28')")
    back = app.page.evaluate("() => window.__r3p.mainTarget('benchBack', '2026-12-28')")
    row = app.page.evaluate("""() => { const t = window.__r3p, d = '2026-12-28';
        return t.resolveEx(t.workout('upperA').ex.find(x => x.name === 'Incline DB press'), t.weekIndex(d), d); }""")
    light = top_set("2026-12-28", 205, 3, 6)
    later = open_app("eko", sessions=hist + [light], today="2027-01-04")
    normal = later.page.evaluate("() => window.__r3p.mainTarget('benchTop', '2027-01-04')")
    row_after = later.page.evaluate("""() => { const t = window.__r3p, d = '2027-01-04';
        return t.resolveEx(t.workout('upperA').ex.find(x => x.name === 'Incline DB press'), t.weekIndex(d), d); }""")

    # Assert: RPE 9.5 means 10 lbs off (225), then about 10% lighter for the pivot week; one set fewer everywhere.
    # The week after starts from the last normal Monday, not from the light one.
    assert top["w"] == 205 and "Pivot week" in top["why"]
    assert back["sets"] == 2 and row["sets"] == 2
    assert normal["w"] == 225 and "Pivot week" not in normal["why"]
    assert row_after["sets"] == 3


@pytest.mark.unit
@pytest.mark.parametrize("reps, weight, shown", [([15, 15, 15], 20, "12–20"), ([20, 20, 20], 25, None), ([14, 13, 12], 20, None)])
def test_light_dumbbells_earn_the_jump_with_reps_first(open_app, reps, weight, shown):
    # Arrange: 20 lb lateral raises on the new plan (20 to 25 lbs is 25% more)
    done = workout(MON, "upperA", "Upper A", [("DB lateral raise", [(20, r) for r in reps])])
    app = open_app("eko", sessions=[done], today="2026-12-10")

    # Act
    rec = app.page.evaluate("""() => { const t = window.__r3p, d = '2026-12-10';
        const r = t.resolveEx(t.workout('upperB').ex.find(x => x.name === 'DB lateral raise'), t.weekIndex(d), d);
        return t.recommend(r, d); }""")

    # Assert: at 15s the weight stays and the range stretches to 20; only all 20s move to 25
    assert rec["w"] == weight
    assert rec.get("reps") == shown


@pytest.mark.unit
def test_heavier_accessories_still_go_up_5_at_the_top_of_the_range(open_app):
    # Arrange: 70 lb incline press, every set at 10 (5 lbs is 7% more, so no extra reps needed)
    done = workout(MON, "upperA", "Upper A", [("Incline DB press", [(70, 10), (70, 10), (70, 10)])])
    app = open_app("eko", sessions=[done], today=NEXT_MON)

    # Act + Assert
    assert app.target("upperA", "Incline DB press", NEXT_MON)["w"] == 75


@pytest.mark.unit
def test_rows_with_a_first_weight_show_it_in_grey_before_anything_is_logged(open_app):
    # Arrange: first week of the new plan, nothing logged on it yet
    app = open_app("eko", sessions=OLD_GRIP, today="2026-12-02")

    # Act: the weight box of every exercise on all four days
    boxes = app.page.evaluate("""() => { const t = window.__r3p, days = {lowerA: '2026-12-02', upperB: '2026-12-03', lowerB: '2026-12-04', upperA: '2026-12-07'}, out = {};
        for (const k in days) t.workout(k).ex.forEach(x => { out[k + ' / ' + x.name] = t.phWeight(t.resolveEx(x, t.weekIndex(days[k]), days[k]), days[k]); });
        return out; }""")

    # Assert: bench, squat and every row the audit gave a first weight are filled in, including the
    # single-arm pulldown that has never been logged
    want = {"lowerA / Squat – top set": "240", "lowerA / Squat – back-off sets": "215", "lowerA / Romanian deadlift": "160",
            "lowerA / Seated calf raise": "125", "lowerA / Cable crunch": "75", "upperB / Bench press – volume": "195",
            "upperB / Close-grip bench press": "170", "upperB / Lat pulldown": "180", "lowerB / Barbell lunge": "70",
            "lowerB / Hip thrust": "360", "lowerB / Single-arm lat pulldown": "60", "lowerB / Hammer curl": "30",
            "upperA / Bench press – top set": "230", "upperA / Bench press – back-off sets": "205", "upperA / Pull-ups": "35",
            "upperA / Incline DB press": "70", "upperA / DB lateral raise": "20", "upperA / Overhead cable extension": "55"}
    assert {k: boxes[k] for k in want} == want
