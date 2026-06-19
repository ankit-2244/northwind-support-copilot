# Langfuse Setup

## Purpose

Langfuse is an observability platform used to monitor AI applications.

## Why It Is Needed

When AI systems are deployed, we need visibility into:

* User questions
* Retrieved documents
* LLM responses
* Token usage
* Cost
* Latency
* Errors

## Planned Metrics

### Retrieval Metrics

* Retrieved document count
* Retrieval latency

### Generation Metrics

* Answer latency
* Tokens consumed
* Estimated cost

### Quality Metrics

* Faithfulness
* Context Precision
* Context Recall
* Answer Relevancy

## Future Integration

Future versions of the Northwind Support Copilot will integrate Langfuse tracing to monitor production usage and identify failures quickly.
