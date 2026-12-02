
from llm_service import chat_with_assistant

def main():

    print("=" * 55)
    print("          CUSTOMER SUPPORT CHATBOT")
    print("              Powered by Groq")
    print("=" * 55)

    history = []

    print("\nChatbot is ready!")
    print("Type 'exit' to stop.\n")

    while True:

        user_message = input("Customer: ").strip()

        if user_message.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        if not user_message:
            print("Please enter a message.")
            continue

        try:
            answer, tool_results = chat_with_assistant(
                user_message,
                history
            )

            print("\nChatbot:", answer)

            # Save conversation history
            history.append({
                "role": "user",
                "content": user_message
            })

            history.append({
                "role": "assistant",
                "content": answer
            })

            print("\n" + "-" * 55 + "\n")

        except Exception as error:
            print("\nAn error occurred:", error)

if __name__ == "__main__":
    main()