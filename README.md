# Customer Support & Operations Assistant — Week 4 (Part 1)

A local, synthetic-data prototype for a fictional online retailer. It demonstrates:
1. Policy Q&A with document citations.
2. Read-only order lookup.
3. Support-ticket drafting with an explicit human approval step (drafts are not sent or saved to an external system).

## Requirements
- Python 3.10+
- Free/local tools only
- No API key required

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run src/app.py
```
Open the local URL printed by Streamlit.

## Project structure
```text
data/
  orders.csv
  ticket_template.json
  policies/
docs/
  discovery_notes.md
  project_scope.md
  requirements.md
  workflow.md
  architecture.md
  acceptance_criteria.md
src/
  app.py
  assistant.py
tests/
  test_assistant.py
requirements.txt
```

## Demo
- Ask: `How long does delivery take?` — the answer should cite `delivery_policy.md`.
- Search order `ORD-1007` — the lookup is read-only.
- Draft a ticket, review it, then check the explicit approval box. The prototype records the approval in the current session only; it does not send the ticket.

## Data and safety
All retailer policies, customers, and orders are fictional and generated for this assignment. Do not replace them with real customer data. This prototype does not process refunds, accept payments, modify orders, or send messages.

## Evaluation notes
The prototype uses transparent keyword matching, not a production-grade language model. If no relevant policy passage is found, it says it cannot answer from the available policy documents. Review the synthetic data and scope with your mentor before treating them as approved.

## Tests
```bash
pytest -q
```

## Week 4 completion checklist
- [x] Discovery notes and interview questions drafted
- [x] One-page scope and requirements documented
- [x] Current/proposed workflows and architecture documented
- [x] Synthetic policies, 25 orders and ticket template included
- [x] Working Streamlit prototype
- [x] Acceptance criteria and basic tests
- [ ] Mentor interview completed and notes updated
- [ ] Mentor approval of scope and synthetic data
- [ ] Prototype demonstrated and requested changes recorded

## Suggested Git tags
```bash
git add .
git commit -m "Complete Week 4 capstone Part 1"
git tag part-1
git push origin main --tags
```
