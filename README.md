# Customer Segmentation: who should the next campaign call?

A food retailer called 2,240 customers to offer a new product and lost money. This project finds out why, segments the customers by behavior and shows **who is worth calling next time**.

![Campaign profit by contact policy](images/policy_profit.png)

## Results

- **The problem:** the company called everyone. Only 15% bought, and it needed 27% to pay for the calls.
- **The solution:** call only customers who bought in a past campaign. 41% of them buy again.
- **The impact:** an estimated profit of **MU 679** instead of a loss of MU 3,046, with 79% fewer calls.

## Customer segments

![Customer segments](images/segments.png)

Four groups, created with K-means from the last purchase, the number of purchases and the total spend. The number of groups was chosen by elbow, silhouette, stability and business use.

The segments alone do not make the campaign profitable, but they show **who to call first**: recent customers are half of the selected calls and 93% of the profit. They also show where to act next: "cooling, high value" customers bring 49% of the sales and have not bought for about 70 days.

## Notebooks

1. [Campaign diagnosis](notebooks/01_campaign_diagnosis.ipynb): why the campaign lost money (SQL)
2. [Customer segmentation](notebooks/02_customer_segmentation.ipynb): which groups exist
3. [Campaign impact](notebooks/03_campaign_impact.ipynb): who to call and how much it is worth

The reasons behind each choice are in the [decision log](decisions.md).

## How to run

Install the packages with `pip install -r requirements.txt` (Python 3.13) and open the notebooks in order. The data is downloaded automatically.

## About the data

[iFood data](https://github.com/nailson/ifood-data-business-analyst-test), with values in monetary units (MU). The profit is an estimate from this same campaign, which had no control group.
