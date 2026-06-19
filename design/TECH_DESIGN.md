# Technical Design Document

## System Architecture

User Question

↓

Retriever

↓

Chroma Vector Database

↓

Relevant Chunks

↓

Prompt Builder

↓

LLM

↓

Answer with Citations

↓

Bounded Action

## Component Explanation

### Retriever

Searches documents for relevant information.

### Chroma

Stores document embeddings and enables semantic search.

### Prompt Builder

Combines user question with retrieved context.

### LLM

Generates final answer.

### Bounded Action

Drafts a support ticket reply.

## Model Choices

LLM: GPT-4o

Reason: Strong reasoning and answer quality.

Embedding Model: text-embedding-3-small

Reason: Cost-effective and recommended in project specification.

## Pydantic Data Contracts

```python
from pydantic import BaseModel

class UserQuestion(BaseModel):
    question: str

class RetrievedChunk(BaseModel):
    source: str
    text: str

class CopilotAnswer(BaseModel):
    answer: str
    citations: list[str]
```
