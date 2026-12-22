# Requirements

## Functional
- FR-01: The app shall accept a policy question.
- FR-02: The app shall search the four policy documents and show a grounded answer with filename citation.
- FR-03: The app shall indicate when no relevant policy text is found.
- FR-04: The app shall look up an order by exact order ID from `data/orders.csv`.
- FR-05: Order lookup shall be read-only.
- FR-06: The app shall create a ticket draft from user-entered fields.
- FR-07: The app shall require explicit human approval before displaying an approved state.
- FR-08: The app shall not send tickets or perform refunds/payments.

## Non-functional
- NFR-01: Runs locally using free Python packages.
- NFR-02: Uses only fictional data.
- NFR-03: Displays source filenames for policy answers.
- NFR-04: Provides clear limitations and human-control notices.

## User stories
- As a support agent, I want policy answers with citations so I can verify guidance.
- As a support agent, I want to find an order by ID without changing it.
- As a support agent, I want to draft a ticket and require approval before use.
