import chromadb
# https://docs.trychroma.com/docs/overview/getting-started

# create  chroma client
chroma_client = chromadb.Client()

# create collection
collection = "test_collection"


collection = chroma_client.get_or_create_collection(name=collection)


# define text documents
documents = [
    {"id": "doc1", "text": "This is a document about pineapple"},
    {"id": "doc2", "text": "This is a document about oranges"},
    {"id": "doc3", "text": "This is a document about bananas"}
]

# documents into collection
for doc in documents:
    collection.upsert(ids=doc["id"], documents=doc["text"])

# define a query text
query_text = "This is a query document about hawaii"

# query collection for similar documents
results = collection.query(query_texts=query_text, n_results=3)


print(results)
