import json
from pathlib import Path
import unittest
from unittest.mock import patch

from merge import build, merge_records


class MergeTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).with_name("demo_records.json")
        self.fixture = json.loads(path.read_text(encoding="utf-8"))

    def test_synthetic_records(self):
        result = merge_records(self.fixture["crm"], self.fixture["erp"], min_amount=200)
        alice, boris = result["clients"]
        self.assertEqual(alice["name"], "Demo Alicia")
        self.assertEqual(alice["emails"], ["alice@example.org"])
        self.assertEqual(alice["phones"], ["+70000000101"])
        self.assertEqual(alice["sources"], ["crm", "erp"])
        self.assertEqual(alice["amount"], 400)
        self.assertEqual(boris["name"], "Demo Boris")
        self.assertEqual(result["stats"], {
            "crm_fetched": 3,
            "erp_fetched": 2,
            "records_dropped": 1,
            "duplicates_merged": 1,
            "unique_clients": 2,
        })

    def test_shared_contact_does_not_merge_three_clients(self):
        erp = [
            {"code": str(i), "full_name": f"Demo {i}", "balance": 300,
             "contacts": {"emails": [f"person{i}@example.org", "desk@example.org"]}}
            for i in range(3)
        ]
        result = merge_records([], erp, min_amount=200)
        self.assertEqual(len(result["clients"]), 3)
        self.assertEqual(result["_shared_contacts"], ["desk@example.org"])
        self.assertTrue(all("desk@example.org" not in row["emails"] for row in result["clients"]))

    def test_api_adapter_uses_same_merge(self):
        with patch("merge.fetch_all", side_effect=self.fixture.__getitem__):
            self.assertEqual(build(), merge_records(self.fixture["crm"], self.fixture["erp"]))


if __name__ == "__main__":
    unittest.main()
