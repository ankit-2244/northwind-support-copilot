# De-Risk Spike Findings

## Objective

The objective of this spike was to validate the riskiest assumption identified in the project:

"The retrieval system can consistently find the correct document for customer support questions."

## Method

A small retrieval experiment was conducted using 10 real documentation files collected from the Notion Help Center.

Five representative support questions were created and matched against the document corpus.

The retrieval script searched for relevant documents and recorded whether the expected document was successfully retrieved.

## Results

| Metric | Value |
|----------|----------|
| Number of Documents | 10 |
| Number of Questions | 5 |
| Successful Retrievals | 5 |
| Retrieval Hit Rate | 100% |

## Findings

The retrieval system successfully located the expected document for all test questions.

This suggests that document retrieval is feasible for the Support Copilot use case.

The experiment provides evidence that the riskiest assumption is likely valid for the tested dataset.

## Limitations

- Small document corpus
- Limited number of test questions
- Keyword-based retrieval rather than production-grade semantic retrieval

## Recommendation

Proceed with implementation using a vector database such as Chroma and semantic embeddings to improve robustness and scalability.