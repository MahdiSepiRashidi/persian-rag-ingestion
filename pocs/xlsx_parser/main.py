EXCEL_PATH = r"pocs\xlsx_parser\example.xlsx"
import pandas as pd

# Load Excel
df = pd.read_excel(EXCEL_PATH)

# Convert DataFrame to HTML
df.to_html("example.html", index=False)