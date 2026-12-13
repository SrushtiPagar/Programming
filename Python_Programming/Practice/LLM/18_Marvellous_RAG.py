# TO Run this code we have to run first 17_GenAI wala code

import chromadb
from sentence_transformers import SentenceTransformer
from sentence_transformers import util
from ollama import chat

# Load pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# connect to existing chromadb client
client = chromadb.PersistentClient(path ="./MarvellousDB")

collection = client.get_or_create_collection(name = "marvellous_knowledge")


#Accept question
query = input("Enter your question : ")

# generate document embedding
query_embedding = model.encode(query,convert_to_tensor=True)

# Retrieve top 3 results
results = collection.query(query_embeddings=[query_embedding.tolist()],n_results = 2)

# Create context from retrieved documents
documents = results['documents'][0]

context = "\n".join(documents)

print("Retrieved Context : ")
print(context)

