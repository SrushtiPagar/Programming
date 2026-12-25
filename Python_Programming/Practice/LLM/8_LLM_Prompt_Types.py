from ollama import chat

# select the Local LLM
Model = "llama3.2:1b"

# Define prompts
prompts = [
    "Explain recurssion",

    "Explain recurssion in python in 3 simple points",
    
    """You are experienced python teacher
    Explain recussion for beginner.
    Give one simple example."""
    
    """Convert programming languages to uppercase.
    Example 1 : 
    Input : python
    Output : PYTHON

    Example 2 : 
    Input : java
    Output : JAVA
    
    Input : javascript
    Output : """
]

# Execute every prompt
for index,prompt in enumerate(prompts, start=1):
    print("-"*40)
    print("prompt number : ",index)
    print("Input prompt",prompt)

    response = chat(
        model = Model,
        messages = [
        {
            "role" : "user",
            "content" : prompt
        }
    ]
    )

    print("\nResponse from LLM is : ")
    print(response.message.content)