"""
FILE: app/raw_records.py

PURPOSE:
- Demonstrate how to READ records using RAW MySQL
- NO SQLAlchemy
- NO ORM
- Uses PyMySQL directly
"""

import pymysql
from fastapi import APIRouter, Depends, HTTPException

# ---------------- CREATE ROUTER ----------------
router = APIRouter()

# ---------------- RAW DB CONNECTION ----------------
def get_raw_connection():
    """
    Creates a direct MySQL connection.
    This bypasses SQLAlchemy completely.
    """
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",          # no password (your setup)
        database="djrec_db",
        cursorclass=pymysql.cursors.DictCursor
    )

# ---------------- RAW READ FUNCTION ----------------
def get_records_raw(user_id: int):
    """
    Reads records using RAW SQL (no ORM)
    """
    connection = get_raw_connection()

    try:
        with connection.cursor() as cursor:
            sql = """
                SELECT id, title, description, user_id
                FROM records
                WHERE user_id = %s
            """
            cursor.execute(sql, (user_id,))
            records = cursor.fetchall()
            return records
    finally:
        connection.close()

# ---------------- API ENDPOINT ----------------
@router.get("/records-raw")
def read_records_raw(user_id: int):
    """
    API endpoint that returns records as JSON
    """
    records = get_records_raw(user_id)

    if not records:
        return {
            "status": "success",
            "message": "No records found",
            "data": []
        }

    return {
        "status": "success",
        "count": len(records),
        "data": records
    }



# 🔹 CONNECT THIS FILE TO YOUR APP
# Open app/main.py
# 
# Add ONLY these 2 lines:

# from app.raw_records import router as raw_router
# app.include_router(raw_router)


# 🔹 HOW TO CALL THIS API
# URL
# GET http://127.0.0.1:8000/records-raw?user_id=1


# 🔹 SAMPLE JSON RESPONSE
# {
#   "status": "success",
#   "count": 2,
#   "data": [
#     {
#       "id": 1,
#       "title": "Test",
#       "description": "JWT working",
#       "user_id": 1
#     },
#     {
#       "id": 2,
#       "title": "Another",
#       "description": "Raw SQL",
#       "user_id": 1
#     }
#   ]
# }
