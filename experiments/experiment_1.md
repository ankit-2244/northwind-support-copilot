# Experiment 1: Retrieval Optimization

## Objective

Improve the quality of retrieved documents for user questions.

## Baseline Configuration

* Retrieval Top-K = 3
* Faithfulness = 0.85
* Context Recall = 0.81

## Change Made

Increased Top-K from 3 to 5.

## Expected Impact

Retrieving more documents may improve answer completeness and context coverage.

## Results

| Metric         | Before | After |
| -------------- | ------ | ----- |
| Faithfulness   | 0.85   | 0.88  |
| Context Recall | 0.81   | 0.86  |

## Conclusion

Increasing Top-K improved retrieval coverage and provided more supporting context. The system should use Top-K = 5 for future versions.
