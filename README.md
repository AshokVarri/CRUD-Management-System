# CRUD ML FastAPI Project

A full CRUD application built with FastAPI, SQLite, SQLAlchemy, Jinja2, and a simple ML prediction module.

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install requirements:

```powershell
pip install -r requirements.txt
```

3. Run the app:

```powershell
uvicorn main:app --reload
```

4. Open:

```text
http://127.0.0.1:8000
```

## Features

- Create, read, update, delete users
- SQLite database persistence (`data/users.db`)
- Simple ML prediction helper for gender based on name
- Responsive modern UI with edit flow
- REST API endpoint at `/api/users`
