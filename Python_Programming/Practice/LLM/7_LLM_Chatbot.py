from ollama import chat

messages = [
    {
        "role" : "system",
        "content" : "You are a python programming teacher"
    }
]

print("Marvellous Python tutor")

print("Type exit to stop")

while True:
    # accept us input
    print("-"*40)
    question = input("\nYou : ").strip()

    if question.lower() == "exit":
        print("Thank you for using Marvellous Bot")
        break

    # ignore empty line
    if not question:
        continue

    messages.append(
        {
            "role" : "user",
            "content" : question
        }
    )

    response = chat(
        model = "llama3.2:1b",
        messages = messages
    )

    answer = response.message.content

    print("Marvellous AI : ",answer)

    messages.append({
        "role" : "assistant",
        "content" : answer
    })