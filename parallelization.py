
from concurrent.futures import ThreadPoolExecutor


def check_urgency(message):
    urgent_words = ["urgent", "immediately", "emergency", "asap"]

    if any(word in message.lower() for word in urgent_words):
        return "High Priority"
    return "Normal Priority"


def analyze_sentiment(message):
    negative_words = ["angry", "bad", "poor", "disappointed", "worst"]

    if any(word in message.lower() for word in negative_words):
        return "Negative Sentiment"
    return "Neutral or Positive Sentiment"


def summarize_complaint(message):
    return "Complaint Summary: " + message[:60]


def parallelize_customer_analysis(message):
    with ThreadPoolExecutor() as executor:
        urgency = executor.submit(check_urgency, message)
        sentiment = executor.submit(analyze_sentiment, message)
        summary = executor.submit(summarize_complaint, message)

        return {
            "urgency": urgency.result(),
            "sentiment": sentiment.result(),
            "summary": summary.result()
        }


if __name__ == "__main__":
    customer_message = input("Enter customer complaint: ")

    results = parallelize_customer_analysis(customer_message)

    print("\n--- Parallelization Result ---")
    print("Urgency:", results["urgency"])
    print("Sentiment:", results["sentiment"])
    print("Summary:", results["summary"])
