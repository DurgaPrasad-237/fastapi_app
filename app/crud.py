from sqlalchemy.orm import Session
from app.models import User, Record


# ---------------- USER ----------------
def get_user(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()


def create_user(db: Session, user: User):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


# ---------------- RECORDS ----------------
def create_record(db: Session, record: Record):
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_user_records(db: Session, user_id: int):
    return db.query(Record).filter(Record.user_id == user_id).all()


def update_record(db: Session, record_id: int, user_id: int, data):
    record = db.query(Record).filter(
        Record.id == record_id,
        Record.user_id == user_id
    ).first()

    if not record:
        return None

    record.title = data.title
    record.description = data.description
    db.commit()
    db.refresh(record)
    return record


def delete_record(db: Session, record_id: int, user_id: int):
    record = db.query(Record).filter(
        Record.id == record_id,
        Record.user_id == user_id
    ).first()

    if not record:
        return None

    db.delete(record)
    db.commit()
    return True
