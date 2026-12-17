from transformers import AutoTokenizer 

# Load pretrained tokenizer
tokenizer = AutoTokenizer.from_pretrained("gpt2")

# Input sentence
sentence = "Python is easy programming language I love it"

# Convert the sentence into tokens
tokens = tokenizer.tokenize(sentence)

token_ids = tokenizer.encode(
    sentence,
    add_special_tokens = False,
)

# convert token ids back to text

decoded = tokenizer.decode(token_ids)

print("Original sentence : ",sentence)

print("Tokens : ",tokens)

print("Token IDs : ",token_ids)

print("Decoded sentence : ",decoded)