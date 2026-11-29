
import os
import asyncio
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.models import UserMessage

client = OpenAIChatCompletionClient(
    model="gpt-4o-mini",
    api_key=os.environ["AVALAI_API_KEY"],
    base_url="https://api.avalai.ir/v1",
    model_info={
        "vision": False,
        "function_calling": False,
        "json_output": False,
        "family": "unknown",
        "structured_output": False,
    },
)

async def main():
    result = await client.create(
        [UserMessage(content="سلام، یک جمله کوتاه بگو.", source="user")]
    )
    print(result.content)
    await client.close()

asyncio.run(main())
