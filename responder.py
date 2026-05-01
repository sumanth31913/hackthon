def generate_response(context, escalate, request_type):
    
    if escalate:
        return "This issue is sensitive and has been escalated to a human support agent."

    if request_type == "invalid":
        return "This request is outside support scope."

    return f"According to support documentation: {context.strip()}"