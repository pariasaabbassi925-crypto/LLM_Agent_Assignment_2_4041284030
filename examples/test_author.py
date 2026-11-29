import asyncio
import json
from pathlib import Path

from agents.author import create_author


async def main():
    data = json.loads(Path("examples/input_01.json").read_text(encoding="utf-8"))
    task = (
        "Write a story for this input:\n"
        + json.dumps(data, ensure_ascii=False, indent=2)
    )
    author = create_author()
    result = await author.run(task=task)
    text = result.messages[-1].content
    Path("logs").mkdir(exist_ok=True)
    Path("logs/author_test.txt").write_text(text, encoding="utf-8")
    print("Done. Output saved to logs/author_test.txt")
    print("Word count (approx):", len(text.split()))


asyncio.run(main())
