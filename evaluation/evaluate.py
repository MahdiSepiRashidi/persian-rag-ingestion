import argparse
import os
import sys
import time
from pathlib import Path

import pandas as pd
from tqdm import tqdm

EVALUATION_DIR = Path(__file__).resolve().parent
REPO_ROOT = EVALUATION_DIR.parent
sys.path.insert(0, str(REPO_ROOT))

from dependencies import get_vector_page_repository  # noqa: E402

TENANT = "evaluation"


def run_evaluation(throttle_seconds: float) -> None:
    dataset_path = EVALUATION_DIR / "dataset.xlsx"
    report_path = EVALUATION_DIR / "evaluation_report.csv"

    # 1. Load Data
    try:
        data = pd.read_excel(dataset_path, header=0)
        print(f"Loaded {len(data)} test queries.")
    except FileNotFoundError:
        print(f"Error: '{dataset_path}' not found.")
        return

    repo = get_vector_page_repository()

    # List to store detailed results for the report
    report_data = []

    hits = 0
    total = 0

    print("Starting evaluation...")

    # 2. Iterate with a progress bar
    for row in tqdm(data.to_dict("records"), desc="Processing Queries"):
        query = row.get("query")
        expected_page_id = row.get("page_id")

        if not query or not expected_page_id:
            continue  # Skip empty rows

        total += 1

        # Execute Retrieval
        start_time = time.time()
        page_list = repo.get_by_query(TENANT, query)
        latency = time.time() - start_time

        # Extract retrieved IDs
        retrieved_ids = [page.object_id for page in page_list]

        # Check for Hit
        is_hit = expected_page_id in retrieved_ids[:3]

        if is_hit:
            hits += 1

        # 3. Collect Data for Report
        report_data.append(
            {
                "query": query,
                "expected_id": expected_page_id,
                "is_hit": is_hit,
                "retrieved_ids": str(retrieved_ids),
                "top_1_id": retrieved_ids[0] if retrieved_ids else None,
                "num_retrieved": len(retrieved_ids),
                "latency_seconds": round(latency, 4),
            }
        )
        if throttle_seconds > 0 and total % 5 == 0:
            time.sleep(throttle_seconds)

    # 4. Final Calculations
    hit_rate = (hits / total) * 100 if total > 0 else 0

    # 5. Output Summary to Console
    print("\n" + "=" * 30)
    print("EVALUATION REPORT SUMMARY")
    print("=" * 30)
    print(f"Total Queries:    {total}")
    print(f"Correct Hits:     {hits}")
    print(f"Misses:           {total - hits}")
    print(f"Hit Rate:         {hit_rate:.2f}%")
    print("=" * 30)

    # 6. Save Detailed Report to File
    report_df = pd.DataFrame(report_data)
    report_df.to_csv(report_path, index=False)
    print(f"\nDetailed report saved to: {report_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Evaluate retrieval hit@3 on the Persian query set."
    )
    parser.add_argument(
        "--throttle-seconds",
        type=float,
        default=float(os.getenv("EVALUATION_THROTTLE_SECONDS", "60")),
        help="Pause between batches of 5 queries to respect API rate limits (default: 60).",
    )
    args = parser.parse_args()
    run_evaluation(args.throttle_seconds)
