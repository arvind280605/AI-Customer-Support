
def identify_issue(customer_message):
    message = customer_message.lower()

    if "refund" in message or "payment" in message:
        return "Billing Issue"
    elif "login" in message or "password" in message:
        return "Account Access Issue"
    elif "not working" in message or "error" in message:
        return "Technical Issue"
    else:
        return "General Enquiry"


def generate_solution(issue):
    solutions = {
        "Billing Issue": "Please check your payment or refund status.",
        "Account Access Issue": "Please reset your password and try again.",
        "Technical Issue": "Please restart the application and try again.",
        "General Enquiry": "Our support team will assist you shortly."
    }

    return solutions[issue]


def prompt_chaining(customer_message):
    issue = identify_issue(customer_message)
    solution = generate_solution(issue)

    return {
        "identified_issue": issue,
        "suggested_solution": solution
    }


if __name__ == "__main__":
    query = input("Enter your customer complaint: ")

    result = prompt_chaining(query)

    print("\n--- Prompt Chaining Result ---")
    print("Identified Issue:", result["identified_issue"])
    print("Suggested Solution:", result["suggested_solution"])
