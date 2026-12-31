from pathlib import Path
import csv
import re

ROOT = Path(__file__).resolve().parents[1]

POLICY_DIR = ROOT / "data" / "policies"
ORDERS_FILE = ROOT / "data" / "orders.csv"


STOPWORDS = {
    "what", "when", "where", "how", "does", "do", "is", "are",
    "the", "a", "an", "for", "to", "of", "my", "your", "can",
    "i", "we", "you", "please", "tell", "me", "about", "and",
    "or", "it", "retailer", "policy"
}


def tokenize(text):
    return {
        word
        for word in re.findall(r"[a-z0-9]+", text.lower())
        if word not in STOPWORDS and len(word) > 2
    }


# --------------------------------------------------
# 1. POLICY DOCUMENT SEARCH
# --------------------------------------------------

def answer_policy(question):

    if not isinstance(question, str) or not question.strip():
        return {
            "answer": "Please enter a more specific policy question.",
            "source": None
        }

    query_terms = tokenize(question)

    synonyms = {
        "window": {"within", "calendar", "days", "period"},
        "period": {"within", "calendar", "days"},
        "duration": {"days", "months"},
        "warranty": {"electronics", "limited"},
    }

    expanded_terms = set(query_terms)

    for term in query_terms:
        expanded_terms.update(synonyms.get(term, set()))

    query_terms = expanded_terms

    if not query_terms:
        return {
            "answer": "Please enter a more specific policy question.",
            "source": None
        }

    candidates = []

    if not POLICY_DIR.exists():
        return {
            "answer": "Policy documents are currently unavailable. Please contact a human support agent.",
            "source": None
        }

    for path in sorted(POLICY_DIR.glob("*.md")):

        content = path.read_text(encoding="utf-8")

        paragraphs = [
            paragraph.strip()
            for paragraph in content.splitlines()
            if paragraph.strip() and not paragraph.startswith("#")
        ]

        for paragraph in paragraphs:

            terms = tokenize(paragraph)

            matched_terms = query_terms & terms

            score = len(matched_terms)

            if score >= 2:
                candidates.append(
                    (score, paragraph, path.name)
                )

    if not candidates:
        return {
            "answer": (
                "I could not find an answer in the available "
                "policy documents. Please ask a human support agent."
            ),
            "source": None
        }

    candidates.sort(
        key=lambda item: item[0],
        reverse=True
    )

    best_score = candidates[0][0]

    selected = []
    seen = set()

    for score, paragraph, source in candidates:

        if score < best_score:
            break

        key = (paragraph, source)

        if key not in seen:

            selected.append((paragraph, source))
            seen.add(key)

        if len(selected) == 2:
            break

    answer = " ".join(
        paragraph for paragraph, _ in selected
    )

    sources = sorted({
        source for _, source in selected
    })

    return {
        "answer": answer,
        "source": ", ".join(sources)
    }


# --------------------------------------------------
# 2. READ-ONLY ORDER LOOKUP
# --------------------------------------------------

def lookup_order(order_id):

    if not isinstance(order_id, str):
        return None

    wanted = order_id.strip().upper()

    if not wanted:
        return None

    if not re.fullmatch(r"ORD-\d{4}", wanted):
        return None

    if not ORDERS_FILE.exists():
        raise FileNotFoundError("Orders file not found.")

    with ORDERS_FILE.open(
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["order_id"].strip().upper() == wanted:
                return row

    return None


# --------------------------------------------------
# 3. CREATE SUPPORT TICKET DRAFT
# --------------------------------------------------

def create_ticket_draft(
    order_id,
    customer_name,
    category,
    message,
    response
):

    values = [
        order_id,
        customer_name,
        category,
        message,
        response
    ]

    if not all(isinstance(value, str) for value in values):
        raise ValueError("All ticket fields must be text.")

    if not order_id.strip():
        raise ValueError("Order ID is required.")

    if not re.fullmatch(
        r"ORD-\d{4}",
        order_id.strip().upper()
    ):
        raise ValueError(
            "Invalid Order ID format. Use ORD-1234."
        )

    if not customer_name.strip():
        raise ValueError("Customer name is required.")

    if not category.strip():
        raise ValueError("Issue category is required.")

    if not message.strip():
        raise ValueError("Customer message is required.")

    if not response.strip():
        raise ValueError("Draft response is required.")

    return {
        "order_id": order_id.strip().upper(),
        "customer_name": customer_name.strip(),
        "issue_category": category.strip(),
        "customer_message": message.strip(),
        "draft_response": response.strip(),
        "status": "DRAFT - NOT SENT",
        "human_approval_required": True,
        "approved": False
    }


# --------------------------------------------------
# 4. HUMAN APPROVAL
# --------------------------------------------------

def approve_ticket(ticket, approved):

    if not isinstance(ticket, dict):
        raise ValueError("Invalid ticket.")

    if not isinstance(approved, bool):
        raise ValueError("Approval must be True or False.")

    required_fields = [
        "order_id",
        "customer_name",
        "issue_category",
        "customer_message",
        "draft_response"
    ]

    for field in required_fields:

        if not isinstance(ticket.get(field), str):
            raise ValueError(
                f"Invalid or missing ticket field: {field}"
            )

        if not ticket[field].strip():
            raise ValueError(
                f"Empty ticket field: {field}"
            )

    if not re.fullmatch(
        r"ORD-\d{4}",
        ticket["order_id"].strip().upper()
    ):
        raise ValueError("Invalid ticket Order ID.")

    updated = dict(ticket)

    updated["approved"] = approved

    updated["human_approval_required"] = True

    if approved:

        updated["status"] = (
            "APPROVED IN SESSION - NOT SENT"
        )

    else:

        updated["status"] = "DRAFT - NOT SENT"

    return updated