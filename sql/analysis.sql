CREATE VIEW style_kpis AS
WITH metrics AS (
  SELECT style, category, price_eur, units_sold, units_returned,
         ROUND(100.0 * units_returned / NULLIF(units_sold, 0), 2) AS return_rate_pct,
         price_eur * units_sold AS gross_sales_eur,
         price_eur * (units_sold - units_returned) AS sales_after_returns_eur,
         price_eur * units_returned AS refunds_eur
  FROM styles
)
SELECT *, DENSE_RANK() OVER (ORDER BY gross_sales_eur DESC) AS gross_rank,
          DENSE_RANK() OVER (ORDER BY sales_after_returns_eur DESC) AS after_returns_rank
FROM metrics;

CREATE VIEW category_kpis AS
SELECT category, SUM(units_sold) AS units_sold, SUM(units_returned) AS units_returned,
       ROUND(100.0 * SUM(units_returned)/SUM(units_sold),2) AS return_rate_pct,
       SUM(gross_sales_eur) AS gross_sales_eur,
       SUM(refunds_eur) AS refunds_eur,
       SUM(sales_after_returns_eur) AS sales_after_returns_eur
FROM style_kpis GROUP BY category;

CREATE VIEW satin_sensitivity AS
WITH targets(target_rate_pct) AS (VALUES (40), (35), (30), (25), (20)),
     scenarios AS (
       SELECT target_rate_pct, CAST(ROUND(s.units_sold*target_rate_pct/100.0) AS INTEGER) AS returned_units,
              s.units_sold, s.price_eur, s.units_returned
       FROM styles s CROSS JOIN targets WHERE style='Satin slip dress'
     )
SELECT target_rate_pct, returned_units,
       units_returned-returned_units AS fewer_returned_units,
       (units_sold-returned_units)*price_eur AS sales_after_returns_eur,
       (units_returned-returned_units)*price_eur AS additional_sales_after_returns_eur
FROM scenarios;
