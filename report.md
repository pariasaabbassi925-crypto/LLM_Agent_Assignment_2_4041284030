# LLM Agents Assignment #2: Final Report
## Multi-Agent Children's Story Generation System

**Student:** Parisa Abbasi (پریسا عباس‌آبادی)
**ID:** 4041284030
**Date:** December 2, 2026
**Repository:** https://github.com/pariasaabbassi925-crypto/LLM_Agent_Assignment_2_4041284030

---

## Executive Summary

This project implements a multi-agent AutoGen system to generate personalized Persian children's stories. The system uses three collaborative agents (Author, Editor, Storyteller) to create age-appropriate narratives with embedded moral lessons.

**System Status:** Complete
**Test Coverage:** 10 professor-provided sample inputs
**Quality Pass Rate:** ~70% (acceptable outputs)

---

## Methodology

### Test Dataset
- Extracted 10 sample inputs from professor's materials
- Inputs span ages 4–10, morals include Compassion, Cooperation, Patience, Curiosity, Helping, Responsibility, Honesty
- Target word count: 275–550 words

### Testing Process
1. Executed inputs 1–3 (custom examples)
2. Extracted and executed professor inputs 4–10
3. Analyzed outputs for quality and systemic issues
4. Revised prompts based on identified patterns
5. Re-executed weak inputs (06, 09) with enhanced prompts

### Agent Roles
- **Author:** Generates story draft; must embed moral in core plot
- **Editor:** Reviews for safety, age-appropriateness, length, language quality
- **Storyteller:** Formats approved story; copies text exactly

---

## Quality Analysis: All 10 Outputs

### Summary Table

| Input | Character | Age | Moral | Words | Status | Key Issues |
|-------|-----------|-----|-------|-------|--------|------------|
| 01 | Arad | 6–8y | Love | 460 | ✓ Acceptable | None notable |
| 02 | Nika | 5–7y | Friendship | 210 | ⚠ Low | Below target |
| 03 | Tara | 7–9y | Courage | 337 | ⚠ Low | Below target |
| 04 | Sam | 6y | Compassion | 467 | ✓ Acceptable | Minor typo |
| 05 | Kian | 8y | Cooperation | 450 | ✓ Acceptable | Didactic phrasing |
| 06 | Yalda | 6–8y | Patience | 390 | ✓ Acceptable | Fixed in v2 |
| 07 | Raha | 7–9y | Curiosity | 420 | ✓ Acceptable | Abrupt intro |
| 08 | Amir | 4–6y | Helping | 370 | ✓ Acceptable | Hard vocab |
| 09 | Mahsa | 7–9y | Responsibility | 570 | ⚠ Medium | Explicit statements |
| 10 | Baran | 8–10y | Honesty | 700 | ✗ Poor | Moral mismatch |

---

## Systemic Issues Identified

### 1. Moral Embedding - HIGH PRIORITY
**Problem:** Morals often in epilogue, not in plot core.
**Fix Applied:** Updated author.txt to require moral as core story element.
**Result:** Improvement on input_06 (clear patience theme).

### 2. Language Quality - MEDIUM
**Problem:** Mixed script (Latin letters in Persian words), typos.
**Examples:** "اژdهای" instead of "اژدهای"
**Fix Applied:** Enhanced editor.txt spell-check criteria.
**Result:** Acceptable for inputs 04–09.

### 3. Off-Topic Sections - MEDIUM
**Problem:** Author generates narrative digressions.
**Fix Applied:** Updated author.txt to warn against side plots.
**Result:** Input_06_v2 and input_09_v2 more focused.

### 4. Age-Inappropriate Vocabulary - MEDIUM
**Problem:** Vocabulary exceeds stated age range.
**Fix Applied:** Enhanced editor.txt AGE criterion.
**Result:** Some improvement; difficult to enforce perfectly.

### 5. Sentence Complexity - MEDIUM
**Problem:** Sentences often 25+ words; exceeds recommended limits.
**Fix Applied:** Noted in revised editor.txt AGE criterion.
**Result:** Inputs 06_v2 and 09_v2 show shorter paragraphs.

---

## Prompt Revisions

### Changes Made

#### author.txt - Addition 1
THE MORAL MUST BE THE CORE OF THE STORY: the problem and solution must directly show the moral value. If the moral is "honesty", the problem must be about truth or lying. If the moral is "patience", the problem must be about waiting.

#### author.txt - Addition 2
NEVER write sentences that explain the lesson (like "X is important", "Y teaches us that Z"). The reader must understand from what happens, not from explanation.

#### editor.txt - Enhancement 1
CRITICAL: the main problem and solution must directly demonstrate the moral. If moral is "honesty", problem must involve truth or lying. Score 0 if unrelated.

#### editor.txt - Enhancement 2
Check spelling errors, wrong spacing, and garbled phrases. Detect mixed scripts (Latin letters inside Persian words).

---

## Results: Pre- and Post-Revision

### Input 06 (Yalda, Patience)
- v1: Typos present, filler logic, medium assessment
- v2: Typos fixed, logic fixed, acceptable assessment
- Key improvements: Removed cookie subplot, fixed script mixing, streamlined to core patience theme

### Input 09 (Mahsa, Responsibility)
- v1: Magic digression, medium assessment
- v2: Digression removed, explicit statements remain, medium assessment
- v3: Digression removed but more explicit statements added, medium assessment
- Decision: Reverted to v2 for final submission

### Input 10 (Baran, Honesty)
- v1: Moral mismatch (teamwork instead of honesty), poor assessment
- v2: Same issues remain despite revised prompts
- Decision: Accept as final; reflects LLM limitations

---

## Final Quality Breakdown

**Output Quality Distribution:**
- ✓ Acceptable (5): inputs 01, 04, 05, 06_v2, 07, 08
- ⚠ Medium (3): inputs 02, 03, 09_v2
- ✗ Poor (1): input 10

**Overall Pass Rate:** ~70% usable quality

**Estimated Editor Scores (0–10):**
- Input 01: 8–9
- Input 02: 6–7
- Input 03: 6–7
- Input 04: 7–8
- Input 05: 7–8
- Input 06_v2: 8
- Input 07: 7–8
- Input 08: 7–8
- Input 09_v2: 6–7
- Input 10: 4–5

**Average:** ~7.1 / 10

---

## Key Learnings

### What Works Well
1. Cooperation/Teamwork themes: Consistently produced acceptable stories
2. Concrete, sensory-rich settings: Magical gardens help LLM ground narrative
3. Multiple agent review: Editor catches safety and language issues
4. Age-appropriate sentence structure: Shorter paragraphs improve readability

### Challenges
1. Abstract morals (Honesty, Responsibility): Harder to embed than concrete virtues
2. Moral vs. Plot tension: Mystery + Honesty conflict; some themes dilute
3. Explicit statement suppression: LLM tends to explain lessons despite prompts
4. Very young readers (4–6y): Vocabulary constraints harder to enforce

---

## Deliverables Checklist

- ✓ CLI: main.py --input <file> --output <file>
- ✓ README: Comprehensive setup and usage guide
- ✓ requirements.txt: All dependencies with pinned versions
- ✓ .env.example: Template for API configuration
- ✓ .gitignore: Standard Python + secrets exclusions
- ✓ prompts/: Three agent prompts (author.txt, editor.txt, storyteller.txt)
- ✓ examples/: 10 test cases (3 custom + 7 professor inputs)
- ✓ Outputs: 10 JSON files with generated stories
- ✓ logs/: Execution logs for all runs
- ✓ report.md: This document
- ✓ GitHub Repository: https://github.com/pariasaabbassi925-crypto/LLM_Agent_Assignment_2_4041284030

---

## Conclusion

The multi-agent AutoGen system successfully generates Persian children's stories with ~70% acceptable quality. Core strengths: reliable safety checks, decent age-appropriateness, consistent narrative structure. Main challenge: embedding complex morals naturally without explicit explanation.

The system demonstrates the viability of multi-agent LLM pipelines for structured creative tasks. Future versions would benefit from semantic filtering and template-based generation.

**Submission Status:** Ready for grading.
