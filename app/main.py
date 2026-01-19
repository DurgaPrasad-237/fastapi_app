# from fastapi import FastAPI, Depends, HTTPException
# from sqlalchemy.orm import Session
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.staticfiles import StaticFiles
# from fastapi.responses import FileResponse
# import os


# from app.database import SessionLocal
# from app import models, schemas, crud, auth

# app = FastAPI()

# # this is for serving the frontend when tehre is two ports
# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=[
# #         "http://localhost:5173",
# #         "http://127.0.0.1:5173",
# #     ],
# #     allow_credentials=True,
# #     allow_methods=["*"],   # MUST include OPTIONS
# #     allow_headers=["*"],
# # )


# # this is for serving the frontend where ther is one part
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# FRONTEND_DIST = os.path.join(BASE_DIR, "frontend", "dist")

# # ---------------- DB SESSION ----------------
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# # ---------------- GET CURRENT USER ID ----------------
# def get_current_user_id(
#     username: str = Depends(auth.get_current_username),
#     db: Session = Depends(get_db)
# ):
#     user = db.query(models.User).filter(models.User.username == username).first()
#     if not user:
#         raise HTTPException(status_code=401, detail="User not found")
#     return user.id

# # ---------------- REGISTER ----------------
# @app.post("/api/register")
# def register(data: schemas.UserRegister, db: Session = Depends(get_db)):
#     if crud.get_user(db, data.username):
#         raise HTTPException(status_code=400, detail="User already exists")

#     user = models.User(
#         username=data.username,
#         password=auth.hash_password(data.password)
#     )
#     crud.create_user(db, user)
#     return {"message": "User registered successfully"}

# # ---------------- LOGIN ----------------
# @app.post("/api/login")
# def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
#     user = crud.get_user(db, data.username)

#     if not user or not auth.verify_password(data.password, user.password):
#         raise HTTPException(status_code=401, detail="Invalid username or password")

#     token = auth.create_token(user.username)
#     return {"access_token": token}

# # ---------------- CREATE RECORD (PROTECTED) ----------------
# @app.post("/api/records")
# def add_record(
#     data: schemas.RecordCreate,
#     user_id: int = Depends(get_current_user_id),
#     db: Session = Depends(get_db)
# ):
#     record = models.Record(
#         title=data.title,
#         description=data.description,
#         user_id=user_id
#     )
#     return crud.create_record(db, record)

# # ---------------- READ OWN RECORDS (PROTECTED) ----------------
# @app.get("/api/records")
# def read_records(
#     user_id: int = Depends(get_current_user_id),
#     db: Session = Depends(get_db)
# ):
#     return crud.get_user_records(db, user_id)

# # ---------------- UPDATE RECORD (PROTECTED) ----------------
# @app.put("/api/records/{record_id}")
# def update_record(
#     record_id: int,
#     data: schemas.RecordCreate,
#     user_id: int = Depends(get_current_user_id),
#     db: Session = Depends(get_db)
# ):
#     record = crud.update_record(db, record_id, user_id, data)
#     if not record:
#         raise HTTPException(status_code=404, detail="Record not found")
#     return record

# # ---------------- DELETE RECORD (PROTECTED) ----------------
# @app.delete("/api/records/{record_id}")
# def delete_record(
#     record_id: int,
#     user_id: int = Depends(get_current_user_id),
#     db: Session = Depends(get_db)
# ):
#     success = crud.delete_record(db, record_id, user_id)
#     if not success:
#         raise HTTPException(status_code=404, detail="Record not found")
#     return {"message": "Record deleted successfully"}



# app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")

# # add this after frontend npm build
# # @app.get("/")
# # def serve_react():
# #     return FileResponse(os.path.join(FRONTEND_DIST, "index.html"))


# ======================================================================================
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from app.database import SessionLocal
from app import models, schemas, crud, auth

app = FastAPI()

# =========================================================
# FRONTEND BUILD PATH
# =========================================================
# Project structure:
# E:\pyfapi\
# ├── fastapi_app\
# │   └── app\
# │       └── main.py
# └── frontend\
#     └── dist\

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FRONTEND_DIST = os.path.join(BASE_DIR, "frontend", "dist")

# =========================================================
# DB SESSION
# =========================================================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =========================================================
# AUTH HELPERS
# =========================================================
def get_current_user_id(
    username: str = Depends(auth.get_current_username),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.username == username).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user.id

# =========================================================
# API ROUTES (ALL APIs UNDER /api)
# =========================================================

# ---------- REGISTER ----------
@app.post("/api/register")
def register(data: schemas.UserRegister, db: Session = Depends(get_db)):
    if crud.get_user(db, data.username):
        raise HTTPException(status_code=400, detail="User already exists")

    user = models.User(
        username=data.username,
        password=auth.hash_password(data.password)
    )
    crud.create_user(db, user)
    return {"message": "User registered successfully"}

# ---------- LOGIN ----------
@app.post("/api/login")
def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = crud.get_user(db, data.username)

    if not user or not auth.verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = auth.create_token(user.username)
    return {"access_token": token}

# ---------- CREATE RECORD ----------
@app.post("/api/records")
def add_record(
    data: schemas.RecordCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    record = models.Record(
        title=data.title,
        description=data.description,
        user_id=user_id
    )
    return crud.create_record(db, record)

# ---------- READ RECORDS ----------
@app.get("/api/records")
def read_records(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    return crud.get_user_records(db, user_id)

# ---------- UPDATE RECORD ----------
@app.put("/api/records/{record_id}")
def update_record(
    record_id: int,
    data: schemas.RecordCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    record = crud.update_record(db, record_id, user_id, data)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record

# ---------- DELETE RECORD ----------
@app.delete("/api/records/{record_id}")
def delete_record(
    record_id: int,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    success = crud.delete_record(db, record_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Record not found")
    return {"message": "Record deleted successfully"}

# =========================================================
# FRONTEND (MUST BE LAST — DO NOT ADD ANYTHING BELOW)
# =========================================================
# 6️⃣ serve frontend assets
app.mount(
    "/assets",
    StaticFiles(directory=os.path.join(FRONTEND_DIST, "assets")),
    name="assets",
)

# 7️⃣ SPA fallback (MUST BE LAST)
@app.get("/{full_path:path}")
def serve_spa(full_path: str):
    return FileResponse(os.path.join(FRONTEND_DIST, "index.html"))

