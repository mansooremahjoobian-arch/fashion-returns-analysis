# Fashion Retail & Returns Analytics

**Business question:** Which style performs best after customer returns, and what would a lower return rate change?

An exploratory SQL and Python case study using four **synthetic** fashion styles and a fictional sales period. It illustrates how a retail analyst can move from gross sales to a more decision-relevant measure without claiming real customer results.

## Results

| Style | Units sold | Return rate | Gross sales | Sales after returns |
|---|---:|---:|---:|---:|
| Linen day dress | 155 | 7.74% | €12,245 | €11,297 |
| Satin slip dress | 200 | 40.00% | €17,800 | €10,680 |
| Tailored blazer | 90 | 8.89% | €11,610 | €10,578 |
| Denim jacket | 105 | 17.14% | €9,975 | €8,265 |

The satin dress leads in gross sales but falls to second after returns. Its fictional refund exposure is €7,120. In a sensitivity scenario where its return rate falls from 40% to 30%, with price and sales volume unchanged, sales after returns rise by €1,780 to €12,460.

A merchandising team could investigate fit, size guidance and product imagery before buying more satin inventory. This dataset cannot identify actual return reasons or measure the effect of those interventions.

[**View interactive portfolio dashboard**](https://mansooremahjoobian-arch.github.io/projects/fashion.html)

## Reproduce the results

Python 3.9+ (standard library only; SQLite is included).

```bash
python analyze.py
python -m unittest discover -s tests -v
```

| Path | Purpose |
|---|---|
| [`data/styles.csv`](data/styles.csv) | Four fictional product rows |
| [`sql/analysis.sql`](sql/analysis.sql) | KPI, category and sensitivity views |
| `analyze.py` | Import into SQLite and export results |
| [`outputs/style_kpis.csv`](outputs/style_kpis.csv) | Product performance and rank changes |
| [`outputs/category_kpis.csv`](outputs/category_kpis.csv) | Category performance, weighted return rate |
| [`outputs/satin_sensitivity.csv`](outputs/satin_sensitivity.csv) | Hypothetical return-rate scenarios |
| `tests/` | Automated KPI validation |
| `examples/` | Original version of the fictional case |

## Method and limitations

- Return rate = returned units / sold units. Category rates are weighted by units sold, not averaged across styles.
- Gross sales = selling price × units sold. Refunds assume full repayment at the listed price. Sales after returns = gross sales − refunds.
- Hypothetical return-rate scenarios keep sales volume and price fixed. They are sensitivity calculations, not forecasts or realized results.
- The sample excludes discounts, taxes, costs, shipping, inventory, customer-level data and time. Sales after returns is not profit; the example cannot measure profitability or actual returns behavior.
