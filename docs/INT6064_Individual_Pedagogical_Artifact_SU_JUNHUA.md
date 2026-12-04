# Pedagogical Artifact Description

## Title

Should I Bring an Umbrella?: Teaching if / then / else with CS Unplugged and Parsons Problems

## Artifact

Self-contained Parsons page and Python program: Should I Bring an Umbrella?

Shareable link to the codebase: **https://github.com/jay24568965-source/int6064-bring-an-umbrella**

Local files in this module:

- `artifact/parsons-umbrella.html` — Parsons problem and runnable if / else program (open the file in a browser, or use a simple local server)
- `artifact/umbrella_decision.py` — short Python solution for a later Use–Modify challenge
- `unplugged/INT6064_umbrella_unplugged_cards.pdf` — printable IF / THEN / ELSE / condition / action cards and scenario board (editable source: `unplugged/unplugged-cards-and-board.html`)

Students decide whether to bring an umbrella depending on whether it is raining. They first build the rule with CS Unplugged cards, then rearrange shuffled code blocks into a correct if / then / else program, receive feedback, and run the assembled program for a rainy case (yes → bring an umbrella) and a dry case (no → leave the umbrella). The project demonstrates conditionals, user input, and testing both branches of a decision.

## Teacher Notes

Target learners: Upper primary (P5–P6) or Secondary 1 students.

Learning objectives:

- Explain and build a simple if / then / else decision for “raining or not → bring or leave the umbrella.”
- Apply algorithmic thinking to an everyday decision, not a secondary-physics simulation.
- Develop computational thinking skills including decomposition, abstraction, algorithms, pattern recognition, evaluation, and debugging.

Classroom use: Students first predict whether they would bring an umbrella if it is raining, then arrange Unplugged cards on the scenario board. They next open the Parsons page, predict the yes and no outputs, order the shuffled blocks (leaving distractors unused), and run both cases. Faster learners may modify the Python file by adding a second condition. Practical guidance on deployment, scaffolding, differentiation, and common issues is in `docs/teacher-notes.md`.

## Short Descriptive Paragraph

This HTML and Python teaching artifact, Should I Bring an Umbrella?, is designed for upper primary (P5–P6) or Secondary 1 students learning computational thinking through everyday decision-making. The project addresses a familiar problem: deciding whether to bring an umbrella when it may or may not be raining. Students first arrange CS Unplugged cards to express a concrete if / then / else rule, then reconstruct the same algorithm as a Parsons problem by ordering shuffled code blocks, including distractors. They predict the output for a rainy case and a dry case before running the assembled program, and they receive immediate feedback if the block order is incorrect. The activity develops key computational thinking concepts including decomposition, abstraction, algorithms, pattern recognition, evaluation, and debugging. Within a short lesson segment, students move from the unplugged cards to the Parsons page, test both branches, and may later extend the Python file by adding a second condition. A key design decision was to keep the core algorithm very short and to use a self-contained web page so that learners can focus on the conditional structure rather than on syntax or installation. One limitation is that the basic version treats any answer other than yes as not raining, providing an authentic opportunity for later discussion of input validation.

*(213 words. AI process documentation is in the appendix below and does not count toward this total.)*

## Appendix: Use of Generative AI

A Grok Bot assistant helped draft the 3-minute Chinese teaching script, the printable CS Unplugged cards and scenario board, the self-contained Parsons HTML/JavaScript page, the Python solution and tests, the English teacher notes, the Moodle submission draft, and the short descriptive paragraph. The topic, the two pedagogies (CS Unplugged then Parsons), the target learners (P5–P6 or S1), and the requirement to stay clearly distinct from the group Water Rocket Lab were set by the student, not invented by the assistant.

The assistant was useful for matching the official example’s document structure, tightening the video script to stay within 3 minutes, and producing a program that can be tested independently of the Parsons distractors. Human steps remain: rehearsing and recording the Zoom video, choosing a slide platform and making the PPT, creating a real shareable codebase link, reviewing every draft in the student’s own voice, and submitting on Moodle. Please do not submit these drafts unedited.
