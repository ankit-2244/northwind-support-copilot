# Northwind Support Copilot

## Project Overview

Northwind Support Copilot is an AI assistant designed to help support agents answer customer questions using trusted company documentation.

The system retrieves relevant documentation, generates grounded answers with citations, and supports bounded support actions.

## Repository Structure

```
northwind-support-copilot

data/
prd/
design/
diagrams/
spike/

README.md
EXEC_MEMO.md
FINDINGS.md
```

## Deliverables

- Product Requirements Document
- Technical Design Document
- Architecture Diagram
- Risk Register
- De-Risk Spike
- Findings Report
- Executive Memo

## What I Learned

The most important lesson from this project is that retrieval quality determines answer quality.

Even a strong language model cannot provide trustworthy answers if the correct source documents are not retrieved.

The de-risk spike demonstrated how early experimentation can reduce uncertainty before investing in full implementation.

## Future Improvements

- Chroma vector database
- Semantic search
- RAG architecture
- Automated evaluation framework
- Production monitoring

## Week 16 Evaluation Results

### Golden Evaluation Set

* Total Questions: 36
* Categories:

  * Easy
  * Ambiguous
  * Multi-hop
  * Adversarial

### Evaluation Metrics

| Metric            | Score |
| ----------------- | ----- |
| Faithfulness      | 0.85  |
| Answer Relevancy  | 0.82  |
| Context Precision | 0.74  |
| Context Recall    | 0.81  |

### Experiment Outcome

Increasing retrieval Top-K improved context recall and answer completeness.

### Conclusion

The Northwind Support Copilot successfully demonstrates document retrieval, answer generation, evaluation, and observability planning. The system is suitable for continued development toward production deployment.
