# Decision log

Each decision, the alternatives considered, the reason for the choice and its cost.

| | Decision | In one line |
|---|---|---|
| [D1](#d1-problem-who-to-call) | Problem | Decide who to call, not only describe customers |
| [D2](#d2-metric-profit-and-break-even) | Metric | Profit, with a break-even conversion of 27% |
| [D3](#d3-variables-recency-frequency-and-value) | Variables | Recency, frequency and value |
| [D4](#d4-algorithm-k-means) | Algorithm | K-means |
| [D5](#d5-number-of-groups-four) | Number of groups | Four |
| [D6](#d6-customers-with-identical-data-kept) | Identical customers | Kept, with a check |
| [D7](#d7-policy-past-campaign-first-segment-second) | Policy | Past campaign decides who; the segment decides the order |
| [D8](#d8-no-predictive-model) | Model | No predictive model |

## D1. Problem: who to call

**Alternatives:** describe the customer base; create segments only; decide who to call.

**Reason:** the campaign lost MU 3,046 because it called everyone. Choosing the list is a decision marketing controls, and the data shows its result in money.

**Cost:** the analysis is about one campaign. Other uses of the segments, such as reactivation, stay as ideas to test.

## D2. Metric: profit and break-even

**Alternatives:** conversion rate; number of sales; profit.

**Reason:** each call costs MU 3 and each sale brings MU 11, so a group pays for itself only above 27% (3 / 11). Number of sales would favor calling everyone. Conversion alone would favor a very small group.

**Cost:** the profit covers only the call and the sale. It does not include future purchases or customers annoyed by too many calls.

## D3. Variables: recency, frequency and value

**Alternatives:** all available variables; behavior, channels and discounts; only recency, frequency and value (RFM).

| With 4 groups | Silhouette | Stability |
|---|---|---|
| RFM | **0.40** | **0.99** |
| RFM, channels and discounts | 0.27 | 0.84 |

**Reason:** RFM gives better separated and more stable groups, and it is easy to explain. The campaign result and the past campaigns are left out, so the segments can be evaluated with information they have not seen. Spend is in log scale because a few customers would dominate the distance.

**Cost:** the groups do not show channel or discount habits directly. These are used to describe them.

## D4. Algorithm: K-means

**Alternatives:** fixed RFM scores; hierarchical clustering; K-means.

**Reason:** it is simple, fast and places new customers in a segment easily. With three variables on the same scale, there is no need for PCA, which would make the groups harder to explain.

**Cost:** K-means always creates groups, even when there are no natural borders. That is the case here: recency is spread evenly from 0 to 99 days. The segments are a practical division, which is why stability matters. For daily use, two simple limits reproduce 96% of them.

## D5. Number of groups: four

**Alternatives:** from 2 to 8.

| Criterion | Result |
|---|---|
| Elbow | Small gain after 4 |
| Silhouette | Best with 2 (0.45); 0.40 with 4 |
| Stability | 0.99 with 3 and 4; 0.86 with 5 |
| Interpretation | 4 groups are explained by two questions: how much, and how recently |
| Business use | 2 groups only separate high and low spend; 3 put all low-value customers together |

**Reason:** four is the largest number that is still stable, and each group can be explained in one sentence.

**Cost:** the silhouette is not the highest one.

## D6. Customers with identical data: kept

**Alternatives:** remove the 201 customers who have the same data as another one; keep them.

**Reason:** they have different IDs, each one was a paid call, and the totals of the case include them.

**Check:** without the copies, 99.8% of the customers stay in the same segment and calling past campaign buyers still gives a profit (MU 598).

## D7. Policy: past campaign first, segment second

**Alternatives:** choose by segment; by past campaign purchase; by both.

| Policy | Calls | Profit (MU) |
|---|---|---|
| Everyone | 2,240 | -3,046 |
| Best segment | 596 | -39 |
| **Past campaign purchase** | **463** | **+679** |
| Past campaign, without cooling low value | 424 | +697 |

**Reason:** using both criteria adds only MU 18 and depends on 39 customers, so the simple rule is enough. It makes a profit in two random halves of the data. The segment adds the order: recent customers are half of the calls and 93% of the profit.

**Cost:** the rule never calls customers without campaign history, so the company would stop learning about them. A small random group should always be included.

## D8. No predictive model

**Alternatives:** a model with the probability of purchase for each customer; a rule.

**Reason:** the question is about groups that marketing can understand and use. One yes/no variable already takes the campaign from loss to profit.

**Cost:** a model could find good customers without campaign history. It would be the next step if the company wants more volume.
