#####################################################
# Step 1 : Improt required libraries
#####################################################

from tensorflow.keras.datasets import imdb
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
from tensorflow.keras.preprocessing.sequence import pad_sequences

#####################################################
# Step 2 : Configuration of Values
#####################################################

VOCAB_SIZE = 10000      # consider most frequent 10000 unique words
MAX_LEN = 200           # consider maximum 200 words from reviews

#####################################################
# Step 3 : Load the IMDB database (Internet movie Database)
#####################################################

print("-"*40)
print("Movie review Sentiment Analysis using LSTM")
print("-"*40)

print("Loading the database...")

(X_train,Y_train), (X_test,Y_test) = imdb.load_data(num_words = VOCAB_SIZE)

print("IMDB dataset loaded successfully")

print("Number of training reviews : ",len(X_train))
print("Number of testing reviews : ",len(X_test))
#####################################################
#   X_train         Reviews used for training
#   Y_train         Actual sentiment of training
#   X_test          Reviews used for testing
#   Y_test          Actual sentiment of testing

# Sentiments:
# 0 -> Negative sentiment
# 1 -> Positive sentiment
#####################################################

#####################################################
#   Step 4 : Load the word dictionary
#####################################################

word_index = imdb.get_word_index()

# Dictionary containsmapping of word and its corresponding number
# drishyam is good movie        -> (20,56,78,43)
# 20 : drishyam
# 56 : is
# 78 : good 
# 43 : movie

#####################################################
# Step 5 : Create reverse dictionary
#####################################################

reserve_word_index = {}

for word,index in word_index.items():
    reserve_word_index[index+3] = word