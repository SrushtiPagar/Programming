# ht = tanh(Wx * Xt + Wh * ht-1 + b)

# Xt        input at time step t                        Current input
# Wx        weight for input at time step t             Weight for current input
# Wh        weight for hidden state at time step t-1    Weight for previous hidden state
# ht-1      hidden state at time step t-1               Previous hidden state
# b         bias                                
# tanh      activation function (-1 to 1)
# ht        New hidden state at time step t              Updated hidden state

import numpy as np

def sigmoid(x):                     # 0 to 1 output
    return 1 / (1 + np.exp(-x)) 

def MarvellousRNNPredictions():
    print("Calculations of RNN")

    # food was not good
    # 1    2   5   3
    inputs = [1,2,5,3]

    hidden_state = 0

    # RNN parameters
    Wx = 0.5
    Wh = 0.8
    bias = 0.1

    for time_step, x in enumerate(inputs):
        previous_hidden_state = hidden_state

        weighted_input = Wx * x
        weighted_memory = Wh * previous_hidden_state

        total = weighted_input + weighted_memory + bias

        hidden_state = np.tanh(total)  # Activation function

        print("TimeStep : ",time_step+1)
        print("Input : ",x)
        print("Hidden state : ",hidden_state)
        print("-"*50)

    print("Final hidden state : ",hidden_state)
    print("-"*50)


def main():
    MarvellousRNNPredictions()

if(__name__ == "__main__"):
    main()