import re
from datetime import datetime

LOG_PATTERN = r"(?P<timestamp>[\d\-:\s]+)\s(?P<level>INFO|ERROR|WARNING)\s(?P<message>.+)"

def parse_log_line(line: str):
    match = re.match(LOG_PATTERN, line)
    if not match:
        return None

    data = match.groupdict()
    data["timestamp"] = datetime.strptime(
        data["timestamp"], "%Y-%m-%d %H:%M:%S"
    )
    return data
