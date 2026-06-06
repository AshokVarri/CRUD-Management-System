from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from database import engine, SessionLocal
from models import Base, User
from crud import create_user, get_all_users, get_user, update_user, delete_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="CRUD ML Management System")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    db = SessionLocal()
    try:
        users = get_all_users(db)
    finally:
        db.close()
    return templates.TemplateResponse(request, "index.html", {"request": request, "users": users})

@app.post("/add")
def add_user(name: str = Form(...), age: int = Form(...)):
    db = SessionLocal()
    try:
        create_user(db, name, age)
    finally:
        db.close()
    return RedirectResponse("/", status_code=303)

@app.get("/delete/{user_id}")
def delete_user_route(user_id: int):
    db = SessionLocal()
    try:
        delete_user(db, user_id)
    finally:
        db.close()
    return RedirectResponse("/", status_code=303)

@app.get("/edit/{user_id}", response_class=HTMLResponse)
def edit_page(request: Request, user_id: int):
    db = SessionLocal()
    try:
        user = get_user(db, user_id)
    finally:
        db.close()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return templates.TemplateResponse(request, "edit.html", {"request": request, "user": user})

@app.post("/update/{user_id}")
def update_user_route(user_id: int, name: str = Form(...), age: int = Form(...)):
    db = SessionLocal()
    try:
        user = update_user(db, user_id, name, age)
    finally:
        db.close()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return RedirectResponse("/", status_code=303)

@app.get("/api/users")
def get_users_api():
    db = SessionLocal()
    try:
        users = get_all_users(db)
    finally:
        db.close()
    return {
        "status": "success",
        "data": [
            {"id": user.id, "name": user.name, "age": user.age, "prediction": user.prediction}
            for user in users
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
