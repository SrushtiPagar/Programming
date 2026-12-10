from sentence_transformers import SentenceTransformer
from sentence_transformers import util

# Load pretrained embedding model
model = SentenceTransformer("all-miniLLM-L6-v2")


sentence1 ="Python is a programming language",
sentence2 = "Python is used for data science",
#sentence2 = "Python is used for Software Development",


embedding1 = model.encode(sentence1,convert_to_tensor=True)
embedding2 = model.encode(sentence2,convert_to_tensor=True)

# Calculate cosine similarity
similarity = util.cos_sim(embedding1,embedding2)

print("Senstence 1 : ",sentence1)
print("Sentence 2  : ",sentence2)

print("Cosine similarity : ")
print(similarity.item)