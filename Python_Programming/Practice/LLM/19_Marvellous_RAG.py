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

# create prompt for LLM
prompt = f"""
    Answer the question using only the given context. 

    Context: {context}
    Question: {query}

If the answer is not available in context,
say information not available.
"""

# send the context and question to LLM (ollama) (llama)for answer
response = chat(
    model="llama3.2:1b",
    messages=[{
        "role": "user",
        "content": prompt
    }]
)

answer = response.message.content

print("Marvellous GenAI : RAG Answer : ")
print(answer)