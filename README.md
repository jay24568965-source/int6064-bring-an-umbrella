# Should I Bring an Umbrella?

INT6064 Individual Teaching Module (EdUHK, 2026–27S1, 01E)  
SU JUNHUA (苏俊华), student ID **11750909**  
Lecturer: Dr Fridolin TING

Shareable codebase: https://github.com/jay24568965-source/int6064-bring-an-umbrella

A short classroom module that teaches **if / then / else** through an everyday decision: if it is raining, bring an umbrella; else leave it at home. Students first use **CS Unplugged** cards, then a **Parsons problem** with a runnable program. The target group is upper primary (P5–P6) or Secondary 1. This is an everyday weather decision. It is separate from any water-rocket, flight, or palindrome lesson.

The 3-minute teaching video is a key segment of a normal lesson, not a full 40-minute class.

## What is in this repository

| Path | What it is |
| --- | --- |
| `artifact/parsons-umbrella.html` | Main coding artifact: shuffle, arrange, Check, and run yes/no |
| `artifact/umbrella_decision.py` | Short Python solution for a later Use–Modify step |
| `artifact/test_umbrella_decision.py` | Tests: yes → bring an umbrella; no → leave it |
| `artifact/test_parsons_page.py` | Structural checks for the Parsons page |
| `unplugged/INT6064_umbrella_unplugged_cards.pdf` | Printable cards and scenario board (6 A4 landscape pages) |
| `unplugged/unplugged-cards-and-board.html` | Editable print source for the PDF |
| `video-script/INT6064_umbrella_3min_video_script_zh.md` | Filming script only (Chinese, with timestamps). Not a program to run |
| `docs/teacher-notes.md` | Deployment, scaffolding, differentiation, common issues |
| `docs/short-descriptive-paragraph.md` | English paragraph, **213 words** |
| `docs/ai-use-appendix.md` | Short, honest AI-use note (not part of the 213 words) |
| `docs/INT6064_Individual_Pedagogical_Artifact_SU_JUNHUA.md` | Official example structure (Title / Artifact / Teacher Notes / Paragraph). A Word copy is the `.docx` beside it |
| `slides/INT6064_Individual_Teaching_Module_SU_JUNHUA.pptx` | Presentation slides for the individual teaching module (not the coding artifact) |

## How to open the Parsons page

1. Open `artifact/parsons-umbrella.html` in Chrome, Edge, or Firefox (double-click the file).
2. Or, in a terminal:

```bash
cd artifact
python3 -m http.server 8000
```

Then visit http://localhost:8000/parsons-umbrella.html

No account and no paid API are needed. Optional URL flags:

- `?demo=1` — fixed shuffle, useful when filming
- `?selftest=1` — runs built-in checks and should report `ALL TESTS PASSED  (17 checks)`

The page opens in **English**. No language setting is required. Press **简体** for Simplified Chinese or **繁體** for Traditional Chinese. Press **English** to return.

On the page: put unused distractors back on the left, press **Check**, predict the yes case, then run **Run: raining yes** and **Run: not raining no**. **Hide distractors** and **Hint** are scaffolding tools. In Chinese those controls are **隐藏 distractor** / **隱藏 distractor** and **提示 Hint**.

## How to print the Unplugged cards

1. Open `unplugged/INT6064_umbrella_unplugged_cards.pdf`.
2. Print in colour, A4 **landscape**, one set of cards plus one scenario board (page 5) per pair.
3. Do not hand out page 6 (teacher answer key).
4. To edit layout or wording, change `unplugged/unplugged-cards-and-board.html` and reprint to PDF from the browser.

Black-and-white printing still works: IF is a sharp rectangle, THEN is rounded, ELSE has a dashed border, and the condition card has a double border.

## How to run and test the Python program

```bash
cd artifact
python3 umbrella_decision.py
```

Type `yes` or `no` when asked. Expected results:

- `yes` → `带上雨伞。Bring an umbrella.`
- `no`  → `把伞留在家里。Leave the umbrella.`

Prove the algorithm, and check that the Parsons page file is intact:

```bash
python3 test_umbrella_decision.py
python3 test_parsons_page.py
```

A commented Modify challenge at the bottom of `umbrella_decision.py` invites students to add a second condition (for example, if it is hot, wear a hat).

## Filming script

`video-script/INT6064_umbrella_3min_video_script_zh.md` is the word-for-word Chinese script for recording the 3-minute teaching video. It is a filming script. A lecturer cloning this repository does not need to run it. The script’s own timing estimate is about **2 minutes 55 seconds** including short demo pauses (spoken time about **2 minutes 26 seconds**), and the recording must stay within 3:00. Both Unplugged and Parsons must be visible on camera. Classroom flow for a full lesson is in `docs/teacher-notes.md`.
