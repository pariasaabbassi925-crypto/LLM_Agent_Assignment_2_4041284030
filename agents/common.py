import os
from autogen_ext.models.openai import OpenAIChatCompletionClient


def create_model_client():
    model_info = {
        "vision": False,
        "function_calling": False,
        "json_output": False,
        "family": "unknown",
        "structured_output": False,
    }
    avalai_key = os.environ.get("AVALAI_API_KEY")
    if avalai_key:
        base_url = os.environ.get("AVALAI_BASE_URL")
        if not base_url:
            raise RuntimeError("AVALAI_BASE_URL is not set.")
        return OpenAIChatCompletionClient(
            model=os.environ.get("AVALAI_MODEL", "gpt-4o-mini"),
            api_key=avalai_key,
            base_url=base_url,
            model_info=model_info,
        )
    return OpenAIChatCompletionClient(
        model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        api_key=os.environ["OPENAI_API_KEY"],
        model_info=model_info,
    )
