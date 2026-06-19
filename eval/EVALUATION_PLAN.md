# Evaluation Plan

## Metrics

### Faithfulness

Measures whether generated answers are supported by retrieved context.

Target: 0.90

### Answer Relevancy

Measures whether the answer addresses the user's question.

Target: 0.80

### Context Precision

Measures whether retrieved chunks are relevant.

Target: 0.70

### Context Recall

Measures whether the retrieved context contains the needed answer.

Target: 0.80

## Dataset

30 evaluation questions.

Categories:

- Easy
- Ambiguous
- Multi-hop
- Adversarial

## Baseline

Initial baseline will be measured before optimization experiments.

## Experiments

1. Change top-k retrieval
2. Change chunk size
3. Improve prompt instructions