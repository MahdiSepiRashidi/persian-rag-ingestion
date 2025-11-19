import pickle
from dependencies import get_vector_page_repository

repo = get_vector_page_repository()
with open("data.pkl", "rb") as f:
    processed_pages = pickle.load(f)

repo.create_all(processed_pages, "evaluation")