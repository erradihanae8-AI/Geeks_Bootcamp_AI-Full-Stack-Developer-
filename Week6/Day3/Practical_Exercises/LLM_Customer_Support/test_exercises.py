from pydantic import ValidationError

from schemas import SupportExtraction
from llm_service import extract_information
from support_service import check_clarification

def print_result(message, result):

    print("\nCustomer:", message)

    print("Extracted information:")
    print(result.model_dump_json(indent=4))

    clarification = check_clarification(result)

    if clarification:
        print("Chatbot:", clarification)
    else:
        print("Chatbot: Information received.")

# ==========================================
# EXERCISE 1: Improve category definitions
# ==========================================

def exercise_1():

    print("\n========== EXERCISE 1 ==========")

    messages = [
        "Can I return an order that is still being delivered?",
        "My refund has not arrived yet.",
        "Where is my package?"
    ]

    for message in messages:

        result = extract_information(message)

        print_result(message, result)

# ==========================================
# EXERCISE 2: Add payment_issue
# ==========================================

def exercise_2():

    print("\n========== EXERCISE 2 ==========")

    messages = [
        "My credit card payment was declined.",
        "I paid with PayPal but the transaction failed.",
        "My payment was processed twice."
    ]

    for message in messages:

        result = extract_information(message)

        print_result(message, result)

# ==========================================
# EXERCISE 3: Pydantic validation
# ==========================================

def exercise_3():

    print("\n========== EXERCISE 3 ==========")

    try:

        invalid_data = {
            "category": "order_status",
            "order_id": "A104",
            "issue_details": None,
            "payment_method": None,
            "approved": True
        }

        result = SupportExtraction.model_validate(
            invalid_data
        )

        print(result)

    except ValidationError as error:

        print("Validation error detected!")
        print(error)

# ==========================================
# EXERCISE 4: Missing order ID
# ==========================================

def exercise_4():

    print("\n========== EXERCISE 4 ==========")

    message = "My package is late."

    result = extract_information(message)

    print_result(message, result)

# ==========================================
# EXERCISE 5: Conversation history
# ==========================================

def exercise_5():

    print("\n========== EXERCISE 5 ==========")

    previous_message = "My package is late."
    current_message = "A104"

    # Test 1: Without history
    print("\n--- WITHOUT HISTORY ---")

    result_without_history = extract_information(
        current_message
    )

    print_result(
        current_message,
        result_without_history
    )

    # Test 2: With history
    print("\n--- WITH HISTORY ---")

    history = [
        {
            "role": "user",
            "content": previous_message
        },
        {
            "role": "assistant",
            "content": "Could you please provide your order ID?"
        }
    ]

    result_with_history = extract_information(
        current_message,
        history
    )

    print_result(
        current_message,
        result_with_history
    )

# ==========================================
# RUN ALL EXERCISES
# ==========================================

if __name__ == "__main__":

    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()