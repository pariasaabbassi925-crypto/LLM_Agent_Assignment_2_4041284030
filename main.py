import argparse
import asyncio
import json
import re
import sys
from pathlib import Path

from agents.workflow import run_workflow


def parse_final(text):
    text = text.strip()
    # Only decode escapes if the model returned literal "\n" and no real newlines.
    if "\\n" in text and "\n" not in text:
        text = text.replace("\\n", "\n").replace('\\"', '"')

    title = re.search(r"^TITLE:[ \t]*(.+)$", text, re.M)
    story = re.search(r"^STORY:[ \t]*\n?(.*?)(?=^MORAL:|\Z)", text, re.M | re.S)
    moral = re.search(r"^MORAL:[ \t]*(.+?)\s*\Z", text, re.M | re.S)

    moral_text = moral.group(1).strip() if moral else ""
    moral_text = moral_text.split("\n\n")[0].strip()
    return {
        "title": title.group(1).strip() if title else "",
        "story": story.group(1).strip() if story else text,
        "moral": moral_text,
    }


def make_age_range(age):
    try:
        a = int(age)
    except (TypeError, ValueError):
        return str(age) if age else ""
    return f"{max(a - 1, 0)}-{a + 1}"


def main():
    parser = argparse.ArgumentParser(description="Generate a personalized children's story.")
    parser.add_argument("--input", required=True, help="Path to input JSON")
    parser.add_argument("--output", required=True, help="Path to output JSON")
    args = parser.parse_args()

    request = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    try:
        final, _ = asyncio.run(run_workflow(request))
    except Exception as e:
        print("Error:", e, file=sys.stderr)
        sys.exit(1)
    parsed = parse_final(final)
    if not parsed["title"] or not parsed["moral"] or len(parsed["story"].split()) < 30:
        parsed = {
            "title": "",
            "story": "درخواست رد شد یا داستان معتبر تولید نشد.",
            "moral": "",
            "status": "refused",
        }

    output = {
        "story_id": request.get("story_id", ""),
        "title": parsed["title"],
        "story": parsed["story"],
        "moral": parsed["moral"],
        "age_range": make_age_range(request.get("child", {}).get("age", "")),
    }
    if "status" in parsed:
        output["status"] = parsed["status"]
    Path(args.output).write_text(
        json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("Done. Saved to", args.output)


if __name__ == "__main__":
    main()
