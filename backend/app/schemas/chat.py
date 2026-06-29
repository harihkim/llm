from pydantic import BaseModel
from enum import Enum

class Models(str, Enum):
    gpt = "gpt"
    llama = "llama"
    fallback = "llama"


class ChatRequest(BaseModel):
    user_message: str
    model_name: Models
