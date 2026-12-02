# Road to 3 Plates

My training app: today's lifts with recommended weights, set logging, rest timer, progress toward a 315 bench, food and supplements.

Open it on iPhone in Safari, tap Share, then Add to Home Screen. It opens full screen and works offline.
Logs are saved on the phone. Settings (gear) → Back up now keeps a copy; Restore takes that file or the CSV export. `backups/` has repo-side snapshots.

## Links
- Me: https://ekindeveci1907.github.io/road-to-3-plates/
- Ahmed: https://ekindeveci1907.github.io/Ahmed/ (repo `ahmed`; old link `3-plates` just points there)
- Shayan: https://ekindeveci1907.github.io/road-to-3-plates/shayan/ (folder `shayan/` in this repo)
- Pavle: https://ekindeveci1907.github.io/road-to-3-plates/pavle/ (folder `pavle/` in this repo)

## The plan (v5.14)
Mon Upper A, Wed Lower A, Thu Upper B, Fri Lower B: every muscle twice a week. Big compound lifts get 2–3 hard sets of 6–8; isolation work gets 2–3 sets.
Bench keeps 4–5 sets: Monday top set + 3 back-off sets + 1 wide-grip set; Thursday heavy set + 2 volume sets + 1 wide-grip set.
The wide-grip set is always the last bench set: lighter, 10–12 reps.

Bench grip (since Dec 2, v5.14): one finger-width wider per hand than the old grip (thumb tip at the edge of the knurling), about 1.5× shoulder width.
The first bench row of each bench day shows a drawing of the old and new hand position on the bar, with the set-up steps under it (`gripBlock`).
In my copy the bench restarted lighter on that grip: top/heavy set from 225 for 4–5 reps, back-off and volume sets from 205. Bench logs from before Dec 2 no longer set those targets (`CFG.grip`). Friends' copies only get the new grip cue, their numbers carry on.

Order rules: the day's big lift first, then push and pull take turns so nothing is already burnt out before its next hard lift,
then isolation, with biceps and triceps alternating at the end.

- Mon Upper A: bench (top, back-off, wide) → barbell row → cable fly (2 sets) → pull-ups → DB lateral raise → reverse pec deck → EZ-bar curl → overhead rope extension → Bayesian cable curl → tricep pushdown
- Wed Lower A: squat (top, back-off) → barbell Romanian deadlift (straps) → leg extension → seated leg curl → hip abductor → seated calf raise → decline sit-up (plate behind head) → cable crunch
- Thu Upper B: bench (heavy, volume, wide) → lat pulldown → incline DB press → close-grip cable row → weighted dips → low-to-high cable fly → DB lateral raise → rope face pull → incline DB curl → EZ-bar incline skull crusher → African curl
- Fri Lower B: DB shoulder press (first, fresh) → cable archer pull → barbell lunge → hip thrust → leg extension → seated leg curl → hip adductor → seated calf raise → DB shrug → back extension → decline sit-up (plate behind head) → cable crunch

Friday's cable archer pull (since Dec 2, v5.13) is right after the shoulder press: one arm at a time, rear delts, 2 sets of 12–15, log one handle.
Side delts get the dumbbell lateral raise on Mon and Thu. Friday's cable lateral raise was taken out on Nov 30 (v5.12); it's still a swap for the dumbbell one.

## How targets work
- Every exercise: the heaviest weight from the last time you did it (any day) + 5 lbs, once a week.
- Small shoulder and arm lifts (lateral raises, rear delts, curls, triceps) and the decline sit-up: same weight until every set at that weight hits the top of the rep range, then + 5 lbs. On a 35 lb dumbbell, 5 lbs is a 14% jump, so it's earned with reps first. Already did it earlier this week → same weight. Sets of 2 reps or fewer don't count. No deload week (taken out Nov 23).
- Bench: Monday's top set and Thursday's heavy set are one chain, each 5 lbs more than the last heavy bench (210 Thu → 215 Mon → 220 Thu). Back-off sets, Thursday volume sets and the wide-grip set each follow their own last weight, +5 a week (first wide-grip set: about 75% of the top set). The 11-week table in `BENCH_TOP` is only the starting line; Settings → Your numbers resets it from a new 5-rep max. After week 11 nothing stops: the top bar keeps counting (Week 12, 13, ...) and the top-set list on Progress keeps rolling (last 8 weeks, this week, next 2).
- Bodyweight-only (pull-ups): add 5 lbs once every set reaches the top of the rep range.
- "Last time" shows the most recent time you did that exercise, any day. A skipped day (only 0 × 0 sets or just a note) doesn't count. Bench rows show every bench set from that day.
- The Bayesian cable curl (Monday) keeps its code name `Behind-the-body cable curl`.
- Thursday's African curl (since Nov 26, in place of the Bayesian curl) starts its own history: the Bayesian numbers are one cable handle, the African curl is one dumbbell. The Bayesian curl is still a swap.
- Friday's barbell lunge (since Nov 26, in place of the Bulgarian split squat) starts its own history: the split squat was logged as one dumbbell, the lunge is the whole bar. The split squat is still a swap.
- Wednesday's RDL is the barbell one (`Romanian deadlift`) and carries on from those logs. The dumbbell RDL is still a swap option with its own history, because barbell numbers are the whole bar, not one dumbbell.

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
- Progress: weight-gain pace from weekly weigh-in averages, and a 315 countdown from the heavy-bench chain.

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
