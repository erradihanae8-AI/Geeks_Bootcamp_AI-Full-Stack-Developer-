def check_clarification(extraction):

    categories_requiring_order_id = [
        "order_status",
        "return_request",
        "refund_status"
    ]

    # Check missing order ID
    if (
        extraction.category in categories_requiring_order_id
        and not extraction.order_id
    ):
        return "Could you please provide your order ID?"

    # Check missing payment details
    if (
        extraction.category == "payment_issue"
        and not extraction.issue_details
    ):
        return "Could you please describe your payment problem?"

    return None