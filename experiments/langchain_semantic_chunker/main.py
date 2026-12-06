from langchain_huggingface import HuggingFaceEmbeddings
from langchain_experimental.text_splitter import SemanticChunker

# 1. Initialize the Hugging Face Embeddings
# The 'model_name' is the identifier from the Hugging Face Hub (Sentence Transformers)
hf_model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

# You can configure device/encoding arguments here
hf_embeddings = HuggingFaceEmbeddings(
    model_name=hf_model_name,
    model_kwargs={'device': 'cpu'}, # Use 'cuda' if you have a compatible GPU
    encode_kwargs={'normalize_embeddings': True} # Recommended for vector similarity
)

# 2. Initialize the Semantic Chunker with the Hugging Face object
# The SemanticChunker will call hf_embeddings.embed_documents() internally.
text_splitter = SemanticChunker(
    embeddings=hf_embeddings
)

# 3. Use to split your text
long_text = """## خلاصه صفحه ۹۷: علل درونی تحولات فرهنگی\n\nاین صفحه به بررسی علل درونی تحولات فرهنگی می پردازد. در اینجا خلاصه ای از مطالب ارائه شده است:\n\n*   **علل درونی تحولات فرهنگی:** این علل به دو دسته تقسیم می شوند:\n    *   **ابداعات و نوآوری ها:** (که در درس قبل مورد بحث قرار گرفته)\n    *   **کاستی ها و بن بست های هویتی:** این کاستی ها می توانند منجر به کهولت و مرگ یک جهان اجتماعی شوند.\n*   **مرگ جهان اجتماعی:** زمانی رخ می دهد که جهان اجتماعی نتواند به نیازهای طبیعی، جسمانی، فطری و معنوی انسان ها پاسخ دهد.\n*   **فرهنگ دنیاگریز:** در این بخش به راهبه ها و مرتاضان اشاره شده است که با ترک جامعه و تمرکز بر عبادت و ریاضت، از دنیای مادی فاصله می گیرند.\n*   **اهمیت پاسخ به سوالات معنوی:** جهان اجتماعی که به سوالات اساسی درباره معنای زندگی و مرگ پاسخ ندهد، دچار پوچ انگاری و آسیب هایی مانند یأس، ناامیدی و خودکشی می شود.\n*   **بازاندیشی در بنیان های عقیدتی:** کاستی های معنوی، دانشمندان و متفکران را به بازاندیشی در ارزش ها و اعتقادات جهان اجتماعی ترغیب می کند و آن ها را به فراتر رفتن از مرزهای هویتی موجود تشویق می کند.\n*   **تعریف انکار معنا:** در انتهای صفحه، \"انکار معنا\" به عنوان ناتوانی انسان در یافتن معنای زندگی تعریف شده است.\n\n**تصویر:** یک تصویر از راهبه ها (خواهر روحانی) در لباس های زعفرانی وجود دارد که نمادی از چشم پوشی از دنیا است.\n"
"""
semantically_coherent_chunks = text_splitter.split_text(long_text)
print(semantically_coherent_chunks)