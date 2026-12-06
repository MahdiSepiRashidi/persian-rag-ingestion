import pdfplumber
from bidi.algorithm import get_display
from pathlib import Path
import os
import arabic_reshaper
from bidi.algorithm import get_display


def process_persian_pdf_page(pdf_path: str, page_number: int, output_dir: str = "pdf_output") -> dict:
    
    print(f"Processing '{pdf_path}', Page {page_number}...")
        # Create the output directory if it doesn't exist
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

        # Final results will be stored here
    results = {
        "text": "",
    }

    with pdfplumber.open(pdf_path) as pdf:
        if page_number > len(pdf.pages) or page_number < 1:
            print(f"Error: Page {page_number} out of range. PDF has {len(pdf.pages)} pages.")
            return results
            
        page = pdf.pages[page_number - 1] # pdf.pages is 0-indexed
        raw_text = page.extract_text()
        #reshaped_text = arabic_reshaper.reshape(raw_text)
        bidi_text = get_display(raw_text)
        results["text"] = bidi_text
    
    return results

if __name__ == "__main__":
    # --- CONFIGURATION ---
    PDF_FILE = r"pocs\pdfplumber_parser\example.pdf"  # <--- Change this to your Persian PDF
    PAGE_TO_PARSE = 1                   # <--- Change this to the page you want
    OUTPUT_FOLDER = r"pocs\pdfplumber_parser\text_output"
    # ---------------------
    if not Path(PDF_FILE).exists():
        print(f"Error: File not found at '{PDF_FILE}'")
        print("Please update the 'PDF_FILE' variable in the script.")
    else:
        # Run the main function
        parsed_data = process_persian_pdf_page(PDF_FILE, PAGE_TO_PARSE, OUTPUT_FOLDER)

        print("\n--- 📈 RESULTS 📈 ---")
        # Print semantic text
        print("\n✅ Extracted Semantic Text:")
        print("--- Start of Text ---")
        with open(f"{OUTPUT_FOLDER}/semantic_text.txt", "w", encoding="utf-8") as f:
            f.write(parsed_data["text"])