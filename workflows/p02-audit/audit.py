"""Rule-based checks on structured slide facts, not on actual PPTX files."""
from copy import deepcopy
from decimal import Decimal, InvalidOperation
import json
import sys
import unittest

FIXTURE = [
    {"id": "A", "completed": True, "allocation_required": True,
     "allocations": [12.5, 30, 27.5, 35], "font_pt": 13, "market_claim": False},
    {"id": "B", "completed": True, "allocation_required": False,
     "font_pt": 16, "market_claim": True, "source_verified": False},
    {"id": "C", "completed": False},
]


def number(value):
    try:
        n = Decimal(str(value))
        return n if n.is_finite() else None
    except (InvalidOperation, ValueError):
        return None


def audit(slides):
    findings = []
    def add(slide, criterion, status, evidence):
        findings.append(dict(slide=slide, criterion=criterion,
                             status=status, evidence=evidence))
    for s in slides:
        sid = s["id"]
        if s.get("completed") is False:
            continue
        if s.get("completed") is not True:
            add(sid, "scope", "Not verified", "Completion status unknown")
            continue
        if s.get("allocation_required") is True:
            raw = s.get("allocations")
            nums = [number(v) for v in raw] if isinstance(raw, list) else []
            if not nums or any(v is None for v in nums):
                add(sid, "allocation", "Not verified", "Missing or invalid figures")
            else:
                total = sum(nums)
                add(sid, "allocation", "Pass" if total == 100 and all(v >= 0 for v in nums) else "Fail", f"Total {total}%")
        elif s.get("allocation_required") is not False:
            add(sid, "allocation", "Not verified", "Applicability unknown")
        font = number(s.get("font_pt"))
        add(sid, "font", "Not verified" if font is None else "Pass" if font >= 15 else "Fail", f"Minimum body font: {font} pt" if font is not None else "Font unavailable")
        if s.get("market_claim") is True:
            add(sid, "source", "Pass" if s.get("source_verified") is True else "Not verified", "Independent source check confirmed" if s.get("source_verified") is True else "Source accuracy not independently confirmed")
        elif s.get("market_claim") is not False:
            add(sid, "source", "Not verified", "Claim presence unknown")
    approved = bool(findings) and all(f["status"] == "Pass" for f in findings)
    return {"findings": findings, "objective_checks_pass": approved}


class AuditTests(unittest.TestCase):
    def test_original(self):
        r = audit(FIXTURE)
        self.assertEqual([(f["slide"], f["criterion"], f["status"]) for f in r["findings"]], [("A", "allocation", "Fail"), ("A", "font", "Fail"), ("B", "font", "Pass"), ("B", "source", "Not verified")])
        self.assertEqual(r["findings"][0]["evidence"], "Total 105.0%")
        self.assertFalse(r["objective_checks_pass"])

    def test_corrected(self):
        x = deepcopy(FIXTURE)
        x[0].update(allocations=[12.5, 30, 27.5, 30], font_pt=15)
        x[1]["source_verified"] = True
        self.assertTrue(audit(x)["objective_checks_pass"])

    def test_missing_allocation(self):
        x = deepcopy(FIXTURE)
        del x[0]["allocations"]
        self.assertEqual(audit(x)["findings"][0]["status"], "Not verified")

    def test_negative_allocation(self):
        x = deepcopy(FIXTURE)
        x[0]["allocations"] = [-10, 110]
        self.assertEqual(audit(x)["findings"][0]["status"], "Fail")

    def test_unknown_scope(self):
        self.assertFalse(audit([{"id": "D"}])["objective_checks_pass"])

    def test_empty_scope(self):
        self.assertFalse(audit([])["objective_checks_pass"])


if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps(audit(FIXTURE), indent=2))
