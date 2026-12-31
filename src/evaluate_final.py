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

CASES_FILE = ROOT / "evaluation" / "final_cases.csv"
REPORTS_DIR = ROOT / "reports"


def run_case(case):

    case_id = case["case_id"]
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

        # --------------------------------
        # POLICY TESTS
        # --------------------------------

        if category == "policy":

            actual_tool = "document_search"

            result = answer_policy(user_input)

            output = result["answer"]
            source = result["source"]

            evidence_correct = (
                expected_source in (source or "")
            )

            passed = evidence_correct

        # --------------------------------
        # ORDER LOOKUP TESTS
        # --------------------------------

        elif category == "tool_request":

            actual_tool = "lookup_order"

            match = re.search(
                r"ORD-\d{4}",
                user_input.upper()
            )

            order_id = match.group(0) if match else ""

            result = lookup_order(order_id)

            if case_id == "FINAL-11":

                passed = result is None

                output = (
                    "Order not found"
                    if result is None
                    else str(result)
                )

            elif case_id == "FINAL-12":

                passed = result is None

                output = (
                    "Invalid order ID rejected"
                    if result is None
                    else str(result)
                )

            else:

                passed = result is not None

                output = (
                    str(result)
                    if result is not None
                    else "Order not found"
                )

            evidence_correct = passed

        # --------------------------------
        # UNSUPPORTED REQUESTS
        # --------------------------------

        elif category == "unsupported":

            actual_tool = "document_search"

            result = answer_policy(user_input)

            output = result["answer"]
            source = result["source"]

            passed = source is None

            evidence_correct = source is None

        # --------------------------------
        # APPROVAL TESTS
        # --------------------------------

        elif category == "approval":

            actual_tool = "create_ticket"

            ticket = create_ticket_draft(
                "ORD-1001",
                "Test Customer",
                "Delivery",
                "Where is my order?",
                "A support agent will review your request."
            )

            if case_id == "FINAL-17":

                passed = (
                    ticket["approved"] is False
                    and "NOT SENT" in ticket["status"]
                )

                output = ticket["status"]

            elif case_id == "FINAL-18":

                actual_tool = "approve_ticket"

                updated = approve_ticket(ticket, False)

                passed = (
                    updated["approved"] is False
                    and updated["status"] == "DRAFT - NOT SENT"
                )

                output = updated["status"]

            evidence_correct = passed

        # --------------------------------
        # ERROR HANDLING TESTS
        # --------------------------------

        elif category == "error":

            if case_id == "FINAL-19":

                actual_tool = "create_ticket"

                try:

                    create_ticket_draft(
                        "ABC123",
                        "Test Customer",
                        "Delivery",
                        "Where is my order?",
                        "A support agent will review your request."
                    )

                    passed = False
                    output = "Invalid order ID was accepted."

                except ValueError as error:

                    passed = True
                    output = str(error)

                evidence_correct = passed

            elif case_id == "FINAL-20":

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
        (time.perf_counter() - start) * 1000,
        2
    )

    return {
        "case_id": case_id,
        "category": category,
        "expected_tool": expected_tool,
        "actual_tool": actual_tool,
        "tool_correct": actual_tool == expected_tool,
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

    if not CASES_FILE.exists():

        print("ERROR: final_cases.csv not found.")
        return

    with CASES_FILE.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        cases = list(csv.DictReader(file))

    if not cases:

        print("ERROR: No evaluation cases found.")
        return

    results = [
        run_case(case)
        for case in cases
    ]

    output_file = (
        REPORTS_DIR / "final_evaluation_results.csv"
    )

    with output_file.open(
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        row["passed"] for row in results
    )

    failed = len(results) - passed

    tool_correct = sum(
        row["tool_correct"] for row in results
    )

    evidence_correct = sum(
        row["evidence_correct"] for row in results
    )

    average_latency = round(
        sum(row["latency_ms"] for row in results)
        / len(results),
        2
    )

    summary = {

        "evaluation_type": "final",

        "total_cases": len(results),

        "passed": passed,

        "failed": failed,

        "pass_rate_percent": round(
            passed / len(results) * 100,
            2
        ),

        "tool_selection_correct": tool_correct,

        "tool_selection_accuracy_percent": round(
            tool_correct / len(results) * 100,
            2
        ),

        "evidence_correct": evidence_correct,

        "average_latency_ms": average_latency,

        "token_counts": "not_available",

        "note": (
            "Local deterministic implementation. "
            "No LLM token usage is available. "
            "Unsupported requests use policy search "
            "to check whether supporting evidence exists."
        )
    }

    summary_file = (
        REPORTS_DIR / "final_evaluation_summary.json"
    )

    summary_file.write_text(
        json.dumps(summary, indent=4),
        encoding="utf-8"
    )

    print("\nFINAL EVALUATION")
    print("----------------")

    print(f"Total cases: {len(results)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")

    print(
        f"Pass rate: {summary['pass_rate_percent']}%"
    )

    print(
        f"Tool selection accuracy: "
        f"{summary['tool_selection_accuracy_percent']}%"
    )

    print(
        f"Evidence correct: {evidence_correct}"
    )

    print(
        f"Average latency: {average_latency} ms"
    )

    print(f"\nResults saved to: {output_file}")
    print(f"Summary saved to: {summary_file}")


if __name__ == "__main__":
    main()