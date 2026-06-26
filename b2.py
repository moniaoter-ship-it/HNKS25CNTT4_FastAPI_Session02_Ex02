from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# Đổi endpoint sang students và trả về toàn bộ danh sách.
@app.get("/students")
def get_students():
    return students