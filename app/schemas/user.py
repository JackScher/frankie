from pydantic import BaseModel, EmailStr, Field


class CreateUserDTO(BaseModel):
    """
    Data required to create a new user.
    """

    username: str
    first_name: str
    last_name: str
    email: EmailStr
    password: str = Field(min_length=8)
    is_2fa_enabled: bool
    is_notifications_enabled: bool
