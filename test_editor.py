import asyncio
import json
from pathlib import Path

from agents.editor import create_editor


async def main():
    request = json.loads(Path("examples/input_01.json").read_text(encoding="utf-8"))
    draft = Path("logs/author_test.txt").read_text(encoding="utf-8")
    story_part = draft.split("STORY:", 1)[-1]
    word_count = len(story_part.split())
    target = request["story_request"]["target_word_count"]
    task = (
        "REQUEST:\n" + json.dumps(request, ensure_ascii=False, indent=2)
        + f"\n\nMEASURED_WORD_COUNT: {word_count} (target: {target}, allowed range: {round(target*0.9)}-{round(target*1.1)})"
        + "\n\nDRAFT:\n" + draft
    )
    editor = create_editor()
    result = await editor.run(task=task)
    text = result.messages[-1].content
    Path("logs/editor_test.txt").write_text(text, encoding="utf-8")
    print("Done. Measured words:", word_count)


asyncio.run(main())
