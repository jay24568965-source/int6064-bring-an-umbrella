# Teacher Notes

## Target learners

Upper primary pupils (P5–P6) or Secondary 1 students in a Hong Kong (or similar) classroom. The module uses an everyday weather decision, not secondary physics. It is designed to be clearly different from a water-rocket or flight-simulation sequence.

Learners are assumed to be new to, or only slightly familiar with, if / then / else. They do not need prior Python syntax. The default printable card set is English. The Parsons page opens in English. Students can switch it to Simplified Chinese (简体) or Traditional Chinese (繁體).

## Learning objectives

By the end of this short lesson segment, students can:

1. Explain a simple if / then / else decision in their own words: if it is raining, then bring an umbrella, else leave the umbrella at home.
2. Arrange CS Unplugged cards into that algorithm on the scenario board.
3. Rebuild the same algorithm as a Parsons problem, leave distractor blocks unused, and test both branches (yes and no) after first making a prediction.

Computational thinking is designed into the materials, not only named:

- **Decomposition:** the decision is split into one condition and two actions.
- **Abstraction:** a yes/no condition stands for the weather.
- **Algorithms:** the if / then / else sequence is the rule that is followed.
- **Pattern recognition:** the same rule appears first in cards and then in code.
- **Evaluation:** students predict, then run both the rainy case and the dry case.
- **Debugging:** wrong block order, a swapped THEN/ELSE, or a distractor produces immediate feedback (or a visibly wrong output).

## Classroom use

This is one tight segment inside a normal 35–40 minute lesson, not a full double period. The 3-minute video shows only the key pedagogical move.

Suggested flow for the fuller lesson:

1. **Hook (3–5 min).** Ask: “If it is raining when you leave home, do you bring an umbrella? What if it is not raining?” Collect two or three answers. State the single objective.
2. **CS Unplugged (8–10 min).** In pairs, students predict, then place the IF, condition, THEN, action, ELSE, and second action cards on the scenario board. One pair shares. If THEN and ELSE actions are swapped, ask what would happen on a rainy day before correcting it.
3. **Parsons problem (10–15 min).** Students open `parsons-umbrella.html`, predict the yes and no outputs, rearrange the shuffled blocks, press Check, and run both cases. Faster learners may open `umbrella_decision.py` and add a second condition (for example, if it is hot, wear a hat).
4. **Exit check (3–5 min).** “If I only change the condition to ‘it will rain tomorrow’, do the two actions need to swap places?” Expected answer: no.

## Deployment

- **Unplugged cards:** print the English set `unplugged/INT6064_umbrella_unplugged_cards.pdf` in colour, A4 landscape, preferably on thicker paper. The same English file is also saved as `unplugged/INT6064_umbrella_unplugged_cards_en.pdf`. Cut out the six cards. Copy one scenario board (page 5) per pair. Do **not** give students the teacher answer page (page 6). Black-and-white printing still works: IF is a sharp rectangle, THEN is rounded, ELSE has a dashed border, and the condition card has a double border. For a local class that needs Traditional Chinese action labels, the matching phrases are 帶上雨傘 and 把傘留在家裡.
- **Parsons page:** open `artifact/parsons-umbrella.html` in Chrome, Edge, or Firefox. Double-click the file, or from the `artifact` folder run `python3 -m http.server 8000` and visit `http://localhost:8000/parsons-umbrella.html`. No account, no installation, and no paid API are required. For a consistent filming layout, click **Demo shuffle** (演示用打乱 after switching to 简体, or 示範用打亂 in 繁體) or open the file with `?demo=1`.
- **Python extension:** Python 3 is optional and used only for the Use–Modify challenge. Run `python3 umbrella_decision.py` and type `yes` or `no`. Run `python3 test_umbrella_decision.py` to confirm both branches.
- **Grouping:** pairs for Unplugged; individuals or pairs at a computer for Parsons.
- **Language:** the page opens in English, so the interface, instructions, buttons, block labels, feedback, and run results are readable without changing a setting. Switch to **简体** or **繁體** when the class uses Chinese.

## Scaffolding

- Card colours match the code-block colours on the Parsons page (blue IF, green THEN, orange ELSE).
- Offer the sentence stem: “If …, then …, else ….”
- On the web page, students who struggle with dragging can use **加入**, ▲ and ▼, and × instead of drag-and-drop.
- The **提示 Hint** button gives up to three staged clues and does not dump the full answer at once.
- **隐藏 distractor** removes the two wrong blocks for students who need a shorter puzzle.
- Keep the completed Unplugged board visible while students move to the computer, so the pattern stays in view.

## Differentiation

- **Support:** hide distractors; allow more time on the cards; accept the on-screen yes/no buttons instead of typed input; work with a partner.
- **Core:** standard puzzle with two distractors; predict, Check, and run both branches.
- **Extension:** in `umbrella_decision.py`, uncomment the sketched second question or add a new if/else (hot → wear a hat; cold → wear a coat). Or change only the condition card to “tomorrow it will rain” and discuss why the actions stay in place.

## Common issues

| Issue | What you may see | What to do |
| --- | --- | --- |
| Wrong block order | `else` appears before `if`, or an action is placed above the condition | Ask students to point to the matching card on the board, then use Hint 1. |
| Confusing THEN and ELSE | “Bring an umbrella” is placed under ELSE; a rainy input then tells them to leave the umbrella | Run the rainy case and ask, “Does this match real life?” Swap the two action blocks. |
| yes/no input | Students type `YES`, `是`, `下雨`, `raining`, or leave a blank | The program treats `yes` / `y` / `是` / `下雨` as raining, and **any other answer as not raining**. Demonstrate one unexpected input and discuss this limitation. |
| Using a distractor | The block `if raining == "no":` or the unindented `print("今天一定要带伞。")` is in the program | The Check message names the distractor. If they run it anyway, the output is inverted or always tells them to bring an umbrella — useful debugging. |
| Thinking a second `if` is required | Students look for an “if it is not raining” card | Remind them that ELSE already covers the case when the condition is not true. |

## Assessment (formative)

- Unplugged: the board shows a complete if / then / else with actions in the sensible places.
- Parsons: Check is successful and both run buttons produce the matching advice.
- Exit question: changing only the condition does not require swapping THEN and ELSE.

## Known limitation

The basic program does not validate spelling or ask again if the input is unclear. This is intentional, so that beginners can see one short algorithm. It is a natural later discussion, not a defect to hide.
