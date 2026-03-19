import json
import uuid
from pathlib import Path


RAW_LOG_PATH = Path("data/raw_logs/databricks_logs.txt")
OUTPUT_PATH = Path("data/processed_logs/structured_logs.json")


def parse_log_line(line: str):
    parts = line.strip().split(" ", 7)

    timestamp = parts[0] + " " + parts[1]
    severity = parts[2]
    pipeline_name = parts[3]
    job_id = parts[4]
    cluster_id = parts[5]
    stage = parts[6]

    remainder = parts[7].split(" ", 1)
    error_type = remainder[0]
    error_message = remainder[1]

    return {
        "log_id": str(uuid.uuid4()),
        "timestamp": timestamp,
        "pipeline_name": pipeline_name,
        "job_id": job_id,
        "cluster_id": cluster_id,
        "stage": stage,
        "error_type": error_type,
        "error_message": error_message,
        "severity": severity,
    }


def parse_logs():
    structured_logs = []

    with open(RAW_LOG_PATH, "r") as file:
        for line in file:
            structured_logs.append(parse_log_line(line))

    with open(OUTPUT_PATH, "w") as outfile:
        json.dump(structured_logs, outfile, indent=2)

    print(f"Parsed {len(structured_logs)} logs → saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    parse_logs()