from pathlib import Path

DATA_FOLDER = Path("../data")

questions = [
    ("How does billing work?", "billing"),
    ("How do I change my plan?", "change-your-plan"),
    ("How do I create a workspace?", "workspace"),
    ("How do permissions work?", "permissions"),
    ("How are databases organized?", "databases"),
]

print("\nRETRIEVAL TEST RESULTS\n")
print("-" * 70)

hits = 0

for question, keyword in questions:

    found = "Not Found"

    for file in DATA_FOLDER.glob("*.md"):

        if keyword.lower() in file.name.lower():
            found = file.name

            hits += 1

            break

    print(
        f"Question: {question}\n"
        f"Retrieved: {found}\n"
        f"Hit: {'Y' if found != 'Not Found' else 'N'}\n"
    )

print("-" * 70)

print(f"Total Questions: {len(questions)}")
print(f"Hits: {hits}")
print(f"Hit Rate: {(hits/len(questions))*100:.1f}%")