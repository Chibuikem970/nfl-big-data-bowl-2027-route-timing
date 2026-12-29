# The Speed Comes Back. The Yards Don’t.

*On NFL go routes, a Combine replay puts a price on a slow start. A 1.5-second forecast helps coaches decide where to rewind.*

## Same quarterback. Same target. Watch the other receiver.

A receiver can recover his speed and still be four yards behind. To decide where to rewind, time the first two yards, then check which way he is moving.

On two first-and-10 plays, Caleb Williams took a shotgun snap, faced Cover 3 and threw short to DJ Moore after 3.4 seconds. Watch **Rome Odunze**. Neither pass went his way.

Freeze both plays at three seconds. On the first, Odunze is running 8.31 yards per second and has gained 16.62 yards downfield. On the second, he is moving slightly faster at 8.48. He has gained only 12.49 yards.

Where would you look for those missing **4.13 yards**?

![Two Odunze routes and the same Combine trace aligned at two yards](split.png)

Start at his release. With 9.10 yards between him and his primary defender at the snap, Odunze reached yard two in 0.97 seconds. With 2.07 yards of cushion he needed 1.37 seconds. To translate those four tenths into yards, I replayed Odunze’s own Combine go route from the instant he cleared yard two on each NFL snap.

The two replays ended 3.75 yards apart. That sends me back to the first steps. The formation changed from 2×2 to 3×1, so I would check his assignment before asking him to release differently.

*Film keys (game / play) are 2024100601 / 3545 and 2024112800 / 2191. I selected this pair after reviewing the data to illustrate the calculation. The sample below estimates the size of the pattern.*

## Give the drill an NFL clock

I used the 10 Hz GO_ROUTE_RIGHT drill. Depth is progress along the field from the receiver’s own start. I flipped leftward NFL plays so the sign means the same thing.

There is no NFL snap in the Combine drill. I aligned each trace to its first two-yard crossing, interpolating between frames and averaging repeated drills after alignment. Subtract the NFL crossing time from three seconds. Advance that far from yard two on the Combine trace. Read the resulting depth, including the first two yards.

This gives two numbers for a film comparison. The **replay gap** is how much the earlier crossing buys at drill pace. The **remainder** is the actual gap minus that replay gap. If the remainder is large, check the path and tempo after the release.

## How much of the pattern survives?

I started with 5,217 non-nullified regular-season go routes from 2023–25 with no motion at the snap, recorded cushion and a matching Combine go drill. Requiring tracking through three seconds and a recorded pass at or beyond that point left 1,540. Requiring at least 20 yards from the receiver to the goal line left 1,456.

I compared tight cushion (under four yards) with more room (at least four). A close alignment doesn’t establish contact. Requiring three routes in each group left **1,389 routes by 49 receivers**. Each player contributed one difference between his two averages. I resampled receivers 10,000 times for 95% percentile intervals, keeping their recorded drills fixed.

![Differences in speed and depth in the same 1,389 routes](window.png)

At three seconds, receivers averaged 7.82 yards per second in both looks. They had gained 14.68 yards with room and 13.04 against tight alignment. The **1.64-yard gap** (1.28–1.99) went the same way for 43 of 49 receivers. Speed includes lateral movement. Depth counts progress downfield.

With room they cleared yard two 0.15 seconds earlier on average. The replay gap was 1.41 yards (1.18–1.65). The remainder was 0.22 yards (−0.03 to 0.47). The replay ran ahead of actual NFL depth in both groups, so I use the difference between replays to choose what to inspect.

### What about quicker throws?

The gap was already visible on passes thrown between 1.5 and just under three seconds. I rebuilt the comparison at each freeze, requiring three routes per look. Each row uses its own receivers.

| Freeze and throw window | Routes | Receivers | Extra yards with room (95% interval) |
|---|---:|---:|---:|
| 1.5 s, throw before 3 s | 2,701 | 57 | 1.09 (0.99–1.19) |
| 1.5 s, all throws at or after freeze | 4,173 | 61 | 1.06 (0.97–1.14) |
| 3 s, all throws at or after freeze | 1,389 | 49 | 1.64 (1.28–1.99) |

The first row is a subset of the second.

### Is an extra yard worth points?

Across 4,075 plays in 668 games, I averaged eligible receivers’ depth at 1.5 seconds within each play. Adjusting for receiver mix, coverage, offense and game situation, an extra yard corresponded to +0.034 expected points added (−0.026 to +0.093) and +0.078 percentage points of offensive win probability (−0.078 to +0.234). Both game-clustered intervals include zero. Use the gap to choose film. There is no demonstrated scoring benefit.

### Does it have to be his own drill?

For the group estimate, **no**. Using each receiver’s own trace yielded 1.415 yards. Giving everyone the average trace yielded 1.414. Across 10,000 random reassignments of the 49 traces, the middle 95% of replay gaps ran from 1.406 to 1.421 yards.

Most receivers had one go attempt. I averaged first-second gains after yard two across go, comeback and dagger drills, weighting drill types equally. Across 156 drill reps and 1,282 NFL routes for 47 receivers, players fell at least one yard below that personal reference on 58% of tight looks versus 27% with room. Omitting the go gave 56% versus 26%.

### Would I use this on draft day?

I predicted rookie mean three-second depth from earlier rookie classes. Each receiver with complete data counted once. The stopwatch model used forty and ten-yard times. The drill model used go depth two seconds after crossing yard two and average first-second gain across the three drills.

| Rookie class | Earlier mean | Stopwatch | Drills | Both |
|---|---:|---:|---:|---:|
| 2024 (20 receivers) | 1.15 | 1.20 | 1.54 | 1.61 |
| 2025 (15 receivers) | 1.18 | 1.38 | 1.28 | 1.35 |

The earlier mean had the lowest mean absolute error in yards both years. Leave depth off the draft board. I also tested rookie speed at two seconds. Adding Combine go velocity to stopwatch times increased error in both classes.

## When to watch beyond the release

I matched routes without reuse within receiver, season, alignment position, coverage family and down group (first/second or third/fourth). Pairs had to be within 15 yards of distance to goal, five yards of distance to go and four yards of distance to the nearest sideline. I minimized the sum of differences scaled by those limits.

![Timing and remaining depth differences for groups and selected film pairs](parts.png)

Among 167 pairs for 35 receivers, the depth gap was 2.30 yards (1.63–2.97). The replay gap was 1.57, leaving 0.72 yards (0.22–1.25) beyond the timing comparison.

Cedric Tillman illustrates the second coaching question. He cleared yard two in 1.26 and 1.30 seconds on two third downs against zone. The replay gap was only 0.39 yards. The actual gap was 1.56. I would check his stem after yard two and ask how the third-and-11 and third-and-14 assignments differed.

*Film keys are 2023122404 / 3659 and 2023112607 / 3888. Run `cutups('Cedric Tillman')` in the notebook.*

Matching exact coverage calls left 64 pairs for 22 receivers. The depth gap remained 1.88 yards (0.84–2.89). Separation at the throw varied from −0.03 yards in the broad match to +0.94 in the exact match. Restricting the latter to non-target pairs gave +0.70 with an interval spanning zero. Use timing to direct film review, not to grade who won the route.

## Where should a coach rewind?

Once the play is over, a tracking analyst can read the final depth directly. **Did this route already look short after 1.5 seconds, or did it fall behind later?**

Take two Elic Ayomanor go routes. At 1.5 seconds, depth differed by 0.17 yards and speed by 0.26 yards per second. But in Week 5 he was moving faster sideways than forward. The depth-and-speed baseline put both routes short of 12 yards at three seconds. A model using direction and field position put them on opposite sides of 12, correctly.

![Ayomanor on two routes, with the forecast point marked](sideline.png)

*Week 1 is 2025090708 / 105 and Week 5 is 2025100507 / 4536. Among five same-receiver pairs within 0.35 yards and 0.35 yd/s that straddled the predicted landmark, I chose the largest forecast contrast without selecting on outcomes. The coverages differ.*

I added forward and absolute lateral velocity over 0.3 seconds and speed change over half a second to a depth-and-speed regression. The full model adds sideline distance and its change, goal distance capped at 40 yards and cushion.

I dropped the three-per-side rule, fit earlier seasons excluding tested receivers and averaged absolute errors within receiver, then across receivers. Both rookie classes informed development. I also tested returning players and seven receivers without Combine go data.

![Three-second depth forecast errors across four tests](errors.png)

Trained on 821 routes, the model cut error from 1.093 to 0.830 yards on 177 rookie routes in 2025. The reduction was 24%, with a paired difference of 0.26 yards (0.14–0.39). The motion model alone reached 0.886. Adding field context improved that by 0.056 yards, with an interval from −0.046 to 0.150. Direction carries much of the improvement. Individual drill measurements did not consistently improve the forecast.

## A Tuesday cut-up

1. **Set the landmark.** Substitute your concept’s timing for 12 yards at three seconds. Of 41 short routes by 2025 rookies, 37 already looked short at 1.5 seconds. For the other four, watch what changed after the freeze.
2. **Pair the clips.** Compare releases from isolated and stacked splits for Odunze. Check the stem for Tillman. Was the receiver assigned to clear space?

### One clip per offense

For 2025 rookies and returning receivers, I picked the lowest forecast per offense per game, requiring two or more eligible routes. Of 163 groups across 140 games, 97 had a route short of 12 yards. The full model found **91 of 97**, motion alone 91, depth and speed 83, early depth alone 81.

The full model gained 4.9 percentage points over depth and speed across all 163 choices (95% game bootstrap interval 1.2–8.8). At 14 yards both found 123. Set the landmark from the playbook before screening.

### When the early read is wrong

![Of 45 early flags, 37 finished short and eight recovered. Four of 132 unflagged routes finished short.](landmark.png)

The biggest surprise in each direction came against Cover 4.

| Receiver | Depth at 1.5 s | Forecast at 3 s | Actual at 3 s |
|---|---:|---:|---:|
| Luther Burden | 5.56 | 14.99 | 11.58 |
| Jaylin Lane | 3.20 | 11.31 | 14.11 |

Burden cleared yard two 0.37 seconds earlier, yet Lane finished 2.53 yards deeper. Did the safety’s leverage or the route assignment call for a change of pace? Check the film.

Run `meeting_card(rookies[2025])` for all 12 disagreements. Film keys are 2025101901 / 3219 and 2025092801 / 1387.

## Limits and an independent test

Only 177 of 568 otherwise eligible 2025 rookie routes met the three-second requirement. Use the forecast retrospectively. Moving the replay start from yard one to two to three changed the gap from 1.01 to 1.41 to 1.72 yards. Intervals omit model selection and shared opponents.

No coaches have graded these clips. The notebook hides predictions for 30 randomly selected receiver routes. Two coaches can independently call the landmark at the freeze, then review the full play and label release, stem, assignment or unclear. Lock both sheets before checking agreement.

**Data and code.** The National Football League, NFL Big Data Bowl 2027, Kaggle. The companion notebook rebuilds the comparisons and figures. AI tools assisted with analysis, coding, visualization and writing.
