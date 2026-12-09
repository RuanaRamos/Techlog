
from fastapi import APIRouter, HTTPException, Query
from psycopg.errors import UniqueViolation

from app.database.database import conectar
from backend.app.schemas.user import CreateUser, UserResponse, LoginUser

from app.security.password import gerar_hash, verificar_senha 

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/", response_model=dict, status_code=201)
def create_user(user: CreateUser):
    senha_hash = gerar_hash(user.password)
    
    connection = conectar()
    cursor = connection.cursor()
    

    try:
        cursor.execute(
            """
            INSERT INTO users (name, email, phone, address, password_hash)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (user.name, user.email, user.phone, user.address, senha_hash)
        )

        connection.commit()

    except UniqueViolation:
        connection.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email or phone already registered."
        )

    finally:
        cursor.close()
        connection.close()

    return {"message": "User created successfully."}


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    connection = conectar()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT id, name, email, phone FROM users WHERE id = %s",
            (user_id,)
        )

        result = cursor.fetchone()

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="User not found."
            )

        return UserResponse(
            id=result[0],
            name=result[1],
            email=result[2],
            phone=result[3]
        )

    finally:
        cursor.close()
        connection.close()


@router.get("/", response_model=list[UserResponse])
def list_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100)
):
    connection = conectar()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT id, name, email, phone
            FROM users
            ORDER BY id
            LIMIT %s OFFSET %s
            """,
            (limit, skip)
        )

        results = cursor.fetchall()

        users = [
            UserResponse(
                id=row[0],
                name=row[1],
                email=row[2],
                phone=row[3]
            )
            for row in results
        ]

        return users

    finally:
        cursor.close()
        connection.close()


@router.put("/{user_id}")
def update_user(user_id: int, user: CreateUser):
    connection = conectar()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            UPDATE users
            SET name = %s, email = %s, phone = %s, address = %s
            WHERE id = %s
            RETURNING id
            """,
            (user.name, user.email, user.phone, user.address, user_id)
        )

        result = cursor.fetchone()

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="User not found."
            )

        connection.commit()

    except UniqueViolation:
        connection.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email or phone already registered."
        )

    finally:
        cursor.close()
        connection.close()

    return {"message": "User updated successfully."}



@router.delete("/{user_id}")
def delete_user(user_id: int):
    connection = conectar()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM users WHERE id = %s RETURNING id",
            (user_id,)
        )

        result = cursor.fetchone()

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="User not found."
            )

        connection.commit()

    except HTTPException:
        raise

    except Exception:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail="Error deleting user."
        )

    finally:
        cursor.close()
        connection.close()

    return {"message": "User deleted successfully."}

@router.post("/login")
def login(user: LoginUser):
    connection = conectar()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            SELECT id, email, password_hash
            FROM users
            WHERE email = %s
            """,
            (user.email,)
        )

        result = cursor.fetchone()

        if result is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password."
            )

        if not verificar_senha(user.password, result[2]):
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password."
            )
        
    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Error during login."
        )

    finally:
        cursor.close()
        connection.close()



