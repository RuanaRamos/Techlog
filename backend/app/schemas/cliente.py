from pydantic import BaseModel, EmailStr, Field, field_validator
import phonenumbers


class CadastrarCliente(BaseModel):
    nome: str = Field(min_length=3, max_length=100)
    email: EmailStr
    telefone: str
    endereco: str = Field(min_length=5, max_length=200)

    @field_validator("nome")
    @classmethod
    def validar_nome(cls, valor):
     if not valor.replace(" ", "").isalpha():
        raise ValueError("O nome deve conter apenas letras.")

     return valor

    @field_validator("endereco")
    @classmethod
    def validar_endereco(cls, valor):
      caracteres_permitidos = valor.replace(" ", "").replace(",", "").replace(".", "").replace("-", "")
     
      if not caracteres_permitidos.isalnum():
            raise ValueError("Endereco invalido")
    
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
   
