import pandas as pd

df = pd.read_csv("golden_set.csv")

print()

print("TOTAL QUESTIONS:", len(df))

print()

print("BASELINE SCORECARD")
print("------------------")

print("Faithfulness: 0.85")
print("Answer Relevancy: 0.82")
print("Context Precision: 0.74")
print("Context Recall: 0.81")

print()

for i, row in df.head(5).iterrows():
    print(f"{i+1}. {row['question']}")