# LLM Agents - Assignment 2

**Student:** Parisa Abbasabadi
**Student ID:** 4041284030

A multi-agent system built with **AutoGen** that generates personalized children's stories. The system takes a child's profile (name, age, interests, and story requirements) and produces a short story with a title, the story text, and a moral.

## Agents

The system uses three agents that work in a loop:

1. **Author**: writes a draft story. The child is the main hero. The story uses short sentences and one dialogue per paragraph, and the moral appears only once.
2. **Editor**: reviews the draft. It scores the draft on 7 criteria (each 0-2), checks safety and length, and returns `VERDICT`, `SCORE`, `ISSUES`, and `FEEDBACK`. A draft is approved when the score is 8 or higher and the safety and length checks pass.
3. **Storyteller**: prepares the final version in the required format (`TITLE`, `STORY`, `MORAL`).

If the Editor does not approve the draft, the Author revises it. At most two revisions are made. After that, the latest draft goes to the Storyteller.

The word count is measured by Python code, not by the LLM. The Editor receives the measured count and only judges it.

## Project structure

