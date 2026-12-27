from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float


items: list[dict] = []


@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI assignment"}


# TODO: Add a GET /items endpoint that returns all items.

# TODO: Add a POST /items endpoint that creates and returns an item.

# TODO: Add endpoints to get, update, and delete an item by item_id.

# TODO: Return useful HTTP status codes and HTTP 404 errors.

