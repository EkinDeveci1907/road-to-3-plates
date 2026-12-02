# Road to 3 Plates

My training app: today's lifts with recommended weights, set logging, rest timer, progress toward a 315 bench, food and supplements.

Open it on iPhone in Safari, tap Share, then Add to Home Screen. It opens full screen and works offline.
Logs are saved on the phone. Settings (gear) → Back up now keeps a copy; Restore takes that file or the CSV export. `backups/` has repo-side snapshots.

## Links
- Me: https://ekindeveci1907.github.io/road-to-3-plates/
- Ahmed: https://ekindeveci1907.github.io/Ahmed/ (repo `ahmed`; old link `3-plates` just points there)
- Shayan: https://ekindeveci1907.github.io/road-to-3-plates/shayan/ (folder `shayan/` in this repo)
- Pavle: https://ekindeveci1907.github.io/road-to-3-plates/pavle/ (folder `pavle/` in this repo)

## The plan (v6.0, Dec 2)
Rebuilt from a research audit of the whole routine. Mon Upper A, Wed Lower A, Thu Upper B, Fri Lower B, same as before, with fewer and better-placed sets.
Every row shows the exact weight, the reps and a target effort. RPE is how hard a set felt out of 10: 10 = nothing left, 9 = 1 rep left, 8 = 2 reps left.

- Mon Upper A: bench top set, paused (1 × 3 at RPE 8) → paused back-off sets (3 × 5 at RPE 7–8) → weighted pull-ups 3 × 6–8 → incline dumbbell press 3 × 8–10 → chest-supported row 3 × 8–10 → dumbbell lateral raise 3 × 12–15 → reverse pec deck 2 × 12–15 → overhead rope extension 3 × 8–12 → incline dumbbell curl 3 × 8–12
- Wed Lower A: squat top set (1 × 4 at RPE 8) → back-off sets (2 × 6 at RPE 7) → barbell Romanian deadlift 3 × 6–8 → seated leg curl 3 × 8–12 → leg extension 2 × 10–12 → seated calf raise 3 × 10–15 → cable lateral raise 3 × 12–20 → cable crunch 3 × 10–15
- Thu Upper B: bench volume sets (4 × 6 at RPE 7–8) → close-grip bench 3 × 6–8 → lat pulldown 3 × 8–12 → close-grip cable row 2 × 10–12 → cable fly 3 × 10–15 → dumbbell lateral raise 3 × 12–15 → EZ-bar incline skull crusher 3 × 8–12 → EZ-bar curl 3 × 8–10
- Fri Lower B: barbell lunge 3 × 8 → hip thrust 2 × 8–10 → seated leg curl 3 × 8–12 → leg extension 3 × 10–12 → single-arm lat pulldown 2 × 10–12 → cable lateral raise 3 × 12–20 → rope face pull 2 × 12–15 → dumbbell hammer curl 2 × 10–12 → cable crunch 2 × 10–15

What changed from v5: the wide-grip bench set, Friday shoulder press, dips, archer pull, shrugs, back extensions, decline sit-ups, pushdowns, the Bayesian and African curls, the abductor, the low-to-high fly and the barbell row are out. Paused bench, close-grip bench, the chest-supported row, the single-arm lat pulldown and the hammer curl are in. Side delts went from 5–6 sets a week to 12. Dips are a swap for close-grip bench.

Bench grip (since Dec 2): one finger-width wider per hand than the old grip (thumb tip at the edge of the knurling), about 1.5× shoulder width.
The first bench row of each bench day shows a drawing of the old and new hand position on the bar, with the set-up steps under it (`gripBlock`). Close-grip bench: index fingers where the knurling starts.
Every exercise card shows two photos of the movement (start and end position, fading between them) with a one-line form cue, v6.1. The same picture is behind How to.

## How targets work (the RPE calculator)
The number in grey in the weight box is the weight to use. Ticking a set without typing logs that weight and the target reps.
- Starting weights: logs from before Dec 2 (`PLAN6`) only set where each exercise starts. The app takes the best set from your last three sessions of it, works out an estimated max, and turns that into the weight that should reach the top of the rep range at the target effort (`rpeLoad`). My copy also has first weights from the audit for some rows (`CFG.first`: bench 230, squat 240, close-grip 170, pull-ups +35 and so on); friends' copies use the calculator for everything.
- Bench and squat top sets: after each set you tap the RPE you felt. RPE 8 or easier (or no RPE tapped) → 5 lbs more next week. RPE 8.5–9 → same weight. Over RPE 9 or a missed rep → 10 lbs less.
- Back-off and volume sets: up 5 lbs when every set got its reps at RPE 7.5 or easier, 5 lbs less when a set fell 2 reps short or went over RPE 9, otherwise the same weight. Their first weight is a share of the top set (paused back-offs 89%, Thursday volume 85%, squat back-offs 90%).
- Everything else (double progression): same weight until every set hits the top of the rep range, then up 5 lbs. If the first set falls under the bottom of the range, 5 lbs less.
- A bench or squat row stays open after its last set until the RPE is tapped, then the next exercise opens.
- The RPE is saved with the set and is the last column (`rpe`) of the CSV export. Older exports without it still restore.
- "Last time" shows the most recent time you did that exercise, any day. A skipped day (only 0 × 0 sets or just a note) doesn't count.
- Progress: the 315 date is the earliest it could be if every Monday top set went up 5 lbs. It is not a forecast.
- No deload weeks. The Monday top set drops 10 lbs by itself after a miss.

## Stats tab (v5.9)
Everything logged on this phone, for 4 weeks, 12 weeks or all time. It only reads, it never saves, so it can't change anyone's data.
- Totals: workouts, sets (0 × 0 skipped sets don't count), lbs moved, hours, average workout, new bests, each with the change against the same days before.
- Every week: weight moved per Monday-to-Sunday week. Showing up: weeks in a row with a workout, planned workouts done in the last 8 full weeks, each workout's hit rate.
- Sets per muscle this week against 10 hard sets, with the weekly average. Getting stronger: estimated max of the main lifts, last 4 weeks vs the 4 before. Most improved and latest bests.
- Body and food: latest weigh-in, gain pace, protein for the last 7 days, creatine streak.

## Today tab
- All seven days across the top, opens on today. Tue, Sat and Sun are rest days: a rest page (eat, sleep, chill) that says what's next, offers "Train anyway", and keeps a missed day open until Sunday ("Do Lower B today").
- Mon/Wed/Thu/Fri dots fill in as the week goes. Swipe left or right to move between days.
- A finished exercise folds to one line. Once a workout is saved the bar says "Workout done" with a Review button.
- The last set of the workout doesn't start a rest timer; it says to tap End workout (v5.12). A set logged as 0 × 0 isn't counted as a set anywhere.
- Bench and squat rows show their own last sets when folded (the back-off row shows the back-off sets, not the top set). The date at the bottom can't be set to a day that hasn't happened.
- Left open in the background and opened again on a new day, Today moves to that day (v5.8). A workout you're still logging past midnight stays on screen with its own date.
- Rest timer: silent. When rest is over it shows "Go" and highlights the next set (no beep).
- Progress: weight-gain pace from weekly weigh-in averages, and a 315 countdown from the Monday top set.

## Updating
Every copy is built from this repo's `index.html`. A change goes like this:

1. Make a branch. Edit `index.html`, bump `APP_VERSION` in it and `VERSION` in `sw.js` (phones only update when `sw.js` changes).
2. Rebuild the friends' copies (one codebase, different name and storage prefix):

       python3 tools/make-friend.py Shayan shy shy shayan/index.html shayan/sw.js shayan/manifest.webmanifest
       python3 tools/make-friend.py Pavle  pav pav pavle/index.html pavle/sw.js pavle/manifest.webmanifest
       python3 tools/make-friend.py Ahmed  tpf ahm ../ahmed/index.html ../ahmed/sw.js ../ahmed/manifest.webmanifest --old-link
       python3 tools/make-friend.py Ahmed  tpf tpf ../3-plates/index.html ../3-plates/sw.js ../3-plates/manifest.webmanifest --old-link

3. Run the tests: `pip install -r requirements-dev.txt && python -m playwright install chromium && pytest`
4. Push the branch and open a pull request. CI (`.github/workflows/ci.yml`) runs lint → test → build. Merge only when it's green.
   GitHub Pages publishes `main` about a minute later. Then push the rebuilt files to the `ahmed` and `3-plates` repos.

```mermaid
flowchart LR
  A[Edit index.html<br>bump sw.js] --> B[make-friend.py<br>rebuilds copies] --> C[pytest] --> D[Pull request]
  D --> E{CI: lint, test, build}
  E -- red --> A
  E -- green --> F[Merge to main] --> G[GitHub Pages] --> H[Phones update on next open]
```

## Tests
`pytest` runs the real app in a headless Chrome at iPhone size, against all five copies (Ahmed's two are built fresh for the run).
The page gets a test hook (`window.R3P_TEST`, at the end of `index.html`) that hands the tests the app's own functions; on a phone it's never set.
The Google Sheet file (`logs.json`) and exercise photos are stubbed out, so tests only see their own workouts.

- `tests/test_targets.py`, `tests/test_plan.py` (unit): suggested weights, "last time", the weekly plan.
- `tests/test_stats.py` (unit + system): muscle groups, totals, weeks in a row, the Stats tab in every copy.
- `tests/test_new_day.py` (system + integration): Today on a new day, sheet sync after undo, unreadable storage.
- `tests/test_backup.py` (integration): CSV export ↔ restore, JSON restore, never losing or duplicating a workout.
- `tests/test_copies.py` (system): every copy opens clean, each person only sees their own workouts, logging and saving a set, an update never touches saved workouts.
- `tests/test_after_block.py` (system): week 12 and later, the rolling top-set list, the Today fixes from v5.12.
- `tests/test_build.py` (build): committed friend copies match a fresh build, no Eko data in them, the script parses, offline files exist.
- `tests/test_real_backup.py`: restores a real phone export end to end. Skipped unless you run `R3P_BACKUP=path/to/export.csv pytest tests/test_real_backup.py`.

Lint: `npm ci && npm run lint` (ESLint on the app script; errors block, code-smell warnings like very complex functions don't) and `ruff check tests tools`.
Known smell: the main click handler is one function with about 100 branches. Split it up before adding many more buttons.

## How the data is stored
Each copy keeps its data in the phone's localStorage under its own prefix, because all copies live on the same website:
`r235` (Eko), `tpf` (Ahmed, both links), `shy` (Shayan), `pav` (Pavle). Keys: `<prefix>.sessions`, `.bw` (body weight), `.checks`, `.drafts`, `.profile`.

```mermaid
classDiagram
  class Session {
    String id
    String date
    String key
    String title
    Number week
    Number mins
    Number savedAt
  }
  class Exercise {
    String name
    String note
  }
  class Set {
    Number w
    Number r
  }
  Session "1" *-- "many" Exercise
  Exercise "1" *-- "many" Set
```

A session's `id` is `date-key` (e.g. `2026-11-18-lowerA`; old-plan workouts use `old`). `w` is pounds (`null` or `0` is bodyweight), `r` is reps.
A saved entry the app can't read is copied to `<key>.unreadable` before anything could replace it, and the app says so.
Restoring never deletes anything: a workout from a backup only comes in if the phone doesn't have it (or, for the JSON backup, if the backup's copy was saved later).
