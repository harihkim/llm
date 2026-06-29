from backend.app.core.exceptions import ModelCallFailerException
from backend.app.schemas.chat import Models
from litellm import completion
from litellm.litellm_core_utils.streaming_handler import CustomStreamWrapper
from litellm.types.utils import ModelResponse
import os


class LLMService:
    @staticmethod
    def get_llm_response(
        model_name: str,
        prompt: str,
        api_key: str,
        system_prompt: str = "You are a helpful assistant."
    ) -> ModelResponse | CustomStreamWrapper | None:
        try:
            return completion(
                model=model_name,
                api_key=api_key,
                messages=[
                    {
                        "role": "system",
                        "content": f"{system_prompt}.",
                    },
                    {"role": "user", "content": f"{prompt}"},
                ],
            )
        except Exception as e:
            print(f"Error: {e}")
            raise ModelCallFailerException(e)

    @staticmethod
    def improve_prompt_with_llm(prompt: str) -> str | None:
        res = LLMService.get_llm_response(
            model_name=Models.gpt,
            prompt=prompt,
            system_prompt="You are a prompt engineering assistant. Improve the given prompt.",
        )
        if not isinstance(res, ModelResponse):
            print("prompt improving failed")
            return None
        return res.choices[0].message.content
