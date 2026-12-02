from fastapi.testclient import TestClient
from app.main import app
from app.routes import cliente
from unittest.mock import Mock, patch

client = TestClient(app)
conexao_falsa = Mock()
cursor_falso = Mock()


def test_home():
    response = client.get("/")
    
    assert response.status_code == 200
    assert "message" in response.json()


def test_cadastrar_cliente_com_dados_invalidos():
    dados_cliente ={
        "nome": "",
        "email": "email@test.com",
        "telefone": "+491234567003",
        "endereco": "Rua Exemplo, 123"
    }

    response = client.post("/clientes", json=dados_cliente)

    assert response.status_code == 422 


def test_cadastrar_email_invalido():
    dados_cliente ={
        "nome": "Cliente Teste",
        "email": "",
        "telefone": "+491234567103",
        "endereco": "Ruaaa Exemplo, 123"
    }

    response = client.post("/clientes", json=dados_cliente)

    assert response.status_code == 422


def teste_cadastrar_telefone_invalido():
    dados_cliente ={
        "nome": "Cliente Teste",
        "email": "email123@test.com",
        "telefone": "+551234568103",
        "endereco": "Rua Exemplo, 123"
    }

    response = client.post("/clientes", json=dados_cliente)

    assert response.status_code == 422


def test_email_duplicado():
    dados_invalidos = {
        "nome": "Cliente Testeee",
        "email": "email123@test.com",
        "telefone": "+49567787103",
        "endereco": "Ruaaa Exempl, 123"
    }

    response = client.post("/clientes", json=dados_invalidos)
    assert response.status_code == 409


def test_telefone_vazio():
    dados_cliente = {
        "nome": "Cliente Teste",
        "email": "email@test.com",
        "telefone": "",
        "endereco": "Rua Exemplo, 123"
    }

    response = client.post("/clientes", json=dados_cliente)
    assert response.status_code == 422

conexao_falsa.cursor.return_value = cursor_falso 

cursor_falso.fetchone.return_value = (
    1, 
    "Cliente Teste", 
    "email@test.com", 
    "+4915123456789", 
    "Rua Exemplo, 123"
    )

def test_cadastrar_cliente_valido():
    dados_cliente = {
        "nome": "Cliente Teste",
        "email": "email@test.com",
        "telefone": "+4915123456789",
        "endereco": "Rua Exemplo, 123"
    }

    cursor_falso.reset_mock()

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.post("/clientes", json=dados_cliente)

    cursor_falso.execute.assert_called_once_with(
    "INSERT INTO clientes (nome, email, telefone, endereco) VALUES (%s, %s, %s, %s)",
    ("Cliente Teste", "email@test.com", "+4915123456789", "Rua Exemplo, 123")
)   
    print(response.status_code)
    print(response.json())  
    print(cursor_falso.execute.call_args_list) 

    cursor_falso.execute.assert_called_once()
    assert response.status_code == 200
    assert response.json()["message"] == "Cliente cadastrado com sucesso."

    
def test_buscar_cliente_por_id():
    cursor_falso.reset_mock()

    cursor_falso.fetchone.return_value = (
        
        1, 
        "Cliente Teste", 
        "email@test.com", 
        "+4915123456789", 
        "Rua Exemplo, 123"  
    )


    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.get("/clientes/1")

        assert response.status_code == 200
        assert response.json() ["id"] == 1
        assert response.json() ["nome"] == "Cliente Teste"


def test_buscar_cliente_nao_encontrado():
    cursor_falso.reset_mock()
    cursor_falso.fetchone.return_value = None

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.get("/clientes/999")

        assert response.status_code == 404
        assert response.json() ["detail"] == "Cliente não encontrado."


def test_listar_clientes():
    cursor_falso.reset_mock()

    cursor_falso.fetchall.return_value =[
        (
            1,
            "Cliente Teste",
            "email@test.com",
            "+4915123456789",
            "Rua Exemplo, 123"
        ),
        (
            2,
            "Cliente Teste 2",
            "email2@test.com",
            "+4915123456789",
            "Rua Exemplo, 123"
    )]

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.get("/clientes")

        assert response.status_code == 200
        assert len(response.json()) == 2


def test_atualizar_cliente():
    cursor_falso.reset_mock()
    conexao_falsa.reset_mock()
    
    cursor_falso.fetchone.return_value = (1,)
    
    dados_cliente ={
        "nome": "Cliente Atualizado",
        "email": "email.atualizado@test.com",
        "telefone": "+4915123456789",
        "endereco": "Rua Exemplo, 123"
    }

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.put("/clientes/1", json=dados_cliente)

    assert response.status_code ==200
    assert response.json()["message"] == "Cliente atualizado com sucesso."
    assert cursor_falso.execute.call_count == 2

    cursor_falso.execute.assert_any_call(
    "UPDATE clientes SET nome = %s, email = %s, telefone = %s, endereco = %s WHERE id = %s",
    ("Cliente Atualizado", "email.atualizado@test.com", "+4915123456789", "Rua Exemplo, 123", 1)
)


def test_atualizar_cliente_nao_encontrado():
    cursor_falso.reset_mock()
    conexao_falsa.reset_mock()

    cursor_falso.fetchone.return_value = None

    dados_cliente ={
        "nome": "Cliente Atualizado",   
        "email": "email.atualizado@test.com",
        "telefone": "+4915123456789",
        "endereco": "Rua Exemplo, 123"
    }

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.put("/clientes/999", json=dados_cliente)
        assert response.status_code == 404
        assert response.json()["detail"] == "Cliente não encontrado."   

def test_deletar_cliente():
    cursor_falso.reset_mock()
    conexao_falsa.reset_mock()

    cursor_falso.fetchone.return_value = (1,)

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.delete("/clientes/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Cliente deletado com sucesso."
    assert cursor_falso.execute.call_count == 2

    cursor_falso.execute.assert_any_call(
        "DELETE FROM clientes WHERE id = %s",
        (1,)
    )

def test_deletar_cliente_nao_encontrado():
    cursor_falso.reset_mock()
    conexao_falsa.reset_mock()

    cursor_falso.fetchone.return_value = None

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.delete("/clientes/99")
        assert response.status_code == 404
        assert response.json()["detail"] == "Cliente não encontrado."

def test_deletar_cliente_erro():
    cursor_falso.reset_mock()
    conexao_falsa.reset_mock()

    cursor_falso.fetchone.return_value = (1,)

    cursor_falso.execute.side_effect = [None, Exception("Erro ao deletar cliente.")]

    with patch("app.routes.cliente.conectar", return_value=conexao_falsa):
        response = client.delete("/clientes/1")
        assert response.status_code == 500
        assert response.json()["detail"] == "Erro ao deletar o cliente."
        conexao_falsa.rollback.assert_called_once()

def test_cadastrar_cliente_nome_invalido():
    dados = {
        "nome": "Maria123",
        "email": "maria@test.com",
        "telefone": "+4915123456789",
        "endereco": "Rua Exemplo, 123"
    }

    response = client.post("/clientes", json=dados)

    assert response.status_code == 422

def test_cadastrar_cliente_endereco_invalido():
    dados = {
        "nome": "Maria Silva",
        "email": "maria@test.com",
        "telefone": "+4915123456789",
        "endereco": "Rua @#$"
    }

    response = client.post("/clientes", json=dados)

    assert response.status_code == 422