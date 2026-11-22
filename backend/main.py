from fastapi import FastAPI, HTTPException, Query 
from database import conectar
from pydantic import BaseModel, EmailStr, Field, field_validator
import phonenumbers
from psycopg.errors import UniqueViolation


app = FastAPI()

class CadastrarCliente(BaseModel):
    nome: str = Field(min_length=3, max_length=100, strip_whitespace=True)
    email: EmailStr
    telefone: str

    @field_validator("nome")
    @classmethod
    def validar_nome(cls, valor):
     if not valor.replace(" ", "").isalpha():
        raise ValueError("O nome deve conter apenas letras.")

     return valor

    @field_validator("telefone")
    @classmethod
    def validar_telefone(cls, valor):
        try:
            numero = phonenumbers.parse(valor, "DE")
            if not phonenumbers.is_valid_number(numero):
                raise ValueError("Número de telefone inválido.")
            if numero.country_code != 49:
                raise ValueError("Aceitamos somente números da Alemanha.")
            
        except phonenumbers.NumberParseException:
            raise ValueError("Número de telefone inválido.")

        return valor

class ClienteResposta(BaseModel):
    id: int 
    nome: str
    email: EmailStr
    telefone: str    
   

@app.get("/")
def home():
    return{"message": "Bem-vindo ao Tchlog Solutions!"}

@app.get("/clientes/{cliente_id}")
def buscar_cliente(cliente_id: int):

    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT * FROM clientes WHERE id = %s", (cliente_id,)
        )

    resultado = cursor.fetchone()

    if resultado is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado.")

    cliente = ClienteResposta(
        id=resultado[0],
        nome=resultado[1],
        email=resultado[2],
        telefone=resultado[3]
    )

    cursor.close()
    conexao.close()

    return cliente

@app.post("/clientes")
def cadastrar_cliente(cliente: CadastrarCliente):

  conexao = conectar()
  cursor = conexao.cursor()
  try:
      cursor.execute(
          "INSERT INTO clientes (nome, email, telefone) VALUES (%s, %s, %s)",
          (cliente.nome, cliente.email, cliente.telefone)
      ) 

      conexao.commit()

  except UniqueViolation:
      conexao.rollback()
      raise HTTPException(status_code=409, detail="Email ou Telefone já cadastrado.") 
      
  finally:   
   
   cursor.close()
   conexao.close()

  return {"message": "Cliente cadastrado com sucesso."}

@app.put("/clientes/{cliente_id}")
def atualizar_cliente(cliente_id: int, cliente: CadastrarCliente):
   conexao =conectar()
   cursor = conexao.cursor()

   cursor.execute("SELECT id FROM clientes WHERE id = %s", (cliente_id,))
  
   resultado = cursor.fetchone()

   if resultado is None:
      raise HTTPException(status_code=404, detail="Cliente não encontrado.")

   try:
         cursor.execute(
            "UPDATE clientes SET nome = %s, email = %s, telefone = %s WHERE id = %s",
            (cliente.nome, cliente.email, cliente.telefone, cliente_id)
         )

         conexao.commit()  

   except UniqueViolation:
            conexao.rollback()
            raise HTTPException(
                status_code=409,
                detail="Email ou telefone já cadastrado."
            )

   finally: 
       
    cursor.close()
    conexao.close() 

   return {"message": "Cliente atualizado com sucesso."}     

@app.delete("/clientes/{cliente_id}")
def deletar_cliente(cliente_id: int):
       conexao = conectar()
       cursor = conexao.cursor()
       try:
        cursor.execute(
           "SELECT id FROM clientes WHERE id = %s", (cliente_id,)
           )
        resultado = cursor.fetchone()

        if resultado is None:
           raise HTTPException(status_code=404, detail="Cliente não encontrado.")

        cursor.execute("DELETE FROM clientes WHERE id = %s", (cliente_id,))
        conexao.commit()
 
       finally:
        cursor.close()
        conexao.close() 

       return {"message": "Cliente deletado com sucesso."}
   
@app.get("/clientes", response_model=list[ClienteResposta])
def listar_clientes(skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100)):

    conexao  = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("SELECT * FROM clientes LIMIT %s OFFSET %s",
    (limit, skip))
        resultados = cursor.fetchall()

        clientes = []

        for resultado in resultados:
            cliente = {
            "id": resultado[0],
            "nome": resultado[1],
            "email": resultado[2],
            "telefone": resultado[3]
        }
    
            clientes.append(cliente)

    finally:
        cursor.close()
        conexao.close()

    return clientes 