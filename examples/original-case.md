# Fashion Returns Analysis

**Business question:** Which style looks strongest after customer returns? This SQLite case study uses four fictional products and one synthetic sales period.

## Results

| Style | Units sold | Units returned | Return rate | Gross sales | Sales after returns |
|---|---:|---:|---:|---:|---:|
| Linen day dress | 155 | 12 | 7.7% | €12,245 | €11,297 |
| Satin slip dress | 200 | 80 | 40.0% | €17,800 | €10,680 |
| Tailored blazer | 90 | 8 | 8.9% | €11,610 | €10,578 |
| Denim jacket | 105 | 18 | 17.1% | €9,975 | €8,265 |

The satin dress led gross sales, but the linen dress ranked first after returns. A merchandising team could investigate the satin dress’s fit, size guidance and product imagery before buying more inventory. The return rate alone does not tell us what caused the returns.

## Reproduce the analysis

Run the query in SQLite. Sales after returns assumes each returned unit was fully refunded at its listed price. The sample excludes discounts, taxes, shipping and cost of goods, so the results measure sales rather than profit.

```sql
WITH styles(style, category, price_eur, units_sold, units_returned) AS (
  VALUES
    ('Satin slip dress', 'Dresses',  89, 200, 80),
    ('Linen day dress',  'Dresses',  79, 155, 12),
    ('Tailored blazer',  'Outerwear', 129, 90, 8),
    ('Denim jacket',     'Outerwear',  95, 105, 18)
)
SELECT style, category, units_sold, units_returned,
  ROUND(100.0 * units_returned / NULLIF(units_sold, 0), 1) AS return_rate_pct,
  price_eur * units_sold AS gross_sales_eur,
  price_eur * (units_sold - units_returned) AS net_sales_eur,
  DENSE_RANK() OVER (ORDER BY price_eur * units_sold DESC) AS gross_rank,
  DENSE_RANK() OVER (
    ORDER BY price_eur * (units_sold - units_returned) DESC
  ) AS net_rank
FROM styles
ORDER BY net_rank, style;
```
