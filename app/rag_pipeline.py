from pathlib import Path

DATA_FOLDER = Path("../data")

def load_documents():
    docs = []

    for file in DATA_FOLDER.glob("*.md"):
        with open(file, "r", encoding="utf-8", errors="ignore") as f:
            docs.append(
                {
                    "source": file.name,
                    "content": f.read()
                }
            )

    return docs


def retrieve(question, docs, top_k=3):
    results = []

    question_words = question.lower().split()

    for doc in docs:
        score = 0

        for word in question_words:
            if word in doc["content"].lower():
                score += 1

        results.append((score, doc))

    results.sort(reverse=True, key=lambda x: x[0])

    return [d for _, d in results[:top_k]]


def answer(question):

    docs = load_documents()

    retrieved = retrieve(question, docs)

    print("\nQUESTION:")
    print(question)

    print("\nRETRIEVED DOCUMENTS:")

    for doc in retrieved:
        print("-", doc["source"])

    print("\nANSWER:")

    print(
        "This is a prototype answer generated from retrieved documents."
    )


if __name__ == "__main__":

    answer("How does billing work?")