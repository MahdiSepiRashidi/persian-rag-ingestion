import sys
# Use r"" for raw strings to avoid errors with backslashes in Windows paths
sys.path.append(r"D:\Projects\Mayak\data ingestion\data_ingestion")

import pandas as pd
import time
# You may need to install this: pip install tqdm
from tqdm import tqdm 
from dependencies import get_vector_page_repository 

def run_evaluation():
    # 1. Load Data
    try:
        data = pd.read_excel("evaluation/dataset.xlsx", header=0)
        # Ensure index alignment isn't an issue, stick to sequential access
        print(f"Loaded {len(data)} test queries.")
    except FileNotFoundError:
        print("Error: 'evaluation/dataset.xlsx' not found.")
        return

    repo = get_vector_page_repository()
    
    # List to store detailed results for the report
    report_data = []
    
    hits = 0
    total = 0
    
    print("Starting evaluation...")
    
    # 2. Iterate with a progress bar
    # using data.to_dict('records') is often faster/cleaner than iterrows
    for row in tqdm(data.to_dict('records'), desc="Processing Queries"):
        query = row.get("query")
        expected_page_id = row.get("page_id")
        
        if not query or not expected_page_id:
            continue # Skip empty rows
            
        total += 1
        
        # Execute Retrieval
        start_time = time.time()
        page_list = repo.get_by_query("evaluation", query)
        latency = time.time() - start_time
        
        # Extract retrieved IDs
        retrieved_ids = [page.object_id for page in page_list]

        
        # Check for Hit
        is_hit = expected_page_id in retrieved_ids[:3]
        
        if is_hit:
            hits += 1
            
        # 3. Collect Data for Report
        report_data.append({
            "query": query,
            "expected_id": expected_page_id,
            "is_hit": is_hit,
            "retrieved_ids": str(retrieved_ids), # Convert list to string for CSV compatibility
            "top_1_id": retrieved_ids[0] if retrieved_ids else None, # Useful to see what was #1
            "num_retrieved": len(retrieved_ids),
            "latency_seconds": round(latency, 4)
        })
        if total % 5 == 0:
            time.sleep(60)

    # 4. Final Calculations
    hit_rate = (hits / total) * 100 if total > 0 else 0
    
    # 5. Output Summary to Console
    print("\n" + "="*30)
    print("EVALUATION REPORT SUMMARY")
    print("="*30)
    print(f"Total Queries:    {total}")
    print(f"Correct Hits:     {hits}")
    print(f"Misses:           {total - hits}")
    print(f"Hit Rate:         {hit_rate:.2f}%")
    print("="*30)

    # 6. Save Detailed Report to File
    report_df = pd.DataFrame(report_data)
    output_filename = "evaluation/evaluation_report.csv"
    report_df.to_csv(output_filename, index=False)
    print(f"\nDetailed report saved to: {output_filename}")

if __name__ == "__main__":
    run_evaluation()