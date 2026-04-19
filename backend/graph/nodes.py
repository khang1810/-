def detect_intent(state):
    text = state["input"]

    if "error" in text:
        return {**state, "intent": "analyze_error"}
    return {**state, "intent": "unknown"}


def analyze_error(state):
    log = state["input"]

    # mock logic
    if "404" in log:
        result = "Endpoint not found"
    else:
        result = "Unknown error"

    return {**state, "result": result}