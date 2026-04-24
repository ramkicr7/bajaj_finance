from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from utils import process_data

app = FastAPI()

# CORS (IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/bfhl")
def bfhl(data: dict):
    return process_data(data["data"])