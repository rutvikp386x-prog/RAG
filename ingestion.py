from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient

api_key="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"
loader = TextLoader("example.txt")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
docs = text_splitter.split_documents(documents)
print(docs)
embedding = OpenAIEmbeddings(api_key=api_key)
client = MongoClient("mongodb+srv://amitprajapatia876_db_user:amit@prajapati5732.vws0uwx.mongodb.net/appName=Cluster0")

db=client["LDRPag"]
collection = db["textDoc"]

for doc in docs:
    vector = embedding.embed_query(doc.page_content)
    document_data = {
        "text" : doc.page_content,
        "embedding": vector
    }
    collection.insert_one(document_data)

print("documents ingested and stored in mongodb")