import torch

from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

# Pretrained model name
model_name = "distilgpt2"

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Load pretrained language model
model = AutoModelForCausalLM.from_pretrained(model_name)

# Input sentence
sentence = "India is my country"

# convert text into PyTorch tensors
inputs = tokenizer(
    sentence,
    return_tensors = "pt"
)

# Extract token ID
token_IDs = inputs["input_ids"]

# Access the input embedding layer
embedding_layer = model.get_input_embeddings()

# Retrieve the embeddng vectors 
embeddings = embedding_layer(token_IDs)

print("Input Snetence : ",sentence)

print("Token IDs : ")
print(token_IDs)

print("Embedding shape : ")
print(embeddings.shape)

print("First token embedding : ")
print(embeddings[0,0, : 10])