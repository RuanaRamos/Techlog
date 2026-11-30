from fastapi import APIRouter, HTTPException, Query
from psycopg.errors import UniqueViolation

from app.database.database import conectar
from app.schemas.cliente import CadastrarCliente, ClienteResposta

router = APIRouter(
    prefix="/clientes",
    tags=["Clientes"]
)

@router.get("/{cliente_id}", response_model=ClienteResposta)
def buscar_cliente(cliente_id: int):

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute(
            "SELECT * FROM clientes WHERE id = %s",
            (cliente_id,)
        )

        resultado = cursor.fetchone()

        if resultado is None:
            raise HTTPException(
                status_code=404,
                detail="Cliente não encontrado."
            )

        return ClienteResposta(
            id=resultado[0],
            nome=resultado[1],
            email=resultado[2],
            telefone=resultado[3]
        )

    finally:
        cursor.close()
        conexao.close()

@router.post("/", response_model=dict)
def cadastrar_cliente(cliente: CadastrarCliente):

  conexao = conectar()
  cursor = conexao.cursor()
  try:
      cursor.execute(
          "INSERT INTO clientes (nome, email, telefone, endereco) VALUES (%s, %s, %s, %s)",
          (cliente.nome, cliente.email, cliente.telefone, cliente.endereco)
      ) 

      conexao.commit()

  except UniqueViolation:
      conexao.rollback()
      raise HTTPException(status_code=409, detail="Email ou Telefone já cadastrado.") 
      
  finally:   
   
   cursor.close()
   conexao.close()

  return {"message": "Cliente cadastrado com sucesso."}

@router.put("/{cliente_id}")
def atualizar_cliente(cliente_id: int, cliente: CadastrarCliente):
   conexao =conectar()
   cursor = conexao.cursor()

   try:

    cursor.execute("SELECT id FROM clientes WHERE id = %s", (cliente_id,))
    
    resultado = cursor.fetchone()

    if resultado is None:
     raise HTTPException(status_code=404, detail="Cliente não encontrado.")

    
    cursor.execute(
                "UPDATE clientes SET nome = %s, email = %s, telefone = %s, endereco = %s WHERE id = %s",
                (cliente.nome, cliente.email, cliente.telefone, cliente.endereco, cliente_id)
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

@router.delete("/{cliente_id}")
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

       except HTTPException:
        raise

       except Exception as e:
        conexao.rollback()
        raise HTTPException(
            status_code=500,
            detail="Erro ao deletar o cliente."
        )
       finally:
        cursor.close()
        conexao.close() 

       return {"message": "Cliente deletado com sucesso."}

@router.get("/", response_model=list[ClienteResposta])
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