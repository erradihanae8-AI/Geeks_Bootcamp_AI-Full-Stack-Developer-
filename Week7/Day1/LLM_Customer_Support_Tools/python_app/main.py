
from llm_service import chat_with_assistant


def main():

    print("=" * 55)
    print("          CUSTOMER SUPPORT CHATBOT")
   
    print("=" * 55)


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
            result = chat_with_assistant(user_message)

            answer = result["answer"]

            print("\nChatbot:", answer)

            # Display metrics
            print("\n========== AGENT METRICS ==========")
            print("Status:", result["status"])
            print("Stop reason:", result["stop_reason"])
            print("Model Calls:", result["model_calls"])
            print("Tool Calls:", result["tool_calls"])

            # Display execution trace
            print("\n========== EXECUTION TRACE ==========")

            for event in result["trace"]:

                if event["event"] == "model_response":
                    print(
                        f"Model Call {event['model_call']}: "
                        f"Requested tools = {event['requested_tools']}"
                    )

                elif event["event"] == "tool_execution":
                    print("Tool:", event["tool_name"])
                    print("Arguments:", event["arguments"])
                    print("Result:", event["result"])

            print("\n" + "-" * 55 + "\n")

        except Exception as error:
            print("\nAn error occurred:", error)


if __name__ == "__main__":
    main()
