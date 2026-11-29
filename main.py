import argparse
import asyncio
import json
import re
from pathlib import Path

from agents.workflow import run_workflow


def parse_final(text):
    text = text.replace("\\n", "\n")
    title = re.search(r"TITLE:\s*(.*)", text)
    story = re.search(r"STORY:\s*(.*?)(?:MORAL:|$)", text, re.S)
    moral = re.search(r"MORAL:\s*(.*)", text, re.S)
    return {
        "title": title.group(1).strip() if title else "",
        "story": story.group(1).strip() if story else text.strip(),
        "moral": moral.group(1).strip() if moral else "",
    }


def main():
    parser = argparse.ArgumentParser(description="Generate a personalized children's story.")
    parser.add_argument("--input", required=True, help="Path to input JSON")
    parser.add_argument("--output", required=True, help="Path to output JSON")
    args = parser.parse_args()

    request = json.loads(Path(args.input).read_text(encoding="utf-8"))
    final, _ = asyncio.run(run_workflow(request))
    parsed = parse_final(final)

    output = {
        "story_id": request.get("story_id", ""),
        "title": parsed["title"],
        "story": parsed["story"],
        "moral": parsed["moral"],
        "age_range": str(request.get("child", {}).get("age", "")),
    }
    Path(args.output).write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Done. Saved to", args.output)


if __name__ == "__main__":
    main()
