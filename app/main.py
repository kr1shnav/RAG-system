from fastapi import FastAPI

from app.indexer import load_pdf

app = FastAPI()


@app.get("/")
def home():
    pages = load_pdf("uploads/ml.pdf")

    return pages[:2]