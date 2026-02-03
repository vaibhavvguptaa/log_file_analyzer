import csv
from parser import parse_log_line
from analyzer import analyze_logs

def main():
    parsed_logs = []

    with open("data/app.log") as file:
        for line in file:
            parsed = parse_log_line(line.strip())
            if parsed:
                parsed_logs.append(parsed)

    results = analyze_logs(parsed_logs)

    print("Log Summary:")
    print(results)

    with open("output/summary.csv", "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Metric", "Value"])
        for level, count in results["levels"].items():
            writer.writerow([f"{level}_count", count])

        writer.writerow(["Busiest Hour", results["busiest_hour"]])

if __name__ == "__main__":
    main()
