from pydantic import BaseModel
from typing import Any

class ChatResponse(BaseModel):
    success: bool
    session_id: str
    response: dict[str, Any]
    timestamp: str

print(ChatResponse.model_json_schema())