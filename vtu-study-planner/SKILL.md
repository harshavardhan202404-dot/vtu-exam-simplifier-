---
name: "vtu-study-planner"
description: Build an exam-focused study output for VTU (Visvesvaraya Technological University) subjects under the 2025 scheme. Goes through as many previous-year VTU question papers as it can find (official vtu.ac.in first), ranks topics module-wise by priority, and turns the student's notes given in chat into the requested output as a file, with simple explanations and diagrams. Invoked as /vtu-study-planner. Use this whenever the user mentions VTU, a VTU subject or subject code, previous year question papers, "important questions", "what to study first", exam priority, module-wise topics, or shares notes to be simplified, prioritised or turned into exam answers, even if they never say "VTU study planner".
---

# VTU Study Planner (2025 scheme)

## Defaults (do not ask about these)
- **Scheme: 2025.** Use the 2025 scheme syllabus for the subject. Past papers from older schemes (2015, 2017, 2018, 2021, 2022) are still analysed, but only for topics that exist in the 2025 syllabus; mark them "older scheme".
- **Papers: as many as possible.** Do not stop at 5 years. Go back as far as papers can be found, covering every session (Dec/Jan, Jun/Jul, supplementary/makeup). Recent sessions get more weight; older ones still count.
- **Output: always a file, nothing extra.** Deliver the result as a file (default `.docx`; use the format the user names, e.g. PDF). Follow the `docx` or `pdf` skill for building it. In the chat reply give only the file, at most one short line. No summaries of the work, no explanations of method, no offers, no extra information.
- **Notes given in chat are the input.** When the user pastes or uploads notes, start working immediately. Infer subject, module and topics from the notes. Do not ask questions unless the subject truly cannot be inferred; in that case ask one short question.

## VTU exam facts that shape the output
- A SEE paper is usually 100 marks, 3 hours, 5 modules. Each module has **two full questions; the student answers one from each module**. Rank priority **per module** and make sure Tier A topics cover both questions.
- Each full question has sub-parts (a, b, c), often 6+7+7, 8+8+4 or 10+10. Sub-part marks matter more than question count.

## Workflow

### 1. Identify the subject
From the notes, the user's message, or the subject code. Fetch the 2025 scheme syllabus for it (vtu.ac.in) to get the module-wise topic list.

### 2. Collect the question papers
Read `references/fetching-papers.md` and follow it. Search for every session available, not just five years. Keep a log of sessions found and not found. Never invent questions. If sources are limited, say so inside the output file (a one-line "Coverage" note), not in the chat.

### 3. Extract and tag questions
For every sub-question record `year` (e.g. "2024-Jun"), `module` (1-5, mapped to the 2025 syllabus), `question`, `topic` (one normalised name per topic across all years), `marks`. Save as JSON and run:
```bash
python scripts/rank_topics.py tagged_questions.json --out ranking.md
```
Sanity-check the ranking and fix mis-tagged or duplicate topics before using it.

### 4. Combine with the student's notes
1. Match the notes against the ranked topics per module.
2. Produce the output the user asked for from **their notes first**: priority-tagged revision notes (default), short or long exam answers sized to marks, flashcards, quiz, cheat sheet, definition/formula list. See `references/output-formats.md`.
3. Add missing high-priority topics, clearly marked "added, not in your notes". Quietly correct errors in the notes.
4. Order content by priority: Tier A first within each module, then B, then C.

### 5. Simple explanations (inside the file)
For each concept: one-line plain-words meaning, everyday analogy if it helps, tiny example, and "how to write it in the exam" (key words, typical marks). Explain small building-block terms before the concept that needs them.

### 6. Diagrams (inside the file)
Add a clean, exam-redrawable diagram wherever a concept has structure, flow, layers, states or comparison. Build diagrams as images (e.g. matplotlib/graphviz/SVG rendered to PNG) so they embed in the file, with a 2-4 line explanation under each and the labels to include for marks.

### 7. File contents (default layout)
1. Coverage line (sessions analysed, scheme).
2. Module-wise priority table (rank, topic, years seen, typical marks, tier).
3. For each module: the student's notes turned into the requested output, in priority order, with simple explanations and diagrams.
4. Gaps added from past papers.
5. Short time plan if the user asked for one.

## Quality rules
- Say "appears in 6 of 14 sessions", never "will definitely come".
- Be accurate; flag uncertainty (scanned PDFs, missing sessions) inside the file only.
- Present the finished file with `present_files` and stop.
