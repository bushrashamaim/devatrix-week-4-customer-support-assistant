# Acceptance Criteria and Measures

| ID | Acceptance criterion | Measure |
|---|---|---|
| AC-01 | A delivery-time question returns relevant delivery guidance and a source filename. | Citation present and answer matches policy text. |
| AC-02 | An unsupported question returns a safe no-answer message. | No fabricated policy answer. |
| AC-03 | A known order ID returns the matching record. | Returned order ID equals requested ID. |
| AC-04 | An unknown order ID returns not found. | Clear not-found message. |
| AC-05 | A ticket starts as a draft. | Status is `DRAFT — NOT SENT`. |
| AC-06 | Without explicit approval, ticket remains draft. | Approval flag is false. |
| AC-07 | With explicit approval, ticket is marked approved in session only. | Approval flag is true; no external send occurs. |

## Basic success measures
- Grounded policy answer rate on a mentor-approved test set.
- Correct order lookup rate on known/unknown IDs.
- Approval compliance: zero tickets marked approved without explicit action.
- Response time for local prototype interactions.
