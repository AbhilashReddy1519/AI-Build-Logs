from mathlab.bow_search import SearchIndex

DOCS = [
    "The cat sat on the warm windowsill and watched the birds",
    "Dogs love to play fetch in the park with their owners",
    "Python is a popular programming language for data science",
    "To bake bread you need flour, water, yeast and salt",
    "The stock market fell sharply after the interest rate announcement",
    "Machine learning models learn patterns from large amounts of data",
    "My cat loves to sleep all day and chase small toys",
    "A neural network is a machine learning model inspired by the brain",
    "Fresh pasta cooks in just three minutes in boiling salted water",
    "The football team won the championship after a thrilling final match",
]

index = SearchIndex(DOCS)
print(f"{len(DOCS)} docs, vocabulary size {len(index.vocab)}\n")

for query in ["cat", "machine learning data", "cat sleeping", "the cat", "kitten", "baking dough"]:
    print(f"Query: {query!r}")
    results = index.search(query=query, k=3)
    if not results:
        print(" (no matches)")
    for i, score in results:
        print(f"\t {score:.3f} {DOCS[i]}")

    print()
