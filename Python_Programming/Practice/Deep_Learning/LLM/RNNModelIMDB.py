#####################################################
# Step 1 : Improt required libraries
#####################################################

from pickletools import optimize

from matplotlib import units
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, SimpleRNN, Dense

#####################################################
# Step 2 : Configuration of Values
#####################################################

VOCAB_SIZE = 10000      # consider most frequent 10000 unique words
MAX_LEN = 100           # consider maximum 200 words from reviews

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
    reverse_word_index[index+3] = word

#####################################################
# Step 6 : Function to decode the review (no. to word)
#####################################################

def DecodeReview(encoded_review):
    words = []

    for number in encoded_review:
        if number >=3 :     # ignore first 3
            word = reverse_word_index.get(number,"?")
            words.append(word)

    return " ".join(words)          # join the list of words

#####################################################
# Step 7 : Display sample review
#####################################################


print("-"*40)
print("----------Sample Reviews ------------")
print("-"*40)

for i in range(3,7):
    review = DecodeReview(X_train[i])

    print("-"*40)

    print("Review number : ",i+1)
    print("Review : ")
    print(review)

    print("-"*40)

    if Y_train[i] == 1:
        print("Sentiment : Positive")
    else:
        print("Sentiment : Negative")

#####################################################
# Step 8 : Padding
#####################################################

X_train_padded = pad_sequences(
    X_train,
    maxlen = MAX_LEN
)

X_test_padded = pad_sequences(
    X_test,
    maxlen = MAX_LEN
)

print("Training data shape : ",X_train_padded.shape)
print("Testing data shape : ",X_test_padded.shape)

#####################################################
# Step 9 : Create LSTM model
#####################################################

model = Sequential()

model.add(
    Embedding(
        input_dim=VOCAB_SIZE,
        output_dim=32       # each word represented in 32 values
    )
)

model.add(
    Simple_RNN(
        units = 32          # Size of LSTM hidden state
    )
)

model.add(
    Dense(
        units=1,        # 1 output
        activation="sigmoid"    # used to produce probability
    )
)

# Project Architecture
# Review -> Embedding -> LSTM -> Dense -> sigmoid -> Positive/Negative

#####################################################
# Step 10 : Compile the model
#####################################################

model.compile(
    optimizer = "adam",  # algoritm to update weights
    loss = "binary_crossentropy",       # Loss Function
    metrics = ["accuracy"]              # measure classification accuracy
)

print("Model compiled successfully")

#####################################################
# Build the model
#####################################################

model.build(input_shape = (None, MAX_LEN))

#####################################################
# Step 11 : Train the model
#####################################################

print("Model training")

model.fit(
    X_train_padded,     # Input training
    Y_train,            # Actual sentiment labels
    epochs = 3,         # Complete dataset gets processes 3 times
    batch_size=64,       # Process 64 reviews in one batch 
    validation_split = 0.2  # use 20% training for validation     
)

print("Model training gets completed")

#####################################################
# Step 12 : Evaluate the model
#####################################################

accuracy = model.evaluate(
    X_test_padded,      # testing reviews
    Y_test,              # Actual testing labels
    verbose = 0         # Don't dispaly the progress bar
    )

print("Testing accuracy : ",accuracy)

#####################################################
# Step 13 : Predict the review
#####################################################

TEST_REVIEW_NUMBER = 0

original_review = X_test[TEST_REVIEW_NUMBER]
decoded_review = DecodeReview(original_review)

print("Review given to the model : ")
print(decoded_review)

#####################################################
# Step 14 :  get actual sentiment
#####################################################

actual_value = Y_test[TEST_REVIEW_NUMBER]

if actual_value == 1:
    actual_sentiment = "POSITIVE"
else:
    actual_sentiment = "NEGATIVE"

print("Actual Sentiment : ",actual_sentiment)

#####################################################
# Step 15 : Predict the sentiment
#####################################################

review_for_prediction = X_test_padded[TEST_REVIEW_NUMBER : TEST_REVIEW_NUMBER +1]

model.predict(
    review_for_prediction,
    verbose = 0
)

probability = prediction[0][0]

if probability >= 0.5:
    predicted_sentiment = "POSITIVE"
else:
    predicted_sentiment = "NEGATIVE"

print("Final Result")

print("-"*40)

print("Prediction Probabily : ",probability)
print("Actual sentiment : ",actual_sentiment)
print("Predicted sentiment : ",predicted_sentiment)

print("-"*40)