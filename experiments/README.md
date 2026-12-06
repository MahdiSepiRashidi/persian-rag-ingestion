# Experiments

Historical parser and retrieval experiments that informed the final stack. These
scripts are kept for reference; they are not part of the application, are not
covered by CI, and may reference local paths or services that no longer exist.

| Experiment | Library / model | What it tested | Outcome |
|---|---|---|---|
| `pdfplumber_parser` | pdfplumber | Extracting Persian text, tables, and images from PDFs | Tables and images were usable, but layout order and RTL text were unreliable |
| `langchain_semantic_chunker` | LangChain `SemanticChunker` | Splitting Persian text by semantic similarity instead of fixed windows | Adopted for the final stack |
| `layout_parser` | LayoutParser | Detecting page layout regions | Rejected: heavy setup and weak Persian support |
| `doctr_parser` | DocTR | End-to-end OCR | Rejected: poor Persian accuracy |
| `multimodal_parsers/paddleocr_parser` | PaddleOCR PP-StructureV3 | Layout-aware OCR and table extraction | Promising, but deployment complexity and mixed Persian results |
| `unstructured_parser` | Unstructured | PDF partitioning and element typing | Rejected: inconsistent Persian extraction |
| `multimodal_parsers/gpt4o_parser` | GPT-4o vision | Page understanding with a hosted vision model | Good quality, but cost and data-residency tradeoffs |
| `multimodal_parsers/gemma-parser` | Gemma 3 27B vision | Page OCR and structured summaries | Adopted for the final stack |
| `multimodal_parsers/deepseek_ocr_parser` | DeepSeek OCR | Alternative OCR model | Rejected: operational overhead |
| `opencv_image_extractor` | OpenCV | Bounding-box and image-region extraction | Useful preprocessing, not enough on its own |
| `minio` | MinIO | Object storage proof of concept | Adopted for document and page storage |
| `weaviate` | Weaviate | Vector search and multi-modal collection proof of concept | Adopted for retrieval |
| `xlsx_parser` | pandas / openpyxl | Converting spreadsheets into natural-language context | Adopted for the Excel path |

The final stack uses Gemma 3 27B vision for Persian page understanding,
multilingual MiniLM embeddings, Weaviate hybrid search, and Cohere reranking.
See `../docs/architecture.md` for the production design.
