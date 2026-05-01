def detect_risk(text):
    risk_words = ["fraud","stolen","hacked","identity","unauthorized","security"]
    return any(word in text for word in risk_words)


def get_product_area(text):
    if "visa" in text or "payment" in text:
        return "payments"
    if "login" in text or "account" in text:
        return "authentication"
    if "test" in text or "assessment" in text:
        return "assessments"
    if "api" in text:
        return "developer_api"
    return "general"