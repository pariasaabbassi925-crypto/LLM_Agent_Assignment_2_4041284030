# Personalized Children's Story Generator (AutoGen)

Multi-agent system (AutoGen AgentChat) that writes a personalized bedtime story for a child.
Three agents: **Author** (drafts), **Editor** (reviews and scores), **Storyteller** (final text).

## Setup

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt

Copy `.env.example` to `.env` (or set environment variables) and fill in your own key:
`AVALAI_API_KEY`, `AVALAI_BASE_URL` (https://api.avalai.ir/v1), `AVALAI_MODEL` (gpt-4o-mini).

Never commit real keys. `.env` is in `.gitignore`.

## Run

    python main.py --input examples/input_01.json --output examples/output_01.json

Input keys: `child_name`, `age`, `interests`, `theme`, `setting`, `characters`, `ending`, `target_word_count`.
Output keys: `story_id`, `title`, `story`, `moral`, `age_range`.

## Workflow

1. Author writes a draft (Python counts the words).
2. Editor scores it (7 criteria, 0-2 each, SCORE out of 10) and returns VERDICT, ISSUES, FEEDBACK.
3. If VERDICT is REVISE, Author revises. At most 2 revisions.
4. Storyteller turns the latest draft into the final story.

Full trace: `logs/workflow_log.txt`.

## Tested

- Connection test (`test_connection.py`).
- One full run on `input_01` (child 7 years old, space and dinosaurs). Final story: 401 words.
- Editor scores in that run: 7, 7, 9. All three verdicts were REVISE.

## Known limitations

- The editor never returned APPROVE in the test run, so the story went to the Storyteller after 2 revisions, as designed.
- Word count is checked by Python, but LENGTH and SAFETY ratings come from the LLM and may not match the count.
- Some sentences are still long for a 7-year-old, and the story has many characters for its length.
- Only 2 example inputs are tested so far. Safety with inappropriate input is not tested yet.
- Output depends on the model and provider; the same input may give different text.
