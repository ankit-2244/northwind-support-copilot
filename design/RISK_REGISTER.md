# Risk Register

| Risk           | Likelihood | Impact | Mitigation                |
| -------------- | ---------- | ------ | ------------------------- |
| Retrieval Miss | High       | High   | Improve chunking strategy |
| Hallucination  | Medium     | High   | Require citations         |
| Bad Documents  | Medium     | High   | Validate source documents |
| Tool Failure   | Medium     | Medium | Retry logic               |
| Cost Growth    | Medium     | Medium | Usage monitoring          |

## Riskiest Assumption

The retrieval system can find the correct document for most customer questions.
