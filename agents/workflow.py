import json
import re
from datetime import datetime
from pathlib import Path

from agents.author import create_author
from agents.editor import create_editor
from agents.storyteller import create_storyteller

MAX_REVISIONS = 2
LOG_FILE = Path("logs") / "workflow_log.txt"


def word_count(text):
    return len(text.split())


def extract_story(draft):
    match = re.search(r"STORY:\s*(.*?)(?:MORAL:|$)", draft, re.S)
    return match.group(1).strip() if match else draft.strip()


def is_approved(review):
    return re.search(r"VERDICT:\s*APPROVE", review, re.I) is not None


def log(title, text):
    LOG_FILE.parent.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(f"\n===== {stamp} | {title} =====\n{text}\n")


async def ask(agent_factory, task):
    import asyncio
    for wait in (21, 20, 40, 60):
        await asyncio.sleep(wait)
        try:
            agent = agent_factory()
            result = await agent.run(task=task)
            return result.messages[-1].content
        except Exception as e:
            if "429" not in str(e):
                raise
            print("Rate limit hit, waiting...")
    raise RuntimeError("Rate limit: gave up after retries")


async def run_workflow(request):
    target = request["story_request"]["target_word_count"]
    req_json = json.dumps(request, ensure_ascii=False, indent=2)

    def get_score(review):
        m = re.search(r"SCORE:\s*(\d+)", review)
        return int(m.group(1)) if m else 0

    draft = await ask(create_author, "REQUEST:\n" + req_json)
    log("author draft 1", draft)

    best = None  # (approved, score, draft)
    for attempt in range(MAX_REVISIONS + 1):
        story = extract_story(draft)
        wc = word_count(story)
        review_task = (
            "REQUEST:\n" + req_json
            + f"\n\nMEASURED_WORD_COUNT: {wc} (target: {target}, allowed range: {round(target*0.9)}-{round(target*1.1)})"
            + "\n\nDRAFT:\n" + draft
        )
        review = await ask(create_editor, review_task)
        log(f"editor review {attempt + 1} (words={wc})", review)

        approved = is_approved(review)
        key = (approved, get_score(review))
        if best is None or key >= (best[0], best[1]):
            best = (approved, get_score(review), draft)

        if approved or attempt == MAX_REVISIONS:
            break

        revise_task = (
            "REQUEST:\n" + req_json
            + "\n\nPREVIOUS DRAFT:\n" + draft
            + "\n\nEDITOR FEEDBACK:\n" + review
            + f"\n\nRevise the story. Target word count: {target}."
        )
        draft = await ask(create_author, revise_task)
        log(f"author revision {attempt + 1}", draft)

    draft = best[2]
    log("selected best draft", f"approved={best[0]} score={best[1]}\n{draft}")

    final_task = "REQUEST:\n" + req_json + "\n\nDRAFT:\n" + draft
    final = await ask(create_storyteller, final_task)
    log("storyteller final", final)

    # final re-check by the Editor (as in the assignment diagram)
    final_story = extract_story(final)
    check_task = (
        "REQUEST:\n" + req_json
        + f"\n\nMEASURED_WORD_COUNT: {word_count(final_story)} (target: {target}, allowed range: {round(target*0.9)}-{round(target*1.1)})"
        + "\n\nDRAFT:\n" + final
    )
    check = await ask(create_editor, check_task)
    log("editor final check", check)
    return final, draft

