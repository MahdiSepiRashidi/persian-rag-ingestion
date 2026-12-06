import pdfplumber
from bidi.algorithm import get_display
from pathlib import Path
import os

# ---
# 1. THE CRITICAL HELPER FUNCTION
# ---

def fix_persian_text(text: str) -> str:
    """
    Corrects extracted Persian text.
    
    PDF extraction tools often return RTL text in a jumbled,
    disconnected, and reversed (LTR) order. This function
    uses the python-bidi algorithm to re-order it correctly.
    
    Example: "س ل ا م" (reversed) -> "سلام" (correct)
    """
    if not text:
        return ""
    # Re-order the text from logical to visual
    return get_display(text)

# ---
# 2. MAIN PROCESSING FUNCTION
# ---

def process_persian_pdf_page(pdf_path: str, page_number: int, output_dir: str = "pdf_output") -> dict:
    """
    Parses a single page of a Persian PDF for text, tables, and images.
    
    Args:
        pdf_path: The file path to your .pdf file.
        page_number: The specific page to parse (1-based index).
        output_dir: Folder to save extracted images and tables.
        
    Returns:
        A dictionary containing the separated text, table strings, and image paths.
    """
    
    print(f"Processing '{pdf_path}', Page {page_number}...")
    
    # Create the output directory if it doesn't exist
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Final results will be stored here
    results = {
        "semantic_text": "",
        "tables_as_strings": [],
        "image_paths": []
    }
    
    # Open the PDF and select the target page
    with pdfplumber.open(pdf_path) as pdf:
        if page_number > len(pdf.pages) or page_number < 1:
            print(f"Error: Page {page_number} out of range. PDF has {len(pdf.pages)} pages.")
            return results
            
        page = pdf.pages[page_number - 1] # pdf.pages is 0-indexed

        # ---
        # Task 1: Extract Images as PNG Files
        # ---
        print(f"Extracting {len(page.images)} images...")
        for i, img in enumerate(page.images):
            # Define a unique image filename
            img_filename = f"page_{page_number}_img_{i}.png"
            img_save_path = output_path / img_filename
            
            # Get the image's bounding box
            bbox = (img["x0"], img["top"], img["x1"], img["bottom"])
            
            # Crop the page to the image's bbox and save it as a PNG
            im = page.crop(bbox).to_image(resolution=300)
            im.save(img_save_path, format="PNG")
            
            results["image_paths"].append(str(img_save_path))

        # ---
        # Task 2: Extract Tables and Convert to Strings
        # ---
        print(f"Extracting {len(page.find_tables())} tables...")
        tables = page.extract_tables()
        for table in tables:
            corrected_table = []
            for row in table:
                # We MUST fix the Persian text for each cell
                corrected_row = [fix_persian_text(cell) for cell in row]
                corrected_table.append(corrected_row)
            
            # Convert the corrected table (list of lists) to a single string
            # Here, we'll use a simple CSV format.
            table_string = "\n".join([",".join(row) for row in corrected_table])
            results["tables_as_strings"].append(table_string)

        # ---
        # Task 3: Extract Semantic Separated Text
        # ---
        print("Extracting semantic text...")

        # We need to filter out text that is *already* in the tables
        # or images to avoid duplication.

        # 1. Get the bounding boxes of all tables and images
        table_bboxes = [t.bbox for t in page.find_tables()]

        # CORRECTED LINE: Explicitly create 4-tuples for safety.
        # Use a comprehension that ensures we only process valid image dicts.
        image_bboxes = [
            (img['x0'], img['top'], img['x1'], img['bottom']) 
            for img in page.images 
            # Add a guard clause if necessary, though the keys should usually be present
        ]

        # 2. Define a filter function
        def is_outside_boxes(obj):
            """Checks if a page object is outside all table and image boxes."""
            # Ensure obj_bbox is a tuple, assuming the obj is a dict from pdfplumber
            obj_bbox = (obj["x0"], obj["top"], obj["x1"], obj["bottom"])
            
            # Check against all table bboxes
            for bbox in table_bboxes:
                # Check if the text object's box is within the table's box
                if pdfplumber.utils.within_bbox(obj_bbox, bbox):
                    return False
            
            # Check against all image bboxes
            for bbox in image_bboxes:
                # The 'within_bbox' function expects 4-tuples for both arguments.
                if pdfplumber.utils.within_bbox(obj_bbox, bbox):
                    return False
            
            return True

        # 3. Apply the filter to the page's "words"
        # We use .extract_words() for more granular control
        #words = page.extract_words(keep_blank_chars=True)
        word_page = page
        for t in table_bboxes:
            try:
                word_page = word_page.outside_bbox(t)
            except ValueError:
                pass
        
        words = word_page.extract_words(keep_blank_chars=True)
        
        # Filter the words
        
        #semantic_words = filter(is_outside_boxes, words)
        
        # 4. Reconstruct the text
        # 'layout=True' helps reconstruct paragraphs from the filtered words
        semantic_text_raw = pdfplumber.utils.extract_text(words, layout=True)
        
        # 5. Finally, fix the Persian text
        results["semantic_text"] = fix_persian_text(semantic_text_raw)

    print("--- Processing Complete ---")
    return results

# ---
# 3. EXAMPLE USAGE
# ---

if __name__ == "__main__":
    # --- CONFIGURATION ---
    PDF_FILE = r"pocs\pdf_parser\example.pdf"  # <--- Change this to your Persian PDF
    PAGE_TO_PARSE = 1                   # <--- Change this to the page you want
    OUTPUT_FOLDER = r"pocs\pdf_parser\persian_pdf_output"
    # ---------------------

    if not Path(PDF_FILE).exists():
        print(f"Error: File not found at '{PDF_FILE}'")
        print("Please update the 'PDF_FILE' variable in the script.")
    else:
        # Run the main function
        parsed_data = process_persian_pdf_page(PDF_FILE, PAGE_TO_PARSE, OUTPUT_FOLDER)
        
        print("\n--- 📈 RESULTS 📈 ---")
        
        # Print image paths
        print(f"\n✅ Extracted {len(parsed_data['image_paths'])} Images:")
        for path in parsed_data['image_paths']:
            print(f" - {path}")
            
        # Print tables
        print(f"\n✅ Extracted {len(parsed_data['tables_as_strings'])} Tables:")
        for i, table_str in enumerate(parsed_data['tables_as_strings']):
            print(f"\n--- Table {i+1} (as string) ---")
            with open(f"pocs/pdf_parser/persian_pdf_output/table_{i+1}.csv", "w", encoding="utf-8") as f:
                f.write(table_str)
            
        # Print semantic text
        print("\n✅ Extracted Semantic Text:")
        print("--- Start of Text ---")
        with open(f"pocs/pdf_parser/persian_pdf_output/semantic_text.txt", "w", encoding="utf-8") as f:
            f.write(parsed_data["semantic_text"])