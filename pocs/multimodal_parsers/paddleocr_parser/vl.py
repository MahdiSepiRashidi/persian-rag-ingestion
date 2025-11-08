import os
from paddleocr import PaddleOCRVL

# --- 1. Configuration ---

# TODO: Change this to the path of your Farsi PDF
PDF_FILE = "pocs/paddleocr_parser/page_1.png" 

# Directory where all results will be saved
OUTPUT_DIR = "pocs/paddleocr_parser/vl_output"

# --- 2. Main Function ---

def run_farsi_vl_ocr():
    try:
        # Initialize the full document parser pipeline
        pipeline = PaddleOCRVL()
        print("Pipeline initialized successfully.")
    except Exception as e:
        print(f"Error initializing pipeline: {e}")
        print("Please ensure 'paddleocr[doc-parser]' is installed correctly.")
        return
    try:
        output = pipeline.predict(PDF_FILE)
        print(f"PDF processed. Found {len(output)} pages.")
    except Exception as e:
        print(f"Error during prediction: {e}")
        print("Ensure your PDF file is not corrupted and is accessible.")
        return

    for i, doc_page in enumerate(output):
        page_num = i + 1
        print(f"\n--- Saving results for Page {page_num} ---")
        
        # 'doc_page' is a Document object with a list of layout elements
        # We can print the raw structure
        print(doc_page)

if __name__ == "__main__":
    if not os.path.exists(PDF_FILE):
        print(f"Error: PDF file not found at '{PDF_FILE}'")
        print("Please update the 'PDF_FILE' variable in the script.")
    else:
        run_farsi_vl_ocr()