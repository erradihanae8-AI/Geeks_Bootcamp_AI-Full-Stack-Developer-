from llm_service import extract_information
from support_service import check_clarification

def main():

    print("=" * 50)
    print("       CUSTOMER SUPPORT CHATBOT")
    print("             Powered by Groq")
    print("=" * 50)

    choice = input(
        "\nEnable conversation history? (yes/no): "
    ).strip().lower()

    use_history = choice in ["yes", "y"]

    history = []

    print("\nChatbot is ready!")
    print("Type 'exit' to stop the conversation.\n")

    while True:

        user_message = input("Customer: ").strip()

        if user_message.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        if not user_message:
            print("Please enter a message.")
            continue

        try:

            # Extract information using Groq
            result = extract_information(
                user_message,
                history if use_history else None
            )

            # Check whether clarification is needed
            clarification = check_clarification(result)

            print("\nExtracted information:")
            print(result.model_dump_json(indent=4))

            if clarification:
                assistant_message = clarification
            else:
                assistant_message = (
                    "Thank you! Your information has been received."
                )

            print("\nChatbot:", assistant_message)

            # Save conversation if history is enabled
            if use_history:

                history.append({
                    "role": "user",
                    "content": user_message
                })

                history.append({
                    "role": "assistant",
                    "content": assistant_message
                })

            print("\n" + "-" * 50 + "\n")

        except Exception as error:

            print("\nAn error occurred:")
            print(error)

if __name__ == "__main__":
    main()