import asyncio
import json
from pathlib import Path

from agents.storyteller import create_storyteller


async def main():
    request = json.loads(Path("examples/input_01.json").read_text(encoding="utf-8"))
    draft = Path("logs/author_test.txt").read_text(encoding="utf-8")
    task = (
        "REQUEST:\n" + json.dumps(request, ensure_ascii=False, indent=2)
        + "\n\nDRAFT:\n" + draft
    )
    storyteller = create_storyteller()
    result = await storyteller.run(task=task)
    text = result.messages[-1].content
    Path("logs/storyteller_test.txt").write_text(text, encoding="utf-8")
    print("Done. Saved to logs/storyteller_test.txt")


asyncio.run(main())
