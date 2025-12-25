# Student Management API

A simple REST API built with FastAPI for managing students in memory.

The API supports creating, reading, updating, and deleting students, with automatic validation and response serialization using Pydantic models.

---

## Features

- Create students (`POST /students`)
- List all students (`GET /students`)
- Get student by ID (`GET /students/{id}`)
- Update student data (`PUT /students/{id}`)
- Delete a student (`DELETE /students/{id}`)
- Automatic validation with Pydantic
- Interactive API documentation with Swagger UI

---

## Tech Stack

- Python 3.10+
- FastAPI
- Pydantic
- Uvicorn

---

## Installation

Create and activate a virtual environment (optional but recommended), then install dependencies:

```
pip install fastapi uvicorn
```
## Running the API
From the project directory:
```
uvicorn app:app --reload
```
The API will be available at:

- http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

## Data Model
### StudentIn
Used for creating and updating students:
```
{
  "first_name": "John",
  "last_name": "Doe",
  "average": 2.3
}
```
### StudentOut
Returned by the API:
```
{
  "id": 1,
  "first_name": "John",
  "last_name": "Doe",
  "average": 2.3,
  "passed": true
}
```
## Notes
- Data is stored in memory (no database).
- IDs are auto-incremented.
- Passing grade is configurable via a constant in the code.
- Designed as a clean foundation before introducing a database.

## License
This project is provided as-is for demonstration and educational purposes.