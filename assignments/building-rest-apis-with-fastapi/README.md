# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn how to build a REST API with FastAPI by creating endpoints, handling HTTP requests, validating data, and managing a collection of resources.

## 📝 Tasks

### 🛠️ Create a Basic API

#### Description
Set up a FastAPI application and create simple endpoints that return structured JSON responses.

#### Requirements
Completed program should:

- Create a FastAPI application instance
- Provide a `GET /` endpoint with a welcome message
- Provide a `GET /items` endpoint that returns the current in-memory item list
- Run locally with Uvicorn and be viewable in the browser

### 🛠️ Add CRUD Endpoints

#### Description
Expand the API so clients can create, read, update, and delete items.

#### Requirements
Completed program should:

- Create a Pydantic model for the request body of an item
- Add `POST /items` to create an item and return the created item
- Add `GET /items/{item_id}` to return one item
- Add `PUT /items/{item_id}` to update an item
- Add `DELETE /items/{item_id}` to remove an item

### 🛠️ Validate Requests and Handle Errors

#### Description
Improve the API with useful validation, status codes, and error responses.

#### Requirements
Completed program should:

- Reject invalid request data using FastAPI validation
- Return `HTTP 404` when an item cannot be found
- Use appropriate status codes for successful create and delete operations
- Add response examples to each endpoint with a concise test in the interactive `/docs` page
