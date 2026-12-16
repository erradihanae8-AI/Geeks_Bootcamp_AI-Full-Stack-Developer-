
from retrieval import search_chunks

queries = [
    "return window after delivery",
    "refund processing approved item",
    "damaged item photos",
    "delayed delivery support",
]

for query in queries:
    print("QUERY:", query)

    for match in search_chunks(query):
        print(match["section"], match["keyword_score"])

    print()