# Customer Support & Operations Assistant — Week 4 & Week 5

A local, synthetic-data prototype for a fictional online retailer. This project demonstrates customer support workflows through a single Streamlit application.

## Features

1. **Policy Q&A:** Search local policy documents and provide answers with source citations.
2. **Read-only Order Lookup:** Retrieve order information from synthetic order records.
3. **Support Ticket Drafting:** Create ticket drafts with an explicit human approval step.
4. **Approval Validation:** Validate ticket details and approval status.
5. **Document Search:** Search local policy documents using deterministic keyword matching.
6. **Evaluation:** Run development and final test cases to measure system performance.

**Safety:** Ticket drafts are not sent to external systems. Order lookups are read-only. The prototype uses synthetic data only.

## Requirements

- Python 3.10+
- Free/local tools only
- No API key required

## Setup

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run src/app.py
```

Open the local URL printed by Streamlit.

## Project Structure

```text
data/
  orders.csv
  ticket_template.json
  policies/
    delivery_policy.md
    returns_policy.md
    support_policy.md
    warranty_policy.md

docs/
  discovery_notes.md
  project_scope.md
  requirements.md
  workflow.md
  architecture.md
  acceptance_criteria.md

evaluation/
  dev_cases.csv
  final_cases.csv

reports/
  dev_evaluation_results.csv
  dev_evaluation_summary.json
  final_evaluation_results.csv
  final_evaluation_summary.json
  development_vs_final_comparison.md

src/
  app.py
  assistant.py
  evaluate_dev.py
  evaluate_final.py

tests/
  test_assistant.py

requirements.txt
README.md
```

## Demo Examples

**Policy Question:**

```text
How long does delivery take?
```

The assistant searches the delivery policy and provides a source reference.

**Order Lookup:**

```text
ORD-1007
```

The assistant retrieves synthetic order information without modifying the order.

**Ticket Drafting:**

Create a support ticket, review its details, and use the human approval step. The prototype does not send tickets to an external support system.

## Evaluation Results

The project was evaluated using two separate test sets.

### Development Evaluation

- Total test cases: 10
- Passed: 10
- Failed: 0
- Pass rate: 100%

### Final Evaluation

- Total test cases: 20
- Passed: 20
- Failed: 0
- Pass rate: 100%
- Tool selection accuracy: 80%
- Evidence correctness: 20/20
- Average latency: 1.58 ms

### Evaluation Observation

All 20 final test cases passed. Tool selection accuracy was 80% because four unsupported requests were routed through document search to check for supporting policy evidence. These requests were correctly declined without inventing policy information.

Detailed results are available in the `reports/` directory.

## Evaluation Commands

Run development evaluation:

```bash
python src/evaluate_dev.py
```

Run final evaluation:

```bash
python src/evaluate_final.py
```

Run tests:

```bash
pytest -q
```

## Limitations

- The implementation uses deterministic local keyword/document matching, not an LLM-based retrieval system.
- No LLM API is used, so token usage is unavailable.
- Order lookup uses synthetic data and is read-only.
- Ticket drafts and approval status are handled as a prototype, not through an external ticketing system.
- Average latency is measured locally and may vary across machines.
- Evaluation results represent the defined test cases and do not guarantee perfect performance for every possible request.

## Data and Safety

All retailer policies, customers, and orders are fictional and generated for this assignment.

Do not replace synthetic records with real customer information.

This prototype does not process refunds, accept payments, modify orders, or send messages.

## Week 4 & Week 5 Progress

- [x] Discovery notes and project scope
- [x] Requirements and workflow documentation
- [x] Synthetic policies and order records
- [x] Streamlit prototype
- [x] Policy search and source references
- [x] Read-only order lookup
- [x] Ticket drafting and approval validation
- [x] Development evaluation with 10 test cases
- [x] Final evaluation with 20 test cases
- [x] Evaluation results and comparison report
- [ ] Mentor review and feedback documentation
- [ ] Final demonstration and submission
