# import weaviate
# import weaviate.classes as wvc
# import base64
# from weaviate.classes.init import Auth, AdditionalConfig

# HF_TOKEN = os.environ["HUGGINGFACE_API_KEY"]

# # Connect to Weaviate (adjust URL/auth for your setup)
# client = weaviate.connect_to_local(
#     # ... your existing connection params (e.g., to_local, to_weaviate_cloud)
#         headers={"X-HuggingFace-Api-Key": HF_TOKEN}
#     )
# collection_name = "FarsiPOC_Multimodal"

# def image_to_base64(filepath):
#     try:
#         with open(filepath, "rb") as f:
#             return base64.b64encode(f.read()).decode("utf-8")
#     except FileNotFoundError:
#         print(f"Warning: File {filepath} not found. Using None for blob.")
#         return None

# if not client.collections.exists(collection_name):
#     #client.collections.delete(collection_name)

#     farsi_collection = client.collections.create(
#         name=collection_name,
#         properties=[
#             wvc.config.Property(
#                 name="content", 
#                 data_type=wvc.config.DataType.TEXT,
#                 description="Farsi text, table, or caption"
#             ),
#             wvc.config.Property(
#                 name="page_number", 
#                 data_type=wvc.config.DataType.INT
#             ),
#             wvc.config.Property(
#                 name="element_type", 
#                 data_type=wvc.config.DataType.TEXT
#             ),
#             wvc.config.Property(
#                 name="image_file",
#                 data_type=wvc.config.DataType.BLOB,
#                 description="The raw image/chart file"
#             )
#         ],
#         vector_config=[
#             wvc.config.Configure.Vectors.text2vec_huggingface(
#                 name="miniLM",
#                 model="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
#                 source_properties=["content"],
#                 vectorize_collection_name=False,
#                 wait_for_model=True
#             )
#         ]
#     )
#     print(f"Collection '{collection_name}' created successfully with blob storage.")

#     # MOCK DATA (Simulating output from a parser)

#     # 1. A standard text chunk
#     mock_text = {
#         "content": "شرکت ما در سه ماهه اول سال ۲۰۲۴ به سودآوری قابل توجهی دست یافت. این موفقیت نتیجه مستقیم افزایش فروش در بخش خاورمیانه بود.",
#         "page": 1,
#         "type": "text"
#     }

#     # 2. A table, converted to a text string
#     mock_table = {
#         "content": "جدول فروش محصولات: محصول آ: ۱،۵۰۰ واحد | محصول ب: ۳،۲۰۰ واحد | محصول ج: ۸۰۰ واحد",
#         "page": 2,
#         "type": "table"
#     }

#     # NEW Mock Image Object
#     mock_image = {
#         "content": "تصویر یک تیم مهندسی در حال کار بر روی یک توربین بادی جدید در کارخانه اصفهان.",
#         "page": 3,
#         "type": "image",
#         "image_blob": image_to_base64(r"pocs\weaviate\engineers.jpg") # <-- We add the encoded file
#     }

#     # 4. A chart description (from OCR)
#     # mock_chart = {
#     #     "content": "نمودار میله‌ای نشان می‌دهد که فروش محصول ب در ماه مارس به اوج خود رسیده است.",
#     #     "page": 4,
#     #     "type": "chart_ocr"
#     # }

#     mock_data_objects = [mock_text, mock_table, mock_image,
#                                                         #mock_chart
#                                                         ]
#                                                         # --- Ingestion ---
#     print("Starting ingestion of mock data (with image blob)...")
#     farsi_collection = client.collections.get(collection_name)

#     with farsi_collection.batch.dynamic() as batch:
#         for item in mock_data_objects:
#             properties = {
#                 "content": item["content"],
#                 "page_number": item["page"],
#                 "element_type": item["type"]
#             }
#             # Only add the image_file property if it exists
#             if "image_blob" in item and item["image_blob"] is not None:
#                 properties["image_file"] = item["image_blob"]
                
#             batch.add_object(properties=properties)

#     print(f"Ingestion complete. Total objects: {len(farsi_collection)}")

# # The Farsi question to find the image
# farsi_question = "چند واحد از محصول ب داریم؟" # "What are the engineers in Isfahan doing?"

# # Get the collection
# farsi_collection = client.collections.get(collection_name)

# # Perform the vector search
# response = farsi_collection.query.near_text(
#     query=farsi_question,
#     limit=1,
#     # IMPORTANT: We must ask for the blob property to be returned
#     return_properties=["content", "page_number", "element_type", "image_file"]
# )

# print("\n--- ✅ RETRIEVAL SUCCESSFUL ---")
# result_obj = response.objects[0]

# # 1. Print the caption
# print(f"Caption: {result_obj.properties['content']}")

# # 2. Get and decode the image blob
# image_base64 = result_obj.properties.get("image_file")

# if image_base64:
#     print(f"Image Blob found (first 50 chars): {image_base64[:50]}...")
    
#     # --- Proof of Concept ---
#     # To prove it worked, let's save the retrieved image back to disk
#     output_filename = "retrieved_image.jpg"
#     with open(output_filename, "wb") as f:
#         f.write(base64.b64decode(image_base64))
#     print(f"Success! Image was retrieved and saved as '{output_filename}'")
# else:
#     print("No image blob was attached to this object.")

# client.close()