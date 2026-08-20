from fastapi import FastAPI
from app.routers.student import router_student

app = FastAPI()
app.include_router(router_student)

@app.get("/")
def home():
    return {
        "message": "API đang chạy!"
    }   