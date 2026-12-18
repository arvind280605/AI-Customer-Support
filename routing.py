
def billing_support(message):
    return "Billing Team: We will help you with your payment or refund issue."


def technical_support(message):
    return "Technical Team: We will help you resolve your technical issue."


def general_support(message):
    return "General Team: We will assist you with your enquiry."


def route_customer_query(message):
    query = message.lower()

    if any(word in query for word in ["payment", "refund", "bill", "charged"]):
        return billing_support(message)

    elif any(word in query for word in ["error", "login", "crash", "not working"]):
        return technical_support(message)

    else:
        return general_support(message)


if __name__ == "__main__":
    customer_query = input("Enter your customer query: ")

    result = route_customer_query(customer_query)

    print("\n--- Routing Result ---")
    print(result)
