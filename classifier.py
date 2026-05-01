def classify(text):
    text = text.lower()

    if any(k in text for k in ["error","fail","not working","down","bug"]):
        return "bug", 0.9

    if any(k in text for k in ["feature","add","improve","request"]):
        return "feature_request", 0.85

    if any(k in text for k in ["payment","login","account","refund","access"]):
        return "product_issue", 0.8

    return "invalid", 0.5