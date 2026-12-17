
from ticket_analyzer import analyze_ticket


def test_api_ticket_category():
    result = analyze_ticket("Our API endpoint is returning error 500")
    assert result["category"] == "API / Integration"


def test_login_ticket_category():
    result = analyze_ticket("I cannot login to my account")
    assert result["category"] == "Account / Login"


def test_billing_ticket_category():
    result = analyze_ticket("My subscription payment failed")
    assert result["category"] == "Billing"


def test_high_priority_ticket():
    result = analyze_ticket("Critical outage: service is down")
    assert result["priority"] == "High"


def test_medium_priority_ticket():
    result = analyze_ticket("The application is not working")
    assert result["priority"] == "Medium"


def test_low_priority_ticket():
    result = analyze_ticket("I have a question about the product")
    assert result["priority"] == "Low"


def test_http_status_code_detection():
    result = analyze_ticket("API returned error 500")
    assert "500" in result["status_codes"]


def test_troubleshooting_suggestions():
    result = analyze_ticket("API request failed with error 401")
    assert len(result["suggestions"]) > 0


def test_customer_response_generation():
    result = analyze_ticket("I cannot login")
    assert "Support Team" in result["draft_response"]
