import pdfplumber
from bidi.algorithm import get_display
from pathlib import Path
import os
import arabic_reshaper
from bidi.algorithm import get_display
from pdf2image import convert_from_path

def pdf_to_image(pdf_path: str, page_number: int, output_dir: str = "pdf_output") -> dict:
    
    print(f"Processing '{pdf_path}', Page {page_number}...")
    # Create the output directory if it doesn't exist
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Final results will be stored here
    results = {
        "image": "",
    }

    with pdfplumber.open(pdf_path) as pdf:
        if page_number > len(pdf.pages) or page_number < 1:
            print(f"Error: Page {page_number} out of range. PDF has {len(pdf.pages)} pages.")
            return results
            
        page = pdf.pages[page_number - 1] # pdf.pages is 0-indexed
        image = page.to_image(resolution=1080)
        image.save(f"{output_dir}/page_{page_number}.png")
    
    return results

if __name__ == "__main__":
    # --- CONFIGURATION ---
    PDF_FILE = r"pocs\pdfplumber_parser\example.pdf"  # <--- Change this to your Persian PDF
    PAGE_TO_PARSE = 1                   # <--- Change this to the page you want
    OUTPUT_FOLDER = r"pocs\pdfplumber_parser\image_output"
    # ---------------------
    if not Path(PDF_FILE).exists():
        print(f"Error: File not found at '{PDF_FILE}'")
        print("Please update the 'PDF_FILE' variable in the script.")
    else:
        # Run the main function
        parsed_data = pdf_to_image(PDF_FILE, PAGE_TO_PARSE, OUTPUT_FOLDER)

        print("\n--- 📈 RESULTS 📈 ---")