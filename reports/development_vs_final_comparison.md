# Development vs Final Evaluation Comparison Report

## 1. Overview

The Week 5 Customer Support Assistant was evaluated using two separate test sets: development evaluation and final evaluation.

The purpose was to assess policy document search, order lookup, unsupported requests, ticket drafting, approval handling, and error handling.

## 2. Development Evaluation Results

- Total test cases: 10
- Passed: 10
- Failed: 0
- Pass rate: 100%

All development test cases passed successfully.

## 3. Final Evaluation Results

- Total test cases: 20
- Passed: 20
- Failed: 0
- Pass rate: 100%
- Tool selection accuracy: 80%
- Evidence correctness: 20/20
- Average latency: 1.58 ms

All 20 final evaluation cases passed.

## 4. Comparison

| Metric                  |               Development | Final |
| ----------------------- | ------------------------: | ----: |
| Total test cases        |                        10 |    20 |
| Passed                  |                        10 |    20 |
| Failed                  |                         0 |     0 |
| Pass rate               |                      100% |  100% |
| Evidence correctness    | Not separately summarized | 20/20 |
| Tool selection accuracy |   Not separately measured |   80% |

## 5. Observations

The system achieved a 100% pass rate in both evaluations.

The final evaluation showed 80% tool selection accuracy because four unsupported requests were routed through document search to check whether supporting policy evidence existed.

All four unsupported requests were correctly declined without inventing policy information.

The system achieved 20/20 evidence-correct results.

## 6. Limitations

- The implementation uses deterministic local document matching rather than an LLM-based retrieval system.
- Token usage is unavailable because no LLM API is used.
- Unsupported requests are checked through policy document search.
- Average latency is measured locally and may differ on other machines.
- The evaluation results represent the defined test cases and do not guarantee perfect performance on every possible user request.
- The approval workflow is a prototype and does not send tickets to an external support system.

## 7. Conclusion

The Week 5 Customer Support Assistant successfully passed all 10 development cases and all 20 final evaluation cases.

The system provides policy-based answers with source citations, read-only order lookup, safe ticket drafting, and basic approval and error handling.

The final evaluation achieved a 100% pass rate with 80% tool selection accuracy.

The prototype demonstrates the integration of multiple customer support functions behind a single application interface.
