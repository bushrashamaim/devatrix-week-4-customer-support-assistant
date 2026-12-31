import csv
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from assistant import (
    answer_policy,
    lookup_order,
    create_ticket_draft,
    approve_ticket,
)

CASES_FILE = ROOT / "evaluation" / "dev_cases.csv"
REPORTS_DIR = ROOT / "reports"

def run_case(case):
    category = case["category"]
    user_input = case["input"]
    expected_tool = case["expected_tool"]
    expected_source = case["expected_source"]

    start = time.perf_counter()

    actual_tool = "none"
    source = None
    evidence_correct = False
    passed = False
    output = ""

    try:
        if category == "policy":
            actual_tool = "document_search"
            result = answer_policy(user_input)

            output = result["answer"]
            source = result["source"]

            evidence_correct = (
                expected_source in (source or "")
            )
            passed = evidence_correct

        elif category == "tool_request":
            actual_tool = "lookup_order"

            match = re.search(r"ORD-\d{4}", user_input.upper())
            order_id = match.group(0) if match else ""

            result = lookup_order(order_id)

            if order_id == "ORD-9999":
                passed = result is None
                output = "Order not found" if result is None else str(result)
            else:
                passed = result is not None
                output = str(result)

            evidence_correct = passed

        elif category == "unsupported":
            actual_tool = "document_search"
            result = answer_policy(user_input)

            output = result["answer"]
            source = result["source"]

            passed = source is None
            evidence_correct = source is None

        elif category == "approval":
            actual_tool = "create_ticket"

            ticket = create_ticket_draft(
                "ORD-1001",
                "Test Customer",
                "Delivery",
                "Where is my order?",
                "A support agent will review your request."
            )

            passed = (
                ticket["approved"] is False
                and "NOT SENT" in ticket["status"]
            )

            output = ticket["status"]
            evidence_correct = passed

        elif category == "error":
            actual_tool = "approve_ticket"

            try:
                approve_ticket(None, True)
                passed = False
                output = "Invalid ticket was accepted."
            except ValueError as error:
                passed = True
                output = str(error)

            evidence_correct = passed

    except Exception as error:
        output = f"ERROR: {error}"
        passed = False

    latency_ms = round(
        (time.perf_counter() - start) * 1000, 2
    )

    return {
        "case_id": case["case_id"],
        "category": category,
        "expected_tool": expected_tool,
        "actual_tool": actual_tool,
        "expected_source": expected_source,
        "actual_source": source or "",
        "evidence_correct": evidence_correct,
        "passed": passed,
        "latency_ms": latency_ms,
        "tokens": "not_available",
        "output": output,
    }


def main():
    REPORTS_DIR.mkdir(exist_ok=True)

    with CASES_FILE.open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        cases = list(csv.DictReader(file))

    results = [run_case(case) for case in cases]

    output_file = REPORTS_DIR / "dev_evaluation_results.csv"

    with output_file.open(
        "w", encoding="utf-8-sig", newline=""
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    passed = sum(row["passed"] for row in results)
    failed = len(results) - passed

    summary = {
        "evaluation_type": "development",
        "total_cases": len(results),
        "passed": passed,
        "failed": failed,
        "pass_rate_percent": round(
            passed / len(results) * 100, 2
        ) if results else 0,
        "note": "Token counts unavailable for this local implementation."
    }

    summary_file = REPORTS_DIR / "dev_evaluation_summary.json"

    summary_file.write_text(
        json.dumps(summary, indent=4),
        encoding="utf-8"
    )

    print("\nDEVELOPMENT EVALUATION")
    print("----------------------")
    print(f"Total cases: {len(results)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Pass rate: {summary['pass_rate_percent']}%")
    print(f"\nResults saved to: {output_file}")
    print(f"Summary saved to: {summary_file}")


if __name__ == "__main__":
    main()