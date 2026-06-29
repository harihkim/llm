from backend.app.schemas.chat import ChatRequest
from backend.app.services.llm import LLMService
from fastapi import APIRouter, HTTPException
from litellm import ModelResponse





router = APIRouter()

@router.post("/chat")
def chat(chat_request: ChatRequest):

    if chat_request.model_name == "gpt":
        message = LLMService.get_llm_response(
            "groq/openai/gpt-oss-20b", chat_request.user_message, tries=3
        )
    elif chat_request.model_name == "llama":
        message = LLMService.get_llm_response(
            "groq/meta-llama/llama-4-scout-17b-16e-instruct",
            chat_request.user_message,
            tries=3,
        )
    else:
        raise HTTPException(status_code=400, detail="Unknown model")
    match message:
        case None:
            raise HTTPException(
                status_code=500, detail="Error: failed to generate message"
            )
        case _ if type(message) is ModelResponse:
            return {"message": message}
        case _:
            raise HTTPException(
                status_code=500, detail="error: failed to generate message"
            )
