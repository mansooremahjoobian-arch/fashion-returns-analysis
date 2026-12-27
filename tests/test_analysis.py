import unittest
from analyze import load_database

class ReturnsTest(unittest.TestCase):
    def test_ranking_and_refunds(self):
        with load_database() as db:
            linen = db.execute("SELECT * FROM style_kpis WHERE style='Linen day dress'").fetchone()
            satin = db.execute("SELECT * FROM style_kpis WHERE style='Satin slip dress'").fetchone()
            self.assertEqual(linen["after_returns_rank"], 1)
            self.assertEqual(satin["gross_rank"], 1)
            self.assertEqual(satin["after_returns_rank"], 2)
            self.assertEqual(satin["refunds_eur"], 7120)
            self.assertEqual(satin["sales_after_returns_eur"], 10680)
            scenario = db.execute("SELECT * FROM satin_sensitivity WHERE target_rate_pct=30").fetchone()
            self.assertEqual(scenario["additional_sales_after_returns_eur"],1780)
            self.assertEqual(scenario["sales_after_returns_eur"],12460)

if __name__ == "__main__":
    unittest.main()
