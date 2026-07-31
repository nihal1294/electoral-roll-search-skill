from __future__ import annotations

import copy
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (
    ROOT
    / "skills"
    / "search-karnataka-2002-sir-rolls"
    / "scripts"
    / "prepare_case.py"
)
EXAMPLE = ROOT / "examples" / "synthetic-case.json"


class PrepareCaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.valid_case = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def validate(self, payload: dict[str, object]) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as temporary:
            case_path = Path(temporary) / "case.json"
            case_path.write_text(
                json.dumps(payload, ensure_ascii=False), encoding="utf-8"
            )
            return subprocess.run(
                [sys.executable, str(SCRIPT), "validate", str(case_path)],
                check=False,
                capture_output=True,
                text=True,
            )

    def test_synthetic_a089_case_is_valid(self) -> None:
        result = self.validate(copy.deepcopy(self.valid_case))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("A089 tested profile; selected subset only", result.stdout)
        self.assertNotIn("TEST PERSON", result.stdout)

    def test_other_state_is_outside_scope(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["jurisdiction"]["state"] = "Kerala"
        result = self.validate(payload)
        self.assertEqual(result.returncode, 1)
        self.assertIn("jurisdiction.state must be 'Karnataka'", result.stdout)

    def test_other_year_is_outside_scope(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["jurisdiction"]["roll_year"] = 2003
        result = self.validate(payload)
        self.assertEqual(result.returncode, 1)
        self.assertIn("jurisdiction.roll_year must be 2002", result.stdout)

    def test_ac_number_and_code_must_match(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["source"]["assembly_constituency"]["code"] = "A090"
        result = self.validate(payload)
        self.assertEqual(result.returncode, 1)
        self.assertIn("number and code do not match", result.stdout)

    def test_non_ceo_source_url_is_rejected(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["source"]["source_urls"] = [
            "https://example.invalid/uploads/BANGALORE%20URBAN/AC%2089/A0890001.pdf"
        ]
        result = self.validate(payload)
        self.assertEqual(result.returncode, 1)
        self.assertIn("must be a plain HTTPS URL on ceo.karnataka.gov.in", result.stdout)

    def test_full_ac_mode_requires_the_complete_denominator(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["scope"]["mode"] = "full_ac"
        result = self.validate(payload)
        self.assertEqual(result.returncode, 1)
        self.assertIn("must enumerate every part", result.stdout)

    def test_full_a089_range_is_valid(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["scope"]["mode"] = "full_ac"
        payload["scope"]["part_numbers"] = []
        payload["scope"]["part_ranges"] = ["1-1104"]
        result = self.validate(payload)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("1104 declared part(s)", result.stdout)
        self.assertIn("processing audit still required", result.stdout)

    def test_non_a089_profile_cannot_claim_a089_status(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["source"]["district_label"] = "DAKSHINA KANNADA"
        payload["source"]["assembly_constituency"] = {
            "name": "Surathkal",
            "number": 144,
            "code": "A144",
        }
        payload["source"]["source_url_template"] = (
            "https://ceo.karnataka.gov.in/uploads/DAKSHINA%20KANNADA/"
            "AC%20144/A144{part:04d}.pdf"
        )
        payload["source"]["source_urls"] = [
            "https://ceo.karnataka.gov.in/uploads/DAKSHINA%20KANNADA/"
            "AC%20144/A1440049.pdf"
        ]
        payload["scope"]["expected_total_parts"] = 199
        payload["scope"]["part_numbers"] = [49]
        result = self.validate(payload)
        self.assertEqual(result.returncode, 1)
        self.assertIn("requires the exact BANGALORE URBAN", result.stdout)

    def test_other_karnataka_ac_requires_qualification(self) -> None:
        payload = copy.deepcopy(self.valid_case)
        payload["source"]["district_label"] = "DAKSHINA KANNADA"
        payload["source"]["assembly_constituency"] = {
            "name": "Surathkal",
            "number": 144,
            "code": "A144",
        }
        payload["source"]["source_url_template"] = (
            "https://ceo.karnataka.gov.in/uploads/DAKSHINA%20KANNADA/"
            "AC%20144/A144{part:04d}.pdf"
        )
        payload["source"]["source_urls"] = [
            "https://ceo.karnataka.gov.in/uploads/DAKSHINA%20KANNADA/"
            "AC%20144/A1440049.pdf"
        ]
        payload["source"]["support_expectation"] = "needs_layout_qualification"
        payload["scope"]["expected_total_parts"] = 199
        payload["scope"]["part_numbers"] = [49]
        result = self.validate(payload)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("layout qualification required", result.stdout)

    @unittest.skipUnless(os.name == "posix", "POSIX permission test")
    def test_initializer_uses_owner_only_permissions(self) -> None:
        with tempfile.TemporaryDirectory() as outer:
            case_path = Path(outer) / "private-case" / "case.json"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "init", str(case_path)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(stat.S_IMODE(case_path.parent.stat().st_mode), 0o700)
            self.assertEqual(stat.S_IMODE(case_path.stat().st_mode), 0o600)


if __name__ == "__main__":
    unittest.main()
