from collections import Counter

def analyze_logs(parsed_logs):
    levels = Counter()
    errors = Counter()
    hours = Counter()

    for log in parsed_logs:
        levels[log["level"]] += 1
        hours[log["timestamp"].hour] += 1

        if log["level"] == "ERROR":
            errors[log["message"]] += 1

    return {
        "levels": levels,
        "errors": errors,
        "busiest_hour": hours.most_common(1)[0]
    }
