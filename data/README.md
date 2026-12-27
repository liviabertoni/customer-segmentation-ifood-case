# Data

The file is not stored in the repository. The first notebook downloads it to `data/customers.csv`.

## Source

[iFood data](https://github.com/nailson/ifood-data-business-analyst-test)

2,240 customers of a food retailer, chosen at random and called in a pilot campaign.

## Variables used

| Variable | Original | Meaning |
|---|---|---|
| `recency` | `Recency` | Days since the last purchase |
| `purchases` | `NumWebPurchases`, `NumCatalogPurchases`, `NumStorePurchases` | Purchases in the three channels |
| `spend` | `MntWines`, `MntFruits`, `MntMeatProducts`, `MntFishProducts`, `MntSweetProducts` | Total spend in the last two years |
| `discount_purchases` | `NumDealsPurchases` | Purchases made with a discount |
| `income` | `Income` | Yearly household income |
| `has_children` | `Kidhome`, `Teenhome` | 1 if there are children or teenagers at home |
| `bought_before` | `AcceptedCmp1` to `AcceptedCmp5` | 1 if the customer bought in any of the five past campaigns |
| `bought` | `Response` | 1 if the customer bought in the pilot campaign |

`MntGoldProds` is not added to the spend. The case describes gold products as a division of the five categories, so adding it would count the same sales twice.

**Campaign values:** `Z_CostContact` (3 per call) and `Z_Revenue` (11 per sale), in monetary units (MU).
