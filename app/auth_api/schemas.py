from pydantic import BaseModel, ConfigDict, EmailStr, Field



class SignupRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    first_name: str
    middle_initial: str | None = None
    last_name: str
    email: EmailStr
    password: str = Field(min_length=8)


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"