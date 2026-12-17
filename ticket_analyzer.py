
import re


def analyze_ticket(message):
    text = message.lower()

    # 1. Categorize the ticket
    if any(word in text for word in [
        "api", "endpoint", "401", "403", "404", "500",
        "request", "integration"
    ]):
        category = "API / Integration"

    elif any(word in text for word in [
        "login", "password", "sign in", "authentication"
    ]):
        category = "Account / Login"

    elif any(word in text for word in [
        "payment", "billing", "invoice", "subscription"
    ]):
        category = "Billing"

    elif any(word in text for word in [
        "slow", "crash", "error", "not working", "failed"
    ]):
        category = "Technical Issue"

    else:
        category = "General Support"

    # 2. Assign priority
    if any(word in text for word in [
        "critical", "outage", "down", "all users", "urgent"
    ]):
        priority = "High"

    elif any(word in text for word in [
        "error", "failed", "not working", "unable"
    ]):
        priority = "Medium"

    else:
        priority = "Low"

    # 3. Detect HTTP status codes
    status_codes = re.findall(r"\b[1-5][0-9]{2}\b", text)

    # 4. Troubleshooting suggestions
    suggestions = {
        "API / Integration": [
            "Verify the API endpoint URL.",
            "Check authentication credentials and permissions.",
            "Inspect the HTTP status code and response body.",
            "Verify request headers and payload format."
        ],

        "Account / Login": [
            "Verify the registered email address.",
            "Check whether the account is active.",
            "Review password and authentication settings."
        ],

        "Billing": [
            "Check subscription and payment status.",
            "Verify invoice details.",
            "Review the payment transaction history."
        ],

        "Technical Issue": [
            "Try reproducing the reported issue.",
            "Check application logs.",
            "Identify the steps that trigger the error."
        ],

        "General Support": [
            "Collect additional details from the customer.",
            "Ask for the exact steps to reproduce the issue."
        ]
    }

    # 5. Generate customer response draft
    response = (
        "Hello,\n\n"
        "Thank you for contacting our support team. "
        f"We are reviewing your {category.lower()} concern. "
        "Our team will investigate and share the next steps "
        "with you.\n\n"
        "Regards,\n"
        "Support Team"
    )

    return {
        "category": category,
        "priority": priority,
        "status_codes": status_codes,
        "suggestions": suggestions[category],
        "draft_response": response
    }
