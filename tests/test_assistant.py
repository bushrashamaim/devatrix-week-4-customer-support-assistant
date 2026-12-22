import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from assistant import answer_policy, lookup_order, create_ticket_draft, approve_ticket

def test_policy_answer_has_source():
    result = answer_policy("How long does standard delivery take?")
    assert result["source"] == "delivery_policy.md"
    assert "3–5 business days" in result["answer"]

def test_unknown_policy_question_declines():
    result = answer_policy("What is the retailer's office parking policy?")
    assert result["source"] is None

def test_order_lookup_known_and_unknown():
    assert lookup_order("ORD-1007")["order_id"] == "ORD-1007"
    assert lookup_order("ORD-9999") is None

def test_ticket_requires_approval():
    draft = create_ticket_draft("ORD-1001", "Test Customer", "Delivery", "Where is it?", "Please check tracking.")
    assert draft["approved"] is False
    approved = approve_ticket(draft, True)
    assert approved["approved"] is True
    assert "NOT SENT" in approved["status"]
