# Using a specialized document model
def extract_with_document_ml(image_path):

    
    # Option B: Use DocTR (highly recommended for documents)
    # pip install python-doctr
    from doctr.io import DocumentFile
    from doctr.models import ocr_predictor
    
    # DocTR can detect visual elements in documents
    model = ocr_predictor(det_arch='db_resnet50', reco_arch='crnn_vgg16_bn', pretrained=True)
    doc = DocumentFile.from_images(image_path)
    result = model(doc)
    
    # Extract visual elements from the result
    for page in result.pages:
        for block in page.blocks:
            if hasattr(block, 'lines'):
                # This is text, skip or handle differently
                continue
            else:
                # This might be a visual element
                print(f"Visual element at: {block.geometry}")