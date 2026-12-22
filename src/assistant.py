from pathlib import Path
import csv
import re

ROOT = Path(__file__).resolve().parents[1]
POLICY_DIR = ROOT / "data" / "policies"
ORDERS_FILE = ROOT / "data" / "orders.csv"

STOPWORDS = {"what", "when", "where", "how", "does", "do", "is", "are", "the",
             "a", "an", "for", "to", "of", "my", "your", "can", "i", "we",
             "you", "please", "tell", "me", "about", "and", "or", "it"}

def tokenize(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS and len(w) > 2}

def answer_policy(question):
    query_terms = tokenize(question)
    if not query_terms:
        return {"answer": "Please enter a more specific policy question.", "source": None}
    candidates = []
    for path in sorted(POLICY_DIR.glob("*.md")):
        content = path.read_text(encoding="utf-8")
        paragraphs = [p.strip() for p in content.splitlines() if p.strip() and not p.startswith("#")]
        for paragraph in paragraphs:
            terms = tokenize(paragraph)
            score = len(query_terms & terms)
            if score:
                candidates.append((score, paragraph, path.name))
    if not candidates:
        return {"answer": "I could not find an answer in the available policy documents. Please ask a human support agent.", "source": None}
    candidates.sort(key=lambda x: x[0], reverse=True)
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
    answer = " ".join(p for p, _ in selected)
    sources = sorted({s for _, s in selected})
    return {"answer": answer, "source": ", ".join(sources)}

def lookup_order(order_id):
    wanted = order_id.strip().upper()
    with ORDERS_FILE.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["order_id"].upper() == wanted:
                return row
    return None

def create_ticket_draft(order_id, customer_name, category, message, response):
    return {
        "order_id": order_id.strip().upper(),
        "customer_name": customer_name.strip(),
        "issue_category": category,
        "customer_message": message.strip(),
        "draft_response": response.strip(),
        "status": "DRAFT — NOT SENT",
        "human_approval_required": True,
        "approved": False
    }

def approve_ticket(ticket, approved):
    updated = dict(ticket)
    updated["approved"] = bool(approved)
    updated["status"] = "APPROVED IN SESSION — NOT SENT" if approved else "DRAFT — NOT SENT"
    return updated
