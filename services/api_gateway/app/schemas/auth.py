from pydantic import BaseModel, EmailStr, Field, Optional


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    # refresh_token: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    username: Optional[str] = Field(default=None, min_length=3, max_length=255)
