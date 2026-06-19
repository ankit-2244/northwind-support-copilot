# Product Requirements Document

## Product Name

Northwind Support Copilot

## Problem Statement

Support agents spend significant time searching through documentation, policy PDFs, and changelogs to answer customer questions. This increases customer wait times, causes inconsistent answers, and makes onboarding new support agents slow and expensive.

## Users

### Primary User

Support Agents

### Secondary User

Support Managers

## User Story 1

As a support agent, I want AI-generated answers from official documentation so that I can respond faster to customers.

## User Story 2

As a support agent, I want source citations so that I can verify the answer before sending it.

## User Story 3

As a support manager, I want answer consistency so that customers receive the same information regardless of which agent responds.

## Scope (In)

* Document ingestion
* Document retrieval
* Citation generation
* Answer generation
* One bounded action

## Scope (Out)

* Voice support
* Autonomous actions
* Multi-language support
* CRM integrations

## Functional Requirements

1. Upload documents
2. Store documents in vector database
3. Retrieve relevant content
4. Generate answers
5. Provide citations
6. Perform one bounded action

## Non Functional Requirements

Latency: Less than 5 seconds

Cost: Less than $0.05 per query

Availability: 99%

Privacy: No customer PII stored in prompts

## Success Metrics

| KPI                   | Definition                      | Target  | Do Not Ship |
| --------------------- | ------------------------------- | ------- | ----------- |
| Groundedness          | Answers supported by citations  | 95%     | 85%         |
| Answer Relevance      | Useful answers                  | 90%     | 80%         |
| Retrieval Hit Rate    | Correct document found in Top 3 | 85%     | 70%         |
| P95 Latency           | Response time                   | < 5 sec | > 8 sec     |
| Cost per Query        | Cost per answer                 | < $0.05 | > $0.10     |
| Handle Time Reduction | Faster support resolution       | 30%     | 10%         |

## Risks

1. Retrieval failure
2. Hallucinations
3. Poor document quality
4. Tool failures
5. High latency

## Assumptions

The retrieval system can consistently find the correct document for customer questions.
