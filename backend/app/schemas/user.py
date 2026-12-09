from pydantic import BaseModel, EmailStr, Field, field_validator
import phonenumbers


class CreateUser(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    phone: str
    address: str = Field(min_length=5, max_length=200)
    password: str = Field(min_length=8, max_length=128)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.replace(" ", "").isalpha():
            raise ValueError("The name must contain only letters.")
        return value

    @field_validator("address")
    @classmethod
    def validate_address(cls, value):
        allowed_characters = (
            value.replace(" ", "")
            .replace(",", "")
            .replace(".", "")
            .replace("-", "")
        )
        if not allowed_characters.isalnum():
            raise ValueError("Invalid address.")
        return value

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        try:
            number = phonenumbers.parse(value, "DE")

            if not phonenumbers.is_valid_number(number):
                raise ValueError("Invalid phone number.")

            if number.country_code != 49:
                raise ValueError("Only German phone numbers are accepted.")

        except phonenumbers.NumberParseException:
            raise ValueError("Invalid phone number.")

        return value


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str

class LoginUser(BaseModel):
    email: EmailStr
    password: str