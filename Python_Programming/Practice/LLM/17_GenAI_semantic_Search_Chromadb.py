import chromadb
from sentence_transformers import SentenceTransformer
from sentence_transformers import util

# Load pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Knowledge Base

documents = [
    "Python is used for machine learning",
    "Java is used for enterprise applications",
    "SQL is used to manage databases",
    "HTML is used to create web pages",
    "TensorFlow is used for Deep Learning"
]

# generate document embedding
document_embedding = model.encode(documents,convert_to_tensor=True)

#creat chromadb client 
client = chromadb.PersistentClient(path ="./MarvellousDB")

# creat collection
collection = client.get_or_create_collection(
    name = "marvellous_knowledge",
    configuration={"hnsw" : {"space":"cosine"}}
    )   # hnsw : Hierarchical Navigable Small World

# Store Documents and embeddings
collection.upsert(
    ids=["doc1","doc2","doc3","doc4","doc5"],
    documents=documents,
    embeddings=document_embedding.tolist(),
)

print("Total Documents : ",collection.count())

#Accept question
query = input("Enter your question : ")

# generate document embedding
query_embedding = model.encode(query,convert_to_tensor=True)

# Calculate cosine similarity
scores = util.cos_sim(query_embedding,document_embedding)[0]

# Find top 2 matching documents
top_result = scores.topk(2)

print("Top 2 Relevant Documents : ")

for index in top_result.indices:
    print(documents[index.item()])