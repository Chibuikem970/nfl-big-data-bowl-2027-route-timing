# The Speed Comes Back. The Yards Don’t.

**NFL Big Data Bowl 2027 · Open Track · Version 8**  
Chibuikem Anele

[Competition entry](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/writeups/the-speed-comes-back-the-yards-dont) · [Run on Kaggle](https://www.kaggle.com/code/chibuikemanele001/go-routes-from-combine-speed-to-nfl-depth) · [Read the analysis](Writeup.md) · [Open the notebook](Route_Timing.ipynb)

A receiver can be running just as fast as usual and still be four yards behind. Where should a coach rewind the play?

On two first-and-10 snaps against Cover 3, Chicago threw to DJ Moore after 3.4 seconds. Watch Rome Odunze instead. Three seconds after the snap, he was moving slightly faster on the tighter look but had gained **4.13 fewer yards**. Starting his Combine go route at each NFL two-yard crossing reproduces 3.75 yards of that difference.

![Two Odunze routes and their Combine replays at the same two-yard landmark](split.png)

## What the tracking shows

The primary analysis pairs each receiver with himself across defensive cushions of less than four yards and at least four yards. It covers 1,389 routes by 49 receivers in the 2023–2025 regular seasons. Each receiver gets equal weight.

| Measure at three seconds | More room | Tight cushion |
|---|---:|---:|
| Speed | 7.82 yd/s | 7.82 yd/s |
| Downfield gain | 14.68 yd | 13.04 yd |

The mean depth difference was **1.64 yards** (95% receiver bootstrap interval 1.28–1.99). Matching exact coverage calls left 64 pairs and a 1.88-yard difference. Separation at the throw varied across matching methods. These results describe timing and cannot establish that a coverage change caused a route outcome.

## What changes the forecast?

The model uses only measurements available through 1.5 seconds to forecast depth at three seconds on qualifying plays. It adds direction, change in speed, sideline geometry, field position and cushion to a depth-and-speed regression. Each model trains on earlier seasons and excludes the evaluated player.

![Forecast errors for rookie, returning and missing-drill groups](errors.png)

For 2025 rookies, receiver-weighted mean absolute error fell from 1.093 to 0.830 yards. Most of the improvement came from measuring movement direction. The replay gap was 1.415 yards with individual traces and 1.414 with a shared trace. Reassigning the traces 10,000 times placed the middle 95% between 1.406 and 1.421 yards. Individual replay is a film-room reference, with no demonstrated advantage for ranking prospects.

The three-second forecast requires a pass at or after three seconds. That condition is unknown at the forecast point. Use this for retrospective review. Both rookie classes informed development.

## Can the drills help on draft day?

Run `scouting_check(sample)` to compare forecasts of each rookie’s mean depth with no NFL measurements as predictors. The two tracking features summarize the go drill and the early stems of the go, comeback and dagger. Each player counts once. All four columns report mean absolute error in yards.

| Test year | Training / test receivers | Earlier rookie mean | Forty and split | Tracking | Combined |
|---|---:|---:|---:|---:|---:|
| 2024 | 21 / 20 | 1.152 | 1.196 | 1.544 | 1.611 |
| 2025 | 41 / 15 | 1.179 | 1.379 | 1.283 | 1.350 |

Adding drills to stopwatch times increased error by 0.415 yards in 2024 and reduced it by 0.030 in 2025. The 2025 paired bootstrap interval for the reduction spans zero (−0.101 to 0.165). The earlier rookie mean won both comparisons. These small, selected samples offer no reliable draft ranking signal for this target.

A second target was rookie mean speed at two seconds. Adding go velocity to stopwatch times raised mean absolute error from 0.284 to 0.321 yd/s in 2024 (23 rookies) and from 0.285 to 0.316 in 2025 (17 rookies). Both paired intervals for improvement include zero.

## Earlier throws and offensive outcomes

The timing gap also appears on quicker passes. Each row independently requires three routes under each cushion condition per receiver. The shorter throw window is a subset of the first row.

| Freeze | Pass release | Routes | Receivers | Depth gap, yards (95% interval) |
|---|---|---:|---:|---:|
| 1.5 s | ≥1.5 s | 4,173 | 61 | 1.06 (0.97–1.14) |
| 1.5 s | 1.5 to <3 s | 2,701 | 57 | 1.09 (0.99–1.19) |
| 2 s | ≥2 s | 3,719 | 59 | 1.55 (1.40–1.69) |
| 2.5 s | ≥2.5 s | 2,541 | 55 | 1.75 (1.54–1.96) |
| 3 s | ≥3 s | 1,389 | 49 | 1.64 (1.28–1.99) |

These changing samples do not describe a single trajectory. Passes before 1.5 seconds are outside the test.

| Sample | Plays | EPA per extra yard (95% interval) | Win probability points per yard (95% interval) |
|---|---:|---:|---:|
| All eligible | 4,075 | +0.034 (−0.026 to +0.093) | +0.078 (−0.078 to +0.234) |
| Release before 3 s | 2,663 | +0.028 (−0.038 to +0.093) | +0.0004 (−0.184 to +0.185) |
| 2025 | 1,711 | +0.015 (−0.068 to +0.098) | +0.010 (−0.240 to +0.260) |

None of the intervals excludes zero. The last two rows overlap the overall sample.

For the outcome analysis, each play counts once. Average eligible receivers’ depth at 1.5 seconds within play. Regress expected points added (EPA) and offensive win probability change in percentage points on that depth. Adjust for down, distance, sideline, runway, cushion, pre-snap expected points, coverage, offense, season, receiver count and receiver mix. Intervals cluster by game. Players recur across games and quarterback decisions affect which routes are observed. A change in timing cannot be assigned a causal point value from these data.

## Reproduce the analysis

**Kaggle** — Open the [public notebook](https://www.kaggle.com/code/chibuikemanele001/go-routes-from-combine-speed-to-nfl-depth), copy it into your account, accept the [competition rules](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/rules) if needed, and confirm the NFL competition input is attached. Select **Run All** on CPU.

**Local** — Use Python 3.10 in a separate working directory. Copy the notebook and requirements there. Download the [official competition data](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data) through your authorized account and extract the CSV files directly alongside the notebook. Keep data outside the repository.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab Route_Timing.ipynb
```

Run all 26 code cells in order. The notebook regenerates six PNG figures. To rebuild the seventh, place `choice_plot.py` beside the notebook and run `from choice_plot import render` followed by `render(mixed25)` after the final cell. The notebook checks frame continuity, unique play keys, player separation between training and test sets, and the prediction cutoff.

## Use the film tools

After running the notebook, try these calls in a new cell.

```python
cutups("Cedric Tillman")
film_queue(rookies[2025], limit=5, week=5)
review_week(rookies[2025], 5)
meeting_card(rookies[2025], landmark=12, week=5)
```

Use `review_week` for actual short routes. Use `meeting_card` to find disagreements in both directions, sorted by absolute forecast error. Positive errors mean the receiver got deeper than forecast. Omit `week` to see the season. Both functions return play identifiers and metrics. Video is not included. The 12-yard landmark is an example for reviewing a route’s timing. A coaching staff should use its intended landmark and account for the receiver’s assignment.

In 2025, 37 of 45 flagged rookie routes finished short and four of 132 unflagged routes also finished short. For a meeting, start with the largest disagreement on each side. Look up Luther Burden in Week 7 (2025101901 / 3219) and Jaylin Lane in Week 4 (2025092801 / 1387). Both faced Cover 4. Check their assignments before grading the release.

![Forecast versus actual outcomes on 177 rookie routes. Four unexpected misses and eight recoveries.](landmark.png)

## One clip per offense per game

Among 635 qualifying routes by 2025 rookies and returning receivers, 117 offense-game groups offered a single route. The remaining 518 routes created 163 choices across 140 games. Pick one receiver per group using the lowest predicted depth. How often does the selected receiver finish short?

| Landmark | Groups with a miss | Random expectation | Early depth | Depth and speed | Motion | Full model |
|---|---:|---:|---:|---:|---:|---:|
| 10 yards | 39 | 15.4 | 32 | 34 | 35 | 36 |
| 12 yards | 97 | 41.2 | 81 | 83 | 91 | 91 |
| 14 yards | 126 | 75.6 | 117 | 123 | 124 | 123 |

At 12 yards, 91 of 163 selected routes were short (55.8%). Out of the 97 groups where finding a short route was possible, the model found one in 91 (93.8%). The first rate measures yield per clip. The second measures opportunities captured. The random column sums each group’s fraction of short routes.

The full model’s gain over depth and speed was 4.9 percentage points across all choices (95% game bootstrap interval 1.2–8.8). At 10 yards the gain was 1.2 points (0.0–3.1). At 14 yards it was zero. This exploratory comparison reuses the 2025 forecasts and holds them fixed across 10,000 game resamples. The motion-only screen matched the full model at 12 yards.

Run `team_screen(team_pool, method="Context", landmark=12)` after the last analysis cell. Filter the result on `possession_team` and `week` for a meeting. Each clip follows one receiver. The same snap can supply two candidates. Ties go to the lower play ID, then player ID. The landmark changes the grade, never the ranking.

## When did the ranking matter?

![Six automatic hits, 66 groups without a short route and 91 with both outcomes. The full model selected 85 short routes in those 91 groups.](choices.png)

Rank before examining outcomes. Then split offense-game groups by whether every route, no route or some routes fell short of 12 yards. Only the last group lets the choice change the result. These groups are identifiable after the play and cannot be used to filter the queue in advance.

| Screen | All short | None short | Mixed | Depth and speed hits in mixed groups | Motion hits | Full hits | Full wins / losses / ties vs depth and speed |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2024, trained on 2023 | 1 | 65 | 51 | 45 | 45 | 46 | 1 / 0 / 50 |
| 2025 | 6 | 66 | 91 | 77 | 85 | 85 | 9 / 1 / 81 |
| 2025, non-target routes only | 6 | 65 | 72 | 59 | 65 | 66 | 7 / 0 / 65 |
| 2025, at least two snaps | 6 | 64 | 91 | 77 | 85 | 85 | 9 / 1 / 81 |

The 2025 total of 91 successful picks combines six automatic hits and 85 hits where the choice mattered. The 2024 test excludes each evaluated receiver from training. The improvement was just one pick that year. Treat the magnitude as uncertain. These checks reuse seasons explored during development. The subsets overlap.

## Test the calculations without competition data

Run `python test_review.py` in the repository root after installing the dependencies. The synthetic fixture has 575 receiver records on 500 plays and known effects. It checks notebook syntax, play counting, EPA slope, home and away win probability signs, percentage point conversion, reviewer disagreement and rejection of blank grades, tied rankings, opponent separation, singleton exclusion and outcome independence. The notebook itself requires the official input.

## Independent film review protocol

No coach grades have been collected. Before showing forecasts, choose the concept and landmark. Use the same 30 randomized clips for both reviewers. Keep all exported sheets and film private.

```python
sheet = blind_sheet(rookies[2025], limit=30, seed=2027)
sheet.to_csv("clips.csv", index=False)
```

1. Give each coach a separate copy. Freeze at 1.5 seconds. Enter 1 for an expected miss or 0 for an expected hit in `expected_short`.
2. Watch the remainder. Enter `release`, `stem`, `assignment` or `unclear` in `review_phase` and record the reason in `notes`. Do not discuss grades until both sheets are locked.
3. Run the comparison below. Keep disagreements visible. The coaches may agree on an early read and disagree on why it happened. Agreement alone cannot establish that changing a release improves scoring.

```python
grade_review(pd.read_csv("first.csv"), pd.read_csv("second.csv"), rookies[2025], landmark=12)
```

## Credits and licensing

Data provided by the National Football League through the [NFL Big Data Bowl 2027](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027). Competition data is excluded and remains subject to its own terms. The notebook code is licensed under [Apache 2.0](LICENSE). The [writeup](Writeup.md) is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). AI tools assisted with analysis, code, figures and writing.
