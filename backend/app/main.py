from fastapi import FastAPI, HTTPException, Query 
from app.database.database import conectar
from psycopg.errors import UniqueViolation
from app.schemas.cliente import CadastrarCliente, ClienteResposta  
from app.routes.cliente import router


app = FastAPI()
   

@app.get("/")
def home():
    return{"message": "Bem-vindo ao Tchlog Solutions!"}

app.include_router(router)