from sqlalchemy.orm import Session
from models import User
from ml_model import predict_gender

def create_user(db: Session, name: str, age: int):
    prediction = predict_gender(name)
    db_user = User(name=name, age=age, prediction=prediction)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_all_users(db: Session):
    return db.query(User).all()


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def update_user(db: Session, user_id: int, name: str, age: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db_user.name = name
        db_user.age = age
        db_user.prediction = predict_gender(name)
        db.commit()
        db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user
