import tempfile
import unittest
from pathlib import Path

from tools.client_pipeline import add_lead, calculate_quote, load_db, update_lead


class ClientPipelineTests(unittest.TestCase):
    def test_lead_lifecycle_persists_locally(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "private" / "leads.json"
            lead = add_lead(path, "Studio Exemplo", "Vídeo vertical", "Instagram",
                            notes="Pediu orçamento")
            updated = update_lead(path, lead["id"], status="proposal")
            saved = load_db(path)["leads"][0]
            self.assertEqual(updated["status"], "proposal")
            self.assertEqual(saved["business"], "Studio Exemplo")
            self.assertEqual(saved["status"], "proposal")

    def test_unknown_lead_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                update_lead(Path(directory) / "db.json", "missing", status="won")

    def test_quote_includes_contingency_and_fees(self):
        result = calculate_quote(hours=4, hourly_rate=50, direct_costs=20,
                                 fee_percent=10, contingency_percent=10)
        self.assertEqual(result["labor"], 200)
        self.assertEqual(result["contingency"], 22)
        self.assertEqual(result["recommended_price"], 268.89)

    def test_invalid_fee_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_quote(1, 50, fee_percent=100)


if __name__ == "__main__":
    unittest.main()
