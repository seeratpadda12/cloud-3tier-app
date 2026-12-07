import os

import boto3
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Cloud 3-Tier Application")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Cloud 3-Tier API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/db-check")
def database_check():
    table_name = os.getenv("DYNAMODB_TABLE", "cloud-3tier-data")
    region = os.getenv("AWS_REGION", "ap-south-1")

    try:
        dynamodb = boto3.resource("dynamodb", region_name=region)
        table = dynamodb.Table(table_name)
        table.load()

        return {
            "database": "connected",
            "table": table_name,
            "region": region
        }
    except Exception as error:
        return {
            "database": "not connected",
            "error": str(error)
        }