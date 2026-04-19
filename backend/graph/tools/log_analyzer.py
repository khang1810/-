def parse_log(log: str):
    if "timeout" in log:
        return "Service timeout issue"
    return "Generic log"