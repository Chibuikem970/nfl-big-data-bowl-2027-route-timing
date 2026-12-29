# The Speed Comes Back. The Yards Don’t.

**NFL Big Data Bowl 2027 · Open Track · Version 5**  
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

The sample requires a pass at or after three seconds. That condition is unknown at the forecast point. Use this for retrospective review. Both rookie classes informed development.

## Can the drills help on draft day?

Run `scouting_check(sample)` to compare forecasts of each rookie’s mean depth with no NFL measurements as predictors. The two tracking features summarize the go drill and the early stems of the go, comeback and dagger. Each player counts once. All four columns report mean absolute error in yards.

| Test year | Training / test receivers | Earlier rookie mean | Forty and split | Tracking | Combined |
|---|---:|---:|---:|---:|---:|
| 2024 | 21 / 20 | 1.152 | 1.196 | 1.544 | 1.611 |
| 2025 | 41 / 15 | 1.179 | 1.379 | 1.283 | 1.350 |

Adding drills to stopwatch times increased error by 0.415 yards in 2024 and reduced it by 0.030 in 2025. The 2025 paired bootstrap interval for the reduction spans zero (−0.101 to 0.165). The earlier rookie mean won both comparisons. These small, selected samples offer no reliable draft ranking signal for this target.

## Reproduce the analysis

**Kaggle** — Open the [public notebook](https://www.kaggle.com/code/chibuikemanele001/go-routes-from-combine-speed-to-nfl-depth), copy it into your account, accept the [competition rules](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/rules) if needed, and confirm the NFL competition input is attached. Select **Run All** on CPU.

**Local** — Use Python 3.10 in a separate working directory. Copy the notebook and requirements there. Download the [official competition data](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027/data) through your authorized account and extract the CSV files directly alongside the notebook. Keep data outside the repository.

```bash
python -m pip install -r requirements.txt
python -m jupyter lab Route_Timing.ipynb
```

Run all 20 code cells in order. The five PNG files are regenerated in the working directory. The notebook checks frame continuity, unique play keys, player separation between training and test sets, and the prediction cutoff.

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

## Credits and licensing

Data provided by the National Football League through the [NFL Big Data Bowl 2027](https://www.kaggle.com/competitions/nfl-big-data-bowl-2027). Competition data is excluded and remains subject to its own terms. The notebook code is licensed under [Apache 2.0](LICENSE). The [writeup](Writeup.md) is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). AI tools assisted with analysis, code, figures and writing.
