import json
import random
import uuid
from pathlib import Path
from datetime import datetime, timedelta


OUTPUT_PATH = Path("data/processed_logs/structured_logs.json")

pipelines = [
    "orders_etl",
    "customer_etl",
    "inventory_etl",
    "payments_etl",
]

stages = [
    "ingestion",
    "transformation",
    "aggregation",
]

errors = [
    ("SparkExecutor", "Executor memory exceeded during join"),
    ("JDBC", "JDBC connection timeout while writing results"),
    ("Kafka", "Kafka consumer offset error"),
    ("Delta", "Schema mismatch detected in Delta table"),
    ("SparkShuffle", "Shuffle fetch failed due to missing partition"),
    ("SparkExecutor", "Executor lost due to container killed by YARN"),
    ("SparkSQL", "Broadcast join threshold exceeded"),
    ("SparkIO", "File not found while reading parquet dataset"),
]


def generate_logs(num_logs=50):

    logs = []

    base_time = datetime.now()

    for i in range(num_logs):

        error_type, error_message = random.choice(errors)

        log = {
            "log_id": str(uuid.uuid4()),
            "timestamp": str(base_time - timedelta(minutes=i)),
            "pipeline_name": random.choice(pipelines),
            "job_id": f"job_{random.randint(1000,9999)}",
            "cluster_id": f"cluster_{random.randint(1,50)}",
            "stage": random.choice(stages),
            "error_type": error_type,
            "error_message": error_message,
            "severity": "ERROR",
        }

        logs.append(log)

    with open(OUTPUT_PATH, "w") as f:
        json.dump(logs, f, indent=2)

    print(f"Generated {num_logs} logs")


if __name__ == "__main__":
    generate_logs()