# The Speed Comes Back. The Yards Don’t.

*On NFL go routes, a Combine replay puts a price on a slow start. A 1.5-second forecast helps coaches decide where to rewind.*

## Same quarterback. Same target. Watch the other receiver.

On two first-and-10 plays, Caleb Williams took a shotgun snap, faced Cover 3 and threw short to DJ Moore after 3.4 seconds. I want to watch **Rome Odunze**, the receiver who got neither pass.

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

### Does it have to be his own drill?

For the group estimate, **no**. Using each receiver’s own trace yielded 1.415 yards. Giving everyone the average trace yielded 1.414. Across 10,000 random reassignments of the 49 traces, the middle 95% of replay gaps ran from 1.406 to 1.421 yards.

The timing pattern survived even when I removed player identity. For this comparison a staff can use a shared reference. A player's own trace still lets him review a rep he actually ran. These results give me no basis to award him a higher scouting grade for it.

Most receivers had one go attempt. I checked the next second of movement after yard two against the early portions of three Combine drills, the go, comeback and dagger. I weighted drills equally after averaging attempts within each type. The check covered 156 drill reps and 1,282 NFL routes for 47 receivers. Against tight looks, receivers fell at least one yard below their personal three-drill reference on 58% of routes versus 27% with room. Excluding the go drill gave 56% versus 26%. Other drills can test the pattern, though they cannot establish repeatability of the go itself.

### Would I use this on draft day?

I predicted each rookie’s mean three-second depth using only Combine results, training on earlier classes. Each receiver with complete data counted once, even with one route. I compared forty and ten-yard times with go depth two seconds past the crossing and first-second gain averaged across three drills.

**Mean absolute error in yards, lower is better**

| Rookie class | Earlier mean | Stopwatch | Drills | Both |
|---|---:|---:|---:|---:|
| 2024 (20 receivers) | 1.15 | 1.20 | 1.54 | 1.61 |
| 2025 (15 receivers) | 1.18 | 1.38 | 1.28 | 1.35 |

The earlier mean won twice. These small classes mix assignments and opportunities. I would leave this measure off the draft board.

## Watch beyond the release when the comparison calls for it

I matched routes without reuse within receiver, season, alignment position, coverage family and down group (first/second or third/fourth). Pairs had to be within 15 yards of distance to goal, five yards of distance to go and four yards of distance to the nearest sideline. I minimized the sum of differences scaled by those limits.

![Timing and remaining depth differences for groups and selected film pairs](parts.png)

Among 167 pairs for 35 receivers, the depth gap was 2.30 yards (1.63–2.97). The replay gap was 1.57, leaving 0.72 yards (0.22–1.25) beyond the timing comparison.

Cedric Tillman illustrates the second coaching question. He cleared yard two in 1.26 and 1.30 seconds on two third downs against zone. The replay gap was only 0.39 yards. The actual gap was 1.56. I would check his stem after yard two and ask how the third-and-11 and third-and-14 assignments differed.

*Film keys are 2023122404 / 3659 and 2023112607 / 3888. Run `cutups('Cedric Tillman')` in the notebook.*

Matching the exact coverage call instead of just man or zone left 64 pairs for 22 receivers. The depth gap remained 1.88 yards (0.84–2.89). Separation at the throw was less stable. The broad match gave −0.03 yards across 164 complete pairs, while the exact match gave +0.94. Restricting the latter to non-target pairs gave +0.70 with an interval spanning zero. The samples change, and targeting itself depends on the play. I would use this analysis for timing, not for grading who won the route.

## Where should a coach rewind?

Once the play is over, a tracking analyst can read the final depth directly. **Did this route already look short after 1.5 seconds, or did it fall behind later?**

Take two Elic Ayomanor go routes. At 1.5 seconds, depth differed by 0.17 yards and speed by 0.26 yards per second. But in Week 5 he was moving faster sideways than forward. The depth-and-speed baseline put both routes short of 12 yards at three seconds. A model using direction and field position put them on opposite sides of 12, correctly.

![Ayomanor on two routes, with the forecast point marked](sideline.png)

*Week 1 is 2025090708 / 105 and Week 5 is 2025100507 / 4536. Among five same-receiver pairs within 0.35 yards and 0.35 yd/s that straddled the predicted landmark, I chose the largest forecast contrast without selecting on outcomes. The coverages differ.*

I used linear regression for depth forecasts. To depth and speed I added forward and absolute lateral velocity over the previous 0.3 seconds and the rate of change in speed over half a second. The full model also used distance to the nearest sideline, its change since the snap, distance to goal at the snap capped at 40 yards and cushion.

I dropped the three-per-side rule for prediction. Each fit used prior seasons and excluded the tested receiver. I averaged absolute errors within player, then across players. I explored both rookie classes during development, then checked the model on returning players and seven receivers without a recorded Combine go.

![Three-second depth forecast errors across four tests](errors.png)

For 2025 rookies, training on 821 routes and testing on 177 cut error from 1.093 to 0.830 yards versus depth and speed. The reduction was 24%, with a paired difference of 0.26 yards (0.14–0.39). The motion model alone reached 0.886. Adding field context improved that by 0.056 yards, with an interval from −0.046 to 0.150. Direction carries much of the improvement. Individual drill measurements did not consistently improve the forecast.

## A Tuesday cut-up

Use 12 yards by three seconds as an illustrative landmark and substitute the timing of your concept.

1. **Read the actual depth first.** In the 2025 rookie sample, 41 routes fell short. Of those, 37 already looked short at 1.5 seconds. For the other four, I would look for the first change in path or tempo after the freeze. Run `review_week(rookies[2025], 5)` for film keys.
2. **If you are screening from early movement alone, test the real budget.** Ranking the whole season at once found 36 of 41 short routes in 44 clips. Resetting the budget each week to the nearest whole number to 25% of eligible routes, with a minimum of one, found 32 in the same 44 slots. Depth and speed found 28. The motion model also found 32. These are league-wide weekly pools, not a single team’s schedule.
3. **Pair the clips.** For an Odunze pattern, compare release times from isolated and stacked splits. For a Tillman pattern, keep the release and check the stem. Ask whether the receiver was meant to clear space before calling a route late.

### When the early read is wrong

Eight of 45 early flags still reached 12 yards. Both extremes came against Cover 4.

| Receiver | Depth at 1.5 s | Forecast at 3 s | Actual at 3 s |
|---|---:|---:|---:|
| Luther Burden | 5.56 | 14.99 | 11.58 |
| Jaylin Lane | 3.20 | 11.31 | 14.11 |

Burden cleared yard two 0.37 seconds earlier, yet Lane finished 2.53 yards deeper. Did the safety’s leverage or the route assignment call for a change of pace? Check the film.

Run `meeting_card(rookies[2025])` for all 12 reversals. Film keys are 2025101901 / 3219 and 2025092801 / 1387.

## Limits

Of 568 otherwise eligible 2025 rookie routes, 177 met the three-second requirement. At 1.5 seconds we cannot know whether the quarterback will hold the ball that long. This is retrospective film analysis. The timing split is also sensitive to alignment. Starting the replay at yards one, two and three produced gaps of 1.01, 1.41 and 1.72 yards. None establishes a causal share.

The intervals omit model selection and shared opponent effects. The next test should lock the model and intended landmarks before a new season, then compare the flags with independent coaching grades.

**Data and code.** The National Football League, NFL Big Data Bowl 2027, Kaggle. The companion notebook rebuilds the comparisons and figures. AI tools assisted with analysis, coding, visualization and writing.
