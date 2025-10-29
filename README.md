# Todo App with FastAPI

This is a simple **Todo application** built using **FastAPI** and **SQLAlchemy**. The app provides basic CRUD (Create, Read, Update, Delete) operations for managing todos.

## Project Structure

```
fastapi-todo/
├── alembic/               # Database migrations
├── database/
│   ├── config.py          # Database connection configuration
│   ├── models.py          # SQLAlchemy models
│   └── orm.py             # ORM helper functions for CRUD
├── routes/
│   ├── __init__.py
│   ├── index.py            # Optional: main router
│   └── todo.py             # Todo routes (CRUD)
├── schemas/
│   └── todo.py             # Pydantic schemas for request and response
├── main.py                 # FastAPI app entry point
├── requirements.txt        # Project dependencies
├── sql_app.db              # SQLite database file
├── env.py                  # Environment variables configuration
└── README.md               # Project documentation
```

## Installation

1. Clone the repository:

```bash
git clone git@github.com:swe-samandar/fastapi-todo.git  # with ssh
cd fastapi-todo
```

2. Create a virtual environment and activate it:

```bash
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

You can also access the interactive API docs at:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

### Create a Todo

```
POST /todo/
```

* Request Body:

```json
{
  "title": "Learn FastAPI",
  "description": "Read FastAPI documentation",
  "done": false
}
```

* Response: `201 Created`

### Read a Todo by ID

```
GET /todo/{todo_id}
```

* Response: `200 OK` with Todo details
* If ID not found: `404 Not Found`

### Read All Todos

```
GET /todo/
```

* Response: `200 OK` with list of todos

### Update a Todo

```
PUT /todo/{todo_id}
```

* Request Body:

```json
{
  "title": "Updated title",
  "description": "Updated description",
  "done": true
}
```

* Response: `200 OK`
* If ID not found: `404 Not Found`

### Delete a Todo

```
DELETE /todo/{todo_id}
```

* Response: `200 OK` with deleted todo
* If ID not found: `404 Not Found`

## Technologies Used

* **Python 3.12**
* **FastAPI**
* **SQLAlchemy**
* **Pydantic**
* **SQLite** (as database)

## Notes

* Make sure to have a working virtual environment.
* Database file (`sql_app.db`) will be created automatically if it does not exist.
* Use the `/docs` endpoint for testing the API interactively.
