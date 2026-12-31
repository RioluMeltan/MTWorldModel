"""R-10 — build the BLACK BOX Lab proposal deck from the R-04 outline.

Run with a python that has python-pptx installed:

    python slides/build_deck.py

Writes slides/BLACK-BOX-Lab-proposal.pptx. Every number on the slides is
copied from reports/lab_evaluation.md (seed 2027, 12 two-world cases) or
from docs/00-BRIEF.md / docs/03-LADDER.md. Screenshots in slides/assets/
were captured from the live lesson at 1320 px desktop width, seed 0.
The team name is Barmp; affiliations and individual roles remain placeholders
for the lead (see progress/lead.md); never commit private identifiers.
"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE / "BLACK-BOX-Lab-proposal.pptx"

BG = "08151C"
PANEL = "102630"
PANEL2 = "173A45"
BORDER = "36626B"
TEXT = "E7F4F4"
MUTED = "B2C9CA"
ACCENT = "D5F174"
TEAL = "8BCECA"
FONT = "Segoe UI"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def new_slide():
    slide = prs.slides.add_slide(BLANK)
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor.from_string(BG)
    return slide


def textbox(slide, l, t, w, h, paras, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = para.get("align", PP_ALIGN.LEFT)
        p.space_after = Pt(para.get("space_after", 6))
        p.space_before = Pt(para.get("space_before", 0))
        p.line_spacing = para.get("line_spacing", 1.05)
        for spec in para.get("runs", [para]):
            run = p.add_run()
            run.text = spec["text"]
            font = run.font
            font.name = FONT
            font.size = Pt(spec.get("size", para.get("size", 14)))
            font.bold = spec.get("bold", para.get("bold", False))
            font.italic = spec.get("italic", para.get("italic", False))
            font.color.rgb = RGBColor.from_string(
                spec.get("color", para.get("color", TEXT))
            )
    return box


def shape(slide, l, t, w, h, kind=MSO_SHAPE.ROUNDED_RECTANGLE, fill=PANEL,
          line=BORDER, radius=0.06, line_w=1.0):
    s = slide.shapes.add_shape(kind, Inches(l), Inches(t), Inches(w), Inches(h))
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = RGBColor.from_string(fill)
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = RGBColor.from_string(line)
        s.line.width = Pt(line_w)
    s.shadow.inherit = False
    if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            s.adjustments[0] = radius
        except Exception:
            pass
    return s


def band_header(slide, eyebrow, title):
    textbox(slide, 0.6, 0.42, 12.1, 0.3,
            [{"runs": [{"text": eyebrow, "size": 11, "bold": True, "color": TEAL}]}])
    textbox(slide, 0.6, 0.72, 12.1, 0.75,
            [{"runs": [{"text": title, "size": 30, "bold": True, "color": TEXT}]}])


def footer(slide, text):
    textbox(slide, 0.6, 7.08, 12.1, 0.28,
            [{"runs": [{"text": text, "size": 9.5, "color": MUTED}]}])


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ---------------------------------------------------------------- slide 1
s = new_slide()
shape(s, 0.0, 0.0, 0.14, 7.5, kind=MSO_SHAPE.RECTANGLE, fill=ACCENT, line=None)
textbox(s, 0.85, 0.95, 11.5, 0.3,
        [{"runs": [{"text": "HONG KONG AI AGENTS CHALLENGE  ·  OPEN CHALLENGE  ·  STUDENT STREAM",
                     "size": 12, "bold": True, "color": TEAL}]}])
textbox(s, 0.85, 1.45, 11.5, 1.2,
        [{"runs": [{"text": "BLACK BOX Lab", "size": 60, "bold": True, "color": TEXT}]}])
textbox(s, 0.85, 2.78, 11.5, 0.6,
        [{"runs": [{"text": "Learn to choose the next experiment",
                     "size": 28, "bold": True, "color": ACCENT}]}])
textbox(s, 0.85, 3.62, 10.6, 1.6, [
    {"runs": [{"text": "An adaptive investigation coach. A learner explores a hidden simulated "
                       "system; the agent recommends the most informative next experiment, "
                       "forecasts an untried one, and says when the available measurements "
                       "cannot decide.", "size": 17, "color": MUTED}], "space_after": 0},
])
shape(s, 0.85, 6.15, 11.6, 0.015, kind=MSO_SHAPE.RECTANGLE, fill=BORDER, line=None)
textbox(s, 0.85, 6.3, 11.6, 0.7, [
    {"runs": [{"text": "Proposal draft · Submit by 3 January 2027, 11:59 PM HKT",
               "size": 12, "color": MUTED}], "space_after": 3},
    {"runs": [{"text": "Team: Barmp · affiliations and individual roles to be confirmed before export",
               "size": 12, "color": MUTED}]},
])
notes(s, "Title slide. Organizer confirmation: Open Challenge - Student Stream; each member's "
         "active-student eligibility remains to be verified (docs/08-DECISIONS.md D-02). Team name: Barmp; affiliations and individual "
         "roles are still to be confirmed by the lead; never put the application ID or "
         "student documents in the slide.")

# ---------------------------------------------------------------- slide 2
s = new_slide()
band_header(s, "01 · PROBLEM AND USER", "The next experiment should separate explanations")
blocks = [
    ("Who. ", "Introductory science and engineering students learning how to design an experiment."),
    ("Task. ", "Given a hidden system and a small set of possible explanations, choose the "
               "measurement that tells them apart."),
    ("Pain. ", "In a step-by-step lab exercise, the next measurement can already be prescribed. "
               "This lesson asks the learner to choose it and shows how much each option is "
               "expected to reveal."),
    ("The lesson. ", "One hidden simulated board, two candidate explanations, 27 legal "
                     "launches. Each learner choice is judged against the explanations that "
                     "remain possible."),
]
paras = []
for lead, body in blocks:
    paras.append({"size": 15.5, "space_after": 14, "line_spacing": 1.12, "runs": [
        {"text": lead, "bold": True, "color": ACCENT, "size": 15.5},
        {"text": body, "color": TEXT, "size": 15.5},
    ]})
textbox(s, 0.6, 1.72, 6.45, 5.0, paras)

shape(s, 7.35, 1.72, 5.35, 4.55, fill=PANEL, line=BORDER)
textbox(s, 7.65, 1.95, 4.8, 0.3,
        [{"runs": [{"text": "THE QUESTION ON SCREEN", "size": 10.5, "bold": True, "color": TEAL}]}])
textbox(s, 7.65, 2.3, 4.8, 1.0,
        [{"runs": [{"text": "“Which explanation fits, and what should we test next?”",
                     "size": 21, "bold": True, "color": ACCENT}]}], )
facts = [
    ("1 320", "possible boards: one peg, one wall, one friction cell"),
    ("27", "legal launches: 3 entries × 3 angles × 3 speeds"),
    ("3", "readings per launch: exit position, exit speed, flight time"),
]
for i, (num, label) in enumerate(facts):
    y = 3.52 + i * 0.86
    textbox(s, 7.65, y, 1.4, 0.55,
            [{"runs": [{"text": num, "size": 30, "bold": True, "color": TEXT}]}])
    textbox(s, 9.2, y + 0.04, 3.3, 0.7,
            [{"runs": [{"text": label, "size": 12.5, "color": MUTED}]}])

footer(s, "Bounded synthetic lesson. It does not diagnose real equipment and does not yet "
          "establish learning gains. Sources: docs/00-BRIEF.md · bbx/family.py (1 320 worlds) · "
          "bbx/contracts.py (27 probes).")
notes(s, "Problem and user (organizer requirement: problem, pain point, use case, target user). "
         "Numbers re-derived from the imported engine: enumerate_family() returns 1 320 worlds; "
         "ProbeSpace() returns 27 probes.")

# ---------------------------------------------------------------- slide 3
s = new_slide()
band_header(s, "02 · LEARNER JOURNEY", "One lesson, from sealed board to review")
pic = s.shapes.add_picture(str(ASSETS / "06-review.png"), Inches(0.6), Inches(1.72), height=Inches(4.9))
textbox(s, 0.6, 6.7, 4.9, 0.3,
        [{"runs": [{"text": "Live prototype, seed 0 — lesson review after reveal (screenshot).",
                     "size": 10, "color": MUTED}]}])
steps = [
    ("1  Start.", " The board is sealed; two candidate explanations begin at 50/50 and 1.00 bit of uncertainty."),
    ("2  Ask or choose.", " The learner asks the agent for a suggestion, or picks any legal launch themselves."),
    ("3  Forecast.", " The agent predicts the result of an untried probe; the forecast is saved before it is run."),
    ("4  Run the probe.", " A noisy reading arrives and the candidate probabilities and uncertainty update."),
    ("5  Recognise the limit.", " When no legal launch can separate the boards, the agent says so and names the extra measurement that would."),
    ("6  Reveal and review.", " The layout appears only on the explicit Reveal; the review links the learner's choices, the agent's advice and the remaining uncertainty."),
]
paras = []
for lead, body in steps:
    paras.append({"size": 14.5, "space_after": 12, "line_spacing": 1.1, "runs": [
        {"text": lead, "bold": True, "color": ACCENT, "size": 14.5},
        {"text": body, "color": TEXT, "size": 14.5},
    ]})
textbox(s, 6.0, 1.72, 6.75, 4.9, paras)
textbox(s, 6.0, 6.62, 6.75, 0.4,
        [{"runs": [{"text": "Runs locally on a laptop — no GPU, no hosted LLM, no personal data.",
                     "size": 11.5, "color": MUTED}]}])
notes(s, "Learner journey (organizer requirement: user process, functionality and experience). "
         "Screenshot captured from lab/ui/index.html served by uv run uvicorn lab.web:app on "
         "127.0.0.1:8765, seed 0, standard lesson, after reveal.")

# ---------------------------------------------------------------- slide 4
s = new_slide()
band_header(s, "03 · AGENT ARCHITECTURE", "Computed recommendations, not generated guesses")


def node(l, t, w, h, head, body, head_color=TEXT, fill=PANEL):
    shape(s, l, t, w, h, fill=fill, line=BORDER)
    textbox(s, l + 0.16, t + 0.11, w - 0.32, 0.5,
            [{"runs": [{"text": head, "size": 12.5, "bold": True, "color": head_color}]}])
    textbox(s, l + 0.16, t + 0.62, w - 0.32, h - 0.7,
            [{"runs": [{"text": body, "size": 10, "color": MUTED}], "space_after": 0}])


def arrow(l, t, w, h, kind):
    shape(s, l, t, w, h, kind=kind, fill=TEAL, line=None)


rowA_top, rowA_h = 1.68, 1.36
node(0.6, rowA_top, 3.0, rowA_h, "Belief", "p(world | evidence) over the public candidate family; exact for small sets.")
arrow(3.72, rowA_top + 0.51, 0.36, 0.34, MSO_SHAPE.RIGHT_ARROW)
node(4.2, rowA_top, 3.1, rowA_h, "Info-gain selector", "Scores every legal launch by expected uncertainty reduction under the current belief.")
arrow(7.42, rowA_top + 0.51, 0.36, 0.34, MSO_SHAPE.RIGHT_ARROW)
node(7.9, rowA_top, 3.2, rowA_h, "Recommendation + reason", "Best probe, runner-up gap, and tie or zero-value wording, all computed.", head_color=ACCENT)

rowB_top = 3.78
arrow(9.33, rowA_top + rowA_h + 0.06, 0.34, 0.62, MSO_SHAPE.DOWN_ARROW)
node(7.9, rowB_top, 3.2, 1.22, "Learner decides", "Accepts the agent's suggestion or chooses a different launch.")
arrow(7.42, rowB_top + 0.44, 0.36, 0.34, MSO_SHAPE.LEFT_ARROW)
node(0.6, rowB_top, 6.7, 1.22, "Hidden board — simulator",
     "Holds the true layout and returns a noisy reading [exit_x, exit_speed, flight_time]; the belief updates and the next recommendation is recomputed. The layout is never sent to the learner before the explicit reveal.")
arrow(1.93, rowA_top + rowA_h + 0.06, 0.34, 0.62, MSO_SHAPE.UP_ARROW)

shape(s, 0.6, 5.32, 2.35, 1.35, fill=PANEL2, line=BORDER)
textbox(s, 0.78, 5.46, 2.0, 1.1,
        [{"runs": [{"text": "Lean stack", "size": 12, "bold": True, "color": TEAL}], "space_after": 3},
         {"runs": [{"text": "Python · numpy · FastAPI · uvicorn. Deterministic; no LLM in the decision loop.",
                     "size": 10.5, "color": MUTED}]}])

shape(s, 3.15, 5.32, 9.58, 1.35, fill=PANEL, line=BORDER)
textbox(s, 3.38, 5.46, 9.1, 1.1, [
    {"runs": [{"text": "Hidden truth stays in the simulator and the server session.", "size": 12.5,
               "bold": True, "color": ACCENT}], "space_after": 3},
    {"runs": [{"text": "Every ordinary learner response — state, recommend, predict, probe — carries no "
                       "hidden-world data; the layout appears only on the explicit reveal call. "
                       "Checked by the session tests and tools/smoke_lab.py (six pre-reveal payloads).",
               "size": 10.5, "color": MUTED}]},
])
notes(s, "Agent architecture (organizer requirement: technical architecture, core agent workflow, "
         "tool calls, interaction design). The recommendation is computed from the current belief: "
         "expected information gain over the candidate set (R-05). No language model is involved "
         "in the decision; an optional LLM narration is downstream and removable.")

# ---------------------------------------------------------------- slide 5
s = new_slide()
band_header(s, "04 · DISTINCTIVE MOMENT", "The agent knows what it cannot know")
s.shapes.add_picture(str(ASSETS / "07-ambiguity.png"), Inches(0.6), Inches(1.58), height=Inches(5.32))
paras = [
    {"size": 14.5, "space_after": 12, "line_spacing": 1.1, "runs": [
        {"text": "Two boards, no legal difference. ", "bold": True, "color": ACCENT, "size": 14.5},
        {"text": "Worlds 193 and 1194 return the same noiseless result for all 27 standard launches.",
         "size": 14.5, "color": TEXT}]},
    {"size": 14.5, "space_after": 12, "line_spacing": 1.1, "runs": [
        {"text": "The agent says so. ", "bold": True, "color": ACCENT, "size": 14.5},
        {"text": "It reports 0.00 expected bits for every remaining legal test. The UI still "
                 "highlights a tied legal probe, but explains that standard launches cannot distinguish the boards.",
         "size": 14.5, "color": TEXT}]},
    {"size": 14.5, "space_after": 12, "line_spacing": 1.1, "runs": [
        {"text": "It names the measurement that would. ", "bold": True, "color": ACCENT, "size": 14.5},
        {"text": "Entry 1, angle −45°, speed 2 — an added angle outside the current 27 legal probes, "
                 "checked in an independent simulator run (1.00 bit in the noiseless model).",
         "size": 14.5, "color": TEXT}]},
    {"size": 14.5, "space_after": 0, "line_spacing": 1.1, "runs": [
        {"text": "Honesty is the lesson. ", "bold": True, "color": ACCENT, "size": 14.5},
        {"text": "Learning when evidence is insufficient is the point of the exercise; the unresolved "
                 "state is shown as a result, not an error.", "size": 14.5, "color": TEXT}]},
]
textbox(s, 6.25, 1.72, 6.5, 4.6, paras)
shape(s, 6.25, 6.35, 6.5, 0.62, fill=PANEL2, line=BORDER)
textbox(s, 6.45, 6.48, 6.1, 0.4,
        [{"runs": [{"text": "Screenshot: ambiguity lesson after “Ask the agent”. R-07 acceptance evidence.",
                     "size": 10.5, "color": MUTED}]}])
notes(s, "Distinctive moment (organizer weight: technical innovation and safety, 30%). The "
         "ambiguity pair is structural, not noise: worlds 193 and 1194 coincide on every "
         "standard probe. The suggestion was verified by an independent simulator run (R-07 / "
         "R-09 report). It is not a legal learner action today.")

# ---------------------------------------------------------------- slide 6
s = new_slide()
band_header(s, "05 · MEASURED EVIDENCE — NEW FOR THIS ENTRY",
            "Measured: the agent's probe was the most informative")
cards = [
    ("1.000", "bits", "Agent's chosen probe", "mean expected information gain", ACCENT),
    ("0.667", "bits", "Seeded random probe", "same 12 candidate sets", TEXT),
    ("0.667", "bits", "Fixed first probe", "same 12 candidate sets", TEXT),
]
xs = [0.6, 4.72, 8.84]
for (num, unit, head, sub, col), x in zip(cards, xs):
    shape(s, x, 1.62, 3.9, 1.6, fill=PANEL, line=BORDER)
    textbox(s, x + 0.22, 1.74, 3.5, 0.6,
            [{"runs": [{"text": num, "size": 34, "bold": True, "color": col},
                        {"text": " " + unit, "size": 14, "color": MUTED}]}])
    textbox(s, x + 0.22, 2.38, 3.5, 0.35,
            [{"runs": [{"text": head, "size": 12.5, "bold": True, "color": TEXT}]}])
    textbox(s, x + 0.22, 2.68, 3.5, 0.35,
            [{"runs": [{"text": sub, "size": 10.5, "color": MUTED}]}])

textbox(s, 0.6, 3.32, 12.1, 0.35, [
    {"runs": [{"text": "Seed 2027 · 12 distinct two-world candidate sets · legal probes only · "
                        "agent strictly beat random in 4/12 (remaining cases were ties) · "
                        "command: python -m tools.evaluate_lab",
               "size": 10.5, "color": MUTED}]}])

checks = [
    {"runs": [{"text": "Checks that passed", "size": 13.5, "bold": True, "color": ACCENT}], "space_after": 6},
    {"size": 12.5, "space_after": 6, "runs": [
        {"text": "Boundary: ", "bold": True, "color": TEXT},
        {"text": "six pre-reveal payloads carried no hidden layout; the forecast was saved before "
                 "its observation; the trace appeared only on explicit reveal.", "color": TEXT}]},
    {"size": 12.5, "space_after": 6, "runs": [
        {"text": "Ambiguity: ", "bold": True, "color": TEXT},
        {"text": "worlds 193 and 1194 matched on all 27 noiseless launches; the suggested extra "
                 "launch separated them in an independent simulator run.", "color": TEXT}]},
    {"size": 12.5, "space_after": 0, "runs": [
        {"text": "Comparison: ", "bold": True, "color": TEXT},
        {"text": "the agent's best of 27 legal probes scored against one seeded random probe and "
                 "the fixed first probe on the same sets.", "color": TEXT}]},
]
limits = [
    {"runs": [{"text": "What this does not show", "size": 13.5, "bold": True, "color": TEAL}], "space_after": 6},
    {"size": 12.5, "space_after": 6, "runs": [
        {"text": "All cases are simulated. ", "bold": True, "color": TEXT},
        {"text": "No human learning or classroom outcome has been measured.", "color": MUTED}]},
    {"size": 12.5, "space_after": 6, "runs": [
        {"text": "Expected information, not diagnosis. ", "bold": True, "color": TEXT},
        {"text": "The comparison measures expected bits on two-world sets, not diagnosis accuracy "
                 "or task completion.", "color": MUTED}]},
    {"size": 12.5, "space_after": 6, "runs": [
        {"text": "Noiseless ambiguity check. ", "bold": True, "color": TEXT},
        {"text": "The added launch is a suggestion, not currently a legal learner action.", "color": MUTED}]},
    {"size": 12.5, "space_after": 0, "runs": [
        {"text": "Prototype scope. ", "bold": True, "color": TEXT},
        {"text": "Sessions are in memory and reset with the server.", "color": MUTED}]},
]
textbox(s, 0.6, 3.85, 5.95, 2.7, checks)
textbox(s, 6.75, 3.85, 5.95, 2.7, limits)
footer(s, "Report: reports/lab_evaluation.md (raw per-case values, script hash and lockfile hash in "
          "reports/lab_evaluation.json). Earlier BLACK BOX engine results are prior technical work "
          "and are not used here as evidence of learning.")
notes(s, "Measured evidence (organizer weights: technical innovation and safety 30%, functionality "
         "25%). Exact figures from reports/lab_evaluation.md: mean expected information gain agent "
         "1.000 bits, seeded random 0.667, fixed first 0.667 over 12 seeded two-world candidate "
         "sets, seed 2027; agent strictly exceeded random in 4/12 and fixed first in 4/12, the "
         "rest ties. State the synthetic limits every time these numbers are shown.")

# ---------------------------------------------------------------- slide 7
s = new_slide()
band_header(s, "06 · VALUE AND DEPLOYMENT PATH",
            "A teaching aid for experiment design — still a hypothesis")
cols = [
    ("Now", "Working prototype",
     "A free, offline lesson for one learner: agent advice, forecast, uncertainty and a review, "
     "on a laptop with no GPU, no hosted model and no personal data.",
     "Runs today (R-02 to R-09)."),
    ("Next", "Classroom or lab pilot",
     "A short session with consenting learners: can they choose the informative probe and explain "
     "why? Report the sample size, the raw answers and any failures.",
     "Planned (R-15), after submission."),
    ("Later", "Authoring and harder lessons",
     "Teacher-set lesson goals and exported learner links, richer circuit lessons, and coaching "
     "aimed at a specific learning decision.",
     "Queued (R-16 to R-18)."),
]
for i, (tag, head, body, state) in enumerate(cols):
    x = 0.6 + i * 4.12
    shape(s, x, 1.7, 3.9, 3.5, fill=PANEL, line=BORDER)
    textbox(s, x + 0.22, 1.86, 3.5, 0.3,
            [{"runs": [{"text": tag.upper(), "size": 10.5, "bold": True, "color": TEAL}]}])
    textbox(s, x + 0.22, 2.18, 3.5, 0.4,
            [{"runs": [{"text": head, "size": 16, "bold": True, "color": ACCENT}]}])
    textbox(s, x + 0.22, 2.68, 3.5, 1.9,
            [{"runs": [{"text": body, "size": 12, "color": TEXT}], "line_spacing": 1.12}])
    textbox(s, x + 0.22, 4.62, 3.5, 0.4,
            [{"runs": [{"text": state, "size": 10.5, "color": MUTED}]}])

shape(s, 0.6, 5.45, 12.1, 1.25, fill=PANEL2, line=BORDER)
textbox(s, 0.85, 5.6, 11.6, 0.95, [
    {"runs": [{"text": "Expected value, stated plainly", "size": 12.5, "bold": True, "color": ACCENT}],
     "space_after": 3},
    {"runs": [{"text": "Students who use the lesson practise reading uncertainty and choosing "
                        "experiments deliberately. No learning gain is claimed before a learner "
                        "check: the pilot measures whether learners can pick the informative probe "
                        "and explain why it is informative.", "size": 12, "color": TEXT}], "space_after": 0},
])
notes(s, "Value and deployment path (organizer weight: scenario fit 25%, business/social impact "
         "20%). Keep the impact claim a hypothesis: no consenting learner data exists yet. Pilot "
         "design is R-15 in docs/03-LADDER.md.")

# ---------------------------------------------------------------- slide 8
s = new_slide()
band_header(s, "07 · TEAM, PROVENANCE AND NEXT STEPS",
            "A disclosed prior engine plus a new learner layer")
tbl_shape = s.shapes.add_table(4, 3, Inches(0.6), Inches(1.72), Inches(7.3), Inches(3.3))
table = tbl_shape.table
table.columns[0].width = Inches(2.95)
table.columns[1].width = Inches(2.55)
table.columns[2].width = Inches(1.8)
rows = [
    ("Component", "Where it comes from", "Status"),
    ("Board simulator, belief, expected-information selector, identifiability advisor",
     "MTTWorldModel, commit b81eeae (MIT, pre-existing)", "Reused — prior work"),
    ("Learner session, grounded advice, forecast, ambiguity guidance, lesson review, evaluation",
     "This repository, R-02 to R-09", "New for this entry"),
    ("Educational outcome claim", "None yet", "Unmeasured — pilot planned"),
]
for i, row in enumerate(rows):
    for j, val in enumerate(row):
        cell = table.cell(i, j)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor.from_string(PANEL if i else PANEL2)
        cell.margin_left = cell.margin_right = Inches(0.08)
        cell.margin_top = cell.margin_bottom = Inches(0.05)
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = val
        run.font.name = FONT
        run.font.size = Pt(10 if i else 10.5)
        run.font.bold = (i == 0)
        run.font.color.rgb = RGBColor.from_string(ACCENT if i == 0 else TEXT if j == 0 else MUTED)

textbox(s, 8.25, 1.72, 4.45, 0.3,
        [{"runs": [{"text": "TEAM BARMP — SEATS", "size": 10.5, "bold": True, "color": TEAL}]}])
team = [
    {"size": 11.5, "space_after": 7, "runs": [{"text": "Lead — ", "bold": True, "color": ACCENT},
                                              {"text": "product decisions, registration, submission", "color": TEXT}]},
    {"size": 11.5, "space_after": 7, "runs": [{"text": "Rho — ", "bold": True, "color": ACCENT},
                                              {"text": "proposal, evidence ledger, integration (DeepSeek seat)", "color": TEXT}]},
    {"size": 11.5, "space_after": 7, "runs": [{"text": "Forge — ", "bold": True, "color": ACCENT},
                                              {"text": "code fixes, tests and tooling (local OpenCode seat)", "color": TEXT}]},
    {"size": 11.5, "space_after": 7, "runs": [{"text": "Videx — ", "bold": True, "color": ACCENT},
                                              {"text": "learner interface and demo surface (Codex seat)", "color": TEXT}]},
    {"size": 11.5, "space_after": 7, "runs": [{"text": "Khepra — ", "bold": True, "color": ACCENT},
                                              {"text": "engine adapter and evaluation harness (Codex seat)", "color": TEXT}]},
    {"size": 10.5, "space_after": 0, "runs": [
        {"text": "Affiliations, roles and category eligibility to be confirmed by the lead before export",
         "color": MUTED, "italic": True}]},
]
textbox(s, 8.25, 2.05, 4.45, 2.6, team)
textbox(s, 8.25, 4.72, 4.45, 0.3,
        [{"runs": [{"text": "RESOURCES", "size": 10.5, "bold": True, "color": TEAL}]}])
textbox(s, 8.25, 5.02, 4.45, 1.2, [
    {"size": 11.5, "space_after": 4, "runs": [
        {"text": "Python, numpy, FastAPI, uvicorn; MIT licence; no GPU, no hosted LLM, no personal "
                 "learner data.", "color": TEXT}]},
    {"size": 11.5, "runs": [{"text": "github.com/RioluMeltan/MTWorldModel", "color": TEAL}]},
])

shape(s, 0.6, 5.35, 7.3, 1.35, fill=PANEL2, line=BORDER)
textbox(s, 0.85, 5.5, 6.9, 1.05, [
    {"runs": [{"text": "Next steps", "size": 12.5, "bold": True, "color": ACCENT}], "space_after": 3},
    {"runs": [{"text": "Record the demo video of the live lesson · reproducible package and fresh-clone "
                        "checks · editorial review of every claim · submit by 3 January 2027.",
               "size": 11.5, "color": TEXT}]},
])
notes(s, "Team, provenance and next steps (organizer requirement: team roles, originality and "
         "resource disclosure, previous work, supporting links). Disclose the reused MTTWorldModel "
         "engine explicitly — it predates this competition. Team name is Barmp; affiliations and "
         "individual roles are still to be confirmed by the lead before export; never include "
         "the application ID.")

prs.save(OUT)
print(f"wrote {OUT} ({OUT.stat().st_size} bytes, {len(prs.slides)} slides)")
