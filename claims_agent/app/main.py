from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.claims_api import router as claims_router
from app.api.transactions_api import router as transactions_router

app = FastAPI(
    title="Debit Card Claims Processing System",
    version="1.0.0"
)

app.include_router(claims_router)
app.include_router(transactions_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)