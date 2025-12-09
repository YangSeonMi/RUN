from sqlalchemy.orm import Session
from models import User, Record
from passlib.hash import bcrypt
from sqlalchemy import func

def create_user(db: Session, user_id: str, password: str):
    user = User(user_id=user_id, password=password)
    db.add(user)
    db.commit()
    return user

def get_user(db: Session, user_id: str):
    return db.query(User).filter(User.user_id == user_id).first()

def verify_user(user: User, password: str):
    return password == user.password

def add_record(db: Session, user_id: str, distance: str, highHR: str, lowHR: str):
    record = Record(
        user_id=user_id,
        distance=distance,
        highHR=highHR,
        lowHR=lowHR
    )
    db.add(record)
    db.commit()
    return record

def get_leaderboard(db: Session):
    sub = (
        db.query(
            Record.user_id,
            func.max(Record.distance).label("best_distance"),
            func.max(Record.record_id).label("best_record_id")
        )
        .group_by(Record.user_id)
        .subquery()
    )

    result = (
        db.query(Record)
        .join(
            sub,
            (Record.user_id == sub.c.user_id) &
            (Record.record_id == sub.c.best_record_id)
        )
        .order_by(Record.distance.desc())
        .limit(6)
        .all()
    )

    return result
def get_records_by_user(db: Session, user_id: str):
    return db.query(Record).filter(Record.user_id == user_id).order_by(Record.record_id.desc()).all()
