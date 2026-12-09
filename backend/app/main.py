from fastapi import FastAPI
from backend.app.routes.user_routes import router

app = FastAPI(
    title="Techlog API",
    description="Platform for women to exchange skills and services",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to Techlog!"}


app.include_router(router)
