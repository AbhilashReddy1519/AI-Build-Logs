from pydantic import BaseModel, Field
from typing import Literal

Role = Literal["system", "user", "assistant"]

class Message(BaseModel):
  role: Role
  content: str = Field(min_length=1)