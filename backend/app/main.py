from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import boto3
import os
import uuid

app = FastAPI(title="Cloud 3-Tier Application")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

TABLE_NAME = os.getenv("DYNAMODB_TABLE", "cloud-3tier-data")
REGION = os.getenv("AWS_REGION", "ap-south-1")

dynamodb = boto3.resource("dynamodb", region_name=REGION)
table = dynamodb.Table(TABLE_NAME)


class Item(BaseModel):
    name: str
    description: str = ""


@app.get("/")
def home():
    return {"message": "Cloud 3-Tier Application Running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/db-check")
def database_check():
    try:
        table.load()
        return {
            "database": "connected",
            "table": TABLE_NAME,
            "region": REGION
        }
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.post("/items")
def create_item(item: Item):
    try:
        item_id = str(uuid.uuid4())
        table.put_item(
            Item={
                "id": item_id,
                "name": item.name,
                "description": item.description
            }
        )
        return {"message": "Item created", "id": item_id}
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.get("/items")
def get_items():
    try:
        response = table.scan()
        return {"items": response.get("Items", [])}
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))