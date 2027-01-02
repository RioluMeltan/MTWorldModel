"""R-10 — build the BLACK BOX Lab proposal deck from the R-04 outline.

Run with a python that has python-pptx installed:

    python slides/build_deck.py

Writes slides/BLACK-BOX-Lab-proposal.pptx. Evaluation numbers on the slides
come from reports/stress_evaluation.md (seed 2027, 150 larger-world cases) or
from docs/00-BRIEF.md / docs/03-LADDER.md. Screenshots in slides/assets/
were captured from the live lesson at 1320 px desktop width, seed 0.
The team name is Barmp; affiliations and individual roles remain placeholders
for the lead (see progress/lead.md); never commit private identifiers.
"""

from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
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


def segment(slide, x1, y1, x2, y2, color=TEAL, width=2):
    connector = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    connector.line.color.rgb = RGBColor.from_string(color)
    connector.line.width = Pt(width)
    return connector


def screenshot(slide, filename, l, t, w, h, top=0, bottom=0, left=0, right=0):
    pic = slide.shapes.add_picture(
        str(ASSETS / filename), Inches(l), Inches(t), width=Inches(w), height=Inches(h)
    )
    pic.crop_top = top
    pic.crop_bottom = bottom
    pic.crop_left = left
    pic.crop_right = right
    return pic


def screenshot_detail(slide, filename, box, l, t, w, h):
    """Crop the real UI capture before placing it, preserving readable type."""
    crop = Image.open(ASSETS / filename).crop(box)
    stream = BytesIO()
    crop.save(stream, format="PNG")
    stream.seek(0)
    return slide.shapes.add_picture(stream, Inches(l), Inches(t),
                                    width=Inches(w), height=Inches(h))


def cover_art():
    """Keep the source illustration separate from the editable slide copy."""
    canvas = Image.open(ASSETS / "cover-concept.png").convert("RGBA")
    canvas = canvas.resize((1600, 900), Image.Resampling.LANCZOS)
    veil = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ink = ImageDraw.Draw(veil)
    stops = [(0, 250), (580, 248), (810, 221), (1090, 120), (1450, 0)]
    for x in range(canvas.width):
        for (x0, a0), (x1, a1) in zip(stops, stops[1:]):
            if x0 <= x <= x1:
                alpha = int(a0 + (a1 - a0) * (x - x0) / (x1 - x0))
                break
        else:
            alpha = 0
        ink.line((x, 0, x, 899), fill=(8, 21, 28, alpha))
    art = Image.alpha_composite(canvas, veil).convert("RGB")
    stream = BytesIO()
    art.save(stream, format="PNG", optimize=True)
    stream.seek(0)
    return stream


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
s.shapes.add_picture(cover_art(), 0, 0, width=prs.slide_width,
                     height=prs.slide_height)
shape(s, 0.0, 0.0, 0.14, 7.5, kind=MSO_SHAPE.RECTANGLE, fill=ACCENT, line=None)
textbox(s, 0.82, 0.78, 6.0, 0.34,
        [{"runs": [{"text": "HONG KONG AI AGENTS CHALLENGE", "size": 11,
                     "bold": True, "color": TEAL}]}])
textbox(s, 0.82, 1.12, 6.0, 0.32,
        [{"runs": [{"text": "OPEN CHALLENGE  /  STUDENT STREAM", "size": 10.5,
                     "color": MUTED}]}])
textbox(s, 0.82, 1.77, 6.0, 1.50,
        [{"runs": [{"text": "BLACK BOX\nLab", "size": 49,
                     "bold": True, "color": TEXT}]}])
textbox(s, 0.82, 3.44, 5.95, 0.72,
        [{"runs": [{"text": "Choose the next experiment", "size": 25,
                     "bold": True, "color": ACCENT}]}])
textbox(s, 0.82, 4.36, 5.75, 1.20,
        [{"runs": [{"text": "A learner tests a hidden system. The agent recommends a useful "
                     "measurement and explains when the evidence cannot decide.",
                     "size": 16.5, "color": MUTED}]}])
shape(s, 0.82, 6.10, 5.85, 0.016, kind=MSO_SHAPE.RECTANGLE, fill=BORDER, line=None)
textbox(s, 0.82, 6.24, 5.85, 0.78, [
    {"runs": [{"text": "Proposal draft  |  Team Barmp", "size": 11.5,
               "bold": True, "color": TEXT}], "space_after": 4},
    {"runs": [{"text": "Affiliations and individual roles to be confirmed before export",
               "size": 10.5, "color": MUTED}]},
])

textbox(s, 9.44, 6.73, 3.06, 0.28,
        [{"runs": [{"text": "Concept illustration", "size": 10,
                     "color": MUTED}], "align": PP_ALIGN.RIGHT}])
notes(s, "Title slide. Organizer confirmation: Open Challenge - Student Stream; each member's "
         "active-student eligibility remains to be verified (docs/08-DECISIONS.md D-02). Team name: Barmp; affiliations and individual "
         "roles are still to be confirmed by the lead. The cover art is an illustration, "
         "not a screenshot or experimental result; never put the application ID or "
         "student documents in the slide.")

# ---------------------------------------------------------------- slide 2
s = new_slide()
band_header(s, "01 · PROBLEM AND USER", "The next experiment should separate explanations")
blocks = [
    ("Learner  ", "Introductory science and engineering students practising experiment design."),
    ("Task  ", "Choose launches that separate the remaining explanations for a hidden board."),
    ("Why  ", "In many exercises the next measurement is prescribed. Here the learner "
               "makes that choice and sees its expected information value before running it."),
]
paras = []
for lead, body in blocks:
    paras.append({"size": 17, "space_after": 26, "line_spacing": 1.13, "runs": [
        {"text": lead, "bold": True, "color": ACCENT, "size": 17},
        {"text": body, "color": TEXT, "size": 17},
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

footer(s, "Synthetic lesson; no real-equipment diagnosis or measured learning gain. Counts from "
          "the imported board family and probe space.")
notes(s, "Problem and user (organizer requirement: problem, pain point, use case, target user). "
         "Numbers re-derived from the imported engine: enumerate_family() returns 1 320 worlds; "
         "ProbeSpace() returns 27 probes.")

# ---------------------------------------------------------------- slide 3
s = new_slide()
band_header(s, "02 · LEARNER JOURNEY", "One lesson, from sealed board to review")
shape(s, 0.6, 1.70, 6.66, 4.67, fill=PANEL, line=BORDER)
screenshot_detail(s, "06-review.png", (140, 788, 754, 1244),
                  0.93, 1.82, 6.0, 4.45)
textbox(s, 0.76, 6.43, 6.42, 0.3,
        [{"runs": [{"text": "Live four-board lesson: two launches and review · seed 0",
                     "size": 10.5, "color": MUTED}]}])
steps = [
    ("01  Ask or choose", "The agent suggests a legal launch, or the learner chooses one."),
    ("02  Forecast and update", "In the four-board lesson, uncertainty moves 2.00 → 1.00 → 0.00 bits over two launches."),
    ("03  Reveal and review", "Only the end action shows the hidden board and both recorded choices."),
]
for i, (lead, body) in enumerate(steps):
    y = 1.87 + 1.55 * i
    textbox(s, 7.65, y, 4.95, 0.42,
            [{"runs": [{"text": lead, "size": 17, "bold": True, "color": ACCENT}]}])
    textbox(s, 7.65, y + 0.48, 4.95, 0.78,
            [{"runs": [{"text": body, "size": 13.5, "color": TEXT}]}])
    if i < 2:
        shape(s, 7.65, y + 1.32, 4.82, 0.016, kind=MSO_SHAPE.RECTANGLE,
              fill=BORDER, line=None)
footer(s, "Local prototype with no GPU or hosted model. The screenshot shows the live learner "
          "page after explicit reveal.")
notes(s, "Learner journey (organizer requirement: user process, functionality and experience). "
         "Screenshot captured from lab/ui/index.html served by uvicorn on 127.0.0.1:8765, "
         "seed 0, fixed four-world lesson after two agent-guided launches and reveal. "
         "The 2.00 → 1.00 → 0.00 bit path is this one fixed fixture, not an average "
         "or measured learning outcome. See tests/test_lab_session.py and reports/four_world_walkthrough.md.")

# ---------------------------------------------------------------- slide 4
s = new_slide()
band_header(s, "03 · AGENT ARCHITECTURE", "Each recommendation comes from the current belief")
nodes = [
    ("01", "Public candidates", "Possible boards and their current weights"),
    ("02", "Score probes", "Expected information gain for 27 legal launches"),
    ("03", "Explain choice", "Best probe, tie and zero-gain wording"),
    ("04", "Learner acts", "Accept advice or choose another launch"),
]
for i, (num, head, body) in enumerate(nodes):
    x = 0.6 + i * 3.15
    shape(s, x, 2.02, 2.72, 2.10, fill=PANEL, line=BORDER)
    textbox(s, x + 0.18, 2.20, 2.30, 0.32,
            [{"runs": [{"text": num, "size": 13, "bold": True, "color": ACCENT}]}])
    textbox(s, x + 0.18, 2.68, 2.34, 0.42,
            [{"runs": [{"text": head, "size": 15.5, "bold": True, "color": TEXT}]}])
    textbox(s, x + 0.18, 3.19, 2.32, 0.74,
            [{"runs": [{"text": body, "size": 12.2, "color": MUTED}]}])
    if i < 3:
        textbox(s, x + 2.82, 2.83, 0.32, 0.44,
                [{"runs": [{"text": "→", "size": 22, "bold": True, "color": TEAL}]}])
segment(s, 11.85, 4.27, 11.85, 4.72, TEAL, 2)
segment(s, 11.85, 4.72, 1.1, 4.72, TEAL, 2)
segment(s, 1.1, 4.72, 1.1, 4.27, TEAL, 2)
textbox(s, 4.3, 4.87, 4.7, 0.34,
        [{"runs": [{"text": "Reading updates the belief", "size": 13,
                     "bold": True, "color": TEAL}], "align": PP_ALIGN.CENTER}])
shape(s, 0.6, 5.42, 12.1, 1.10, fill=PANEL2, line=None)
textbox(s, 0.85, 5.58, 11.55, 0.28,
        [{"runs": [{"text": "HIDDEN-STATE BOUNDARY", "size": 11,
                     "bold": True, "color": ACCENT}]}])
textbox(s, 0.85, 5.92, 11.5, 0.48,
        [{"runs": [{"text": "The simulator keeps the true layout. Ordinary responses contain "
                     "candidates, advice and observations; only Reveal returns the answer.",
                     "size": 13.5, "color": TEXT}]}])
footer(s, "Python, numpy and FastAPI. Session tests and HTTP smoke checks covered public "
          "payloads before reveal.")
notes(s, "Agent architecture (organizer requirement: technical architecture, core agent workflow, "
         "tool calls, interaction design). The recommendation is computed from the current belief: "
         "expected information gain over the candidate set (R-05). No language model is involved "
         "in the decision. Source: lab/session.py, lab/web.py and tools/smoke_lab.py.")

# ---------------------------------------------------------------- slide 5
s = new_slide()
band_header(s, "04 · DISTINCTIVE MOMENT", "The agent says when evidence is insufficient")
textbox(s, 0.62, 1.78, 6.76, 0.33,
        [{"runs": [{"text": "LIVE AGENT RESPONSE", "size": 11,
                     "bold": True, "color": TEAL}]}])
shape(s, 0.6, 2.20, 7.03, 3.90, fill=PANEL, line=BORDER)
screenshot_detail(s, "07-ambiguity.png", (140, 788, 754, 1117),
                  0.72, 2.32, 6.79, 3.63)
textbox(s, 0.76, 6.19, 6.75, 0.31,
        [{"runs": [{"text": "Live lesson: tied zero-gain choices and an honest limit",
                     "size": 10.5, "color": MUTED}]}])
textbox(s, 8.0, 1.84, 4.4, 0.82,
        [{"runs": [{"text": "0.00 bits", "size": 35, "bold": True,
                     "color": ACCENT}]}])
textbox(s, 8.0, 2.76, 4.42, 0.82,
        [{"runs": [{"text": "Expected gain from every remaining legal launch",
                     "size": 16, "bold": True, "color": TEXT}]}])
shape(s, 8.0, 3.78, 4.32, 0.016, kind=MSO_SHAPE.RECTANGLE,
      fill=BORDER, line=None)
textbox(s, 8.0, 4.04, 4.42, 0.96,
        [{"runs": [{"text": "Two candidate boards give the same noiseless result "
                     "for all 27 standard launches.", "size": 15, "color": TEXT}]}])
textbox(s, 8.0, 5.25, 4.42, 1.13,
        [{"runs": [{"text": "An added −45° angle separates them in the model. "
                     "It is a proposed extension, not a current learner action.",
                     "size": 14, "color": MUTED}]}])
footer(s, "Worlds 193 and 1194; added probe entry 1, angle −45°, speed 2. "
          "Verified in the independent simulator check.")
notes(s, "Distinctive moment (organizer weight: technical innovation and safety, 30%). The "
         "ambiguity pair is structural, not noise: worlds 193 and 1194 coincide on every "
         "standard probe. The suggestion was verified by an independent simulator run (R-07 / "
         "R-09 report). It is not a legal learner action today. The UI still highlights a "
         "tied legal probe while explaining its zero expected gain.")

# ---------------------------------------------------------------- slide 6
s = new_slide()
band_header(s, "05 · NEW TECHNICAL EVIDENCE",
            "The selector reduced more uncertainty after one noisy test")
textbox(s, 0.6, 1.56, 11.9, 0.38,
        [{"runs": [{"text": "Mean realized information gain · 150 synthetic cases · 50 each with 4, 8 or 16 candidate worlds",
                     "size": 14, "color": MUTED}]}])
bars = [
    ("Agent choice", 2.504, ACCENT),
    ("Fixed first", 1.801, TEAL),
    ("Seeded random", 1.521, TEAL),
]
for i, (label, value, color) in enumerate(bars):
    y = 2.22 + i * 1.13
    textbox(s, 0.6, y + 0.10, 2.35, 0.44,
            [{"runs": [{"text": label, "size": 17, "bold": i == 0,
                         "color": TEXT}]}])
    shape(s, 3.15, y, 8.0, 0.62, kind=MSO_SHAPE.RECTANGLE,
          fill=PANEL2, line=None)
    shape(s, 3.15, y, 8.0 * value / 3.0, 0.62, kind=MSO_SHAPE.RECTANGLE,
          fill=color, line=None)
    textbox(s, 11.44, y + 0.02, 1.25, 0.55,
            [{"runs": [{"text": f"{value:.3f}", "size": 22,
                         "bold": True, "color": color}], "align": PP_ALIGN.RIGHT}])
shape(s, 0.6, 5.80, 12.1, 0.016, kind=MSO_SHAPE.RECTANGLE,
      fill=BORDER, line=None)
textbox(s, 0.6, 5.96, 11.9, 0.75,
        [{"runs": [{"text": "The agent beat random in 85 cases, tied in 53 and lost in 12. "
                     "The live app has up to four candidates; no student learning was measured.",
                     "size": 13.5, "color": TEXT}]}])
footer(s, "Seed 2027; shared per-case sensor noise; bars use a common 0–3 bit scale. "
          "Source: reports/stress_evaluation.md.")
notes(s, "Measured engine evidence, not live lesson or educational impact. Exact figures from "
         "reports/stress_evaluation.md: 150 seeded synthetic candidate sets, 50 each of size "
         "4, 8 and 16; one noisy observation after the selected probe. Equal-size pooled mean "
         "realized gain: agent 2.504, fixed-first 1.801, seeded random 1.521 bits. Paired "
         "mean difference versus random +0.983 bits; case bootstrap 95% percentile interval "
         "[+0.792,+1.178], descriptive only. Agent wins 85, ties 53, losses 12 versus random. "
         "The live learner UI now has a four-world lesson, while this benchmark also tests "
         "8- and 16-world sets; all worlds are from the "
         "same bounded simulator family as the selector. No human outcomes are measured.")

# ---------------------------------------------------------------- slide 7
s = new_slide()
band_header(s, "06 · VALUE AND DEPLOYMENT PATH",
            "The product works; learning impact remains to be tested")
cols = [
    ("NOW", "Working lesson",
     "A learner chooses a test, sees agent advice, saves a forecast and gets a review.",
     "Runs locally today"),
    ("NEXT", "Learner pilot",
     "Ask consenting learners to select a useful probe and explain their choice.",
     "Record sample and failures"),
    ("LATER", "Teacher tools",
     "Add lesson authoring, shareable links and more difficult candidate systems.",
     "Only after the pilot"),
]
for i, (tag, head, body, state) in enumerate(cols):
    x = 0.6 + i * 4.12
    shape(s, x, 1.91, 3.76, 0.045, kind=MSO_SHAPE.RECTANGLE,
          fill=ACCENT if i == 0 else TEAL, line=None)
    textbox(s, x, 2.19, 3.65, 0.33,
            [{"runs": [{"text": tag, "size": 11, "bold": True, "color": TEAL}]}])
    textbox(s, x, 2.66, 3.65, 0.48,
            [{"runs": [{"text": head, "size": 19, "bold": True, "color": TEXT}]}])
    textbox(s, x, 3.40, 3.67, 1.38,
            [{"runs": [{"text": body, "size": 14.5, "color": TEXT}]}])
    textbox(s, x, 5.10, 3.67, 0.42,
            [{"runs": [{"text": state, "size": 12.5, "bold": True,
                         "color": ACCENT if i == 0 else MUTED}]}])

shape(s, 0.6, 5.94, 12.1, 0.68, fill=PANEL2, line=None)
textbox(s, 0.83, 6.08, 11.55, 0.44,
        [{"runs": [{"text": "Pilot question: can students choose an informative probe and explain why?",
                     "size": 15, "bold": True, "color": TEXT}]}])
footer(s, "Educational benefit is an intended outcome. No human learning gain or classroom "
          "outcome has been measured.")
notes(s, "Value and deployment path (organizer weight: scenario fit 25%, business/social impact "
         "20%). Keep the impact claim a hypothesis: no consenting learner data exists yet. Pilot "
         "design is R-15 in docs/03-LADDER.md.")

# ---------------------------------------------------------------- slide 8
s = new_slide()
band_header(s, "07 · TEAM, PROVENANCE AND NEXT STEPS",
            "A disclosed prior engine plus a new learner layer")
textbox(s, 0.6, 1.73, 6.70, 0.30,
        [{"runs": [{"text": "WHAT ALREADY EXISTED", "size": 11,
                     "bold": True, "color": TEAL}]}])
textbox(s, 0.6, 2.12, 6.55, 0.46,
        [{"runs": [{"text": "MIT-licensed BLACK BOX engine", "size": 19,
                     "bold": True, "color": TEXT}]}])
textbox(s, 0.6, 2.63, 6.60, 0.76,
        [{"runs": [{"text": "Board simulator, belief update, probe selector and "
                     "identifiability advisor from MTTWorldModel, commit b81eeae.",
                     "size": 14, "color": MUTED}]}])
shape(s, 0.6, 3.54, 6.62, 0.016, kind=MSO_SHAPE.RECTANGLE,
      fill=BORDER, line=None)
textbox(s, 0.6, 3.82, 6.70, 0.30,
        [{"runs": [{"text": "WHAT THIS ENTRY ADDS", "size": 11,
                     "bold": True, "color": ACCENT}]}])
textbox(s, 0.6, 4.23, 6.58, 0.44,
        [{"runs": [{"text": "The learner-facing Lab", "size": 19,
                     "bold": True, "color": TEXT}]}])
textbox(s, 0.6, 4.73, 6.60, 0.88,
        [{"runs": [{"text": "Live session, grounded advice, prospective forecast, "
                     "ambiguity guidance, review and a new synthetic evaluation.",
                     "size": 14, "color": MUTED}]}])
textbox(s, 0.6, 5.88, 6.58, 0.48,
        [{"runs": [{"text": "Educational outcomes remain unmeasured; a pilot is planned.",
                     "size": 13.5, "color": TEAL}]}])

shape(s, 7.64, 1.70, 5.06, 4.93, fill=PANEL, line=BORDER)
textbox(s, 7.93, 1.99, 4.46, 0.31,
        [{"runs": [{"text": "TEAM BARMP — HUMAN MEMBERS", "size": 11,
                     "bold": True, "color": TEAL}]}])
textbox(s, 7.93, 2.46, 4.46, 1.31,
        [{"runs": [{"text": "Lead to insert each member's name, affiliation "
                     "and actual contribution before submission.",
                     "size": 17.5, "bold": True, "color": TEXT}]}])
shape(s, 7.93, 4.03, 4.42, 0.016, kind=MSO_SHAPE.RECTANGLE,
      fill=BORDER, line=None)
textbox(s, 7.93, 4.29, 4.42, 0.78,
        [{"runs": [{"text": "Verify Student Stream eligibility privately "
                     "for everyone listed.", "size": 13.5, "color": MUTED}]}])
textbox(s, 7.93, 5.34, 4.42, 1.03,
        [{"runs": [{"text": "AI tools: Codex, OpenCode and DeepSeek. Agent seat "
                     "aliases are workflow labels, not entrants.",
                     "size": 11.5, "italic": True, "color": MUTED}]}])
footer(s, "Repository: github.com/RioluMeltan/MTWorldModel. Submission deadline: "
          "3 January 2027, 11:59 PM HKT.")
notes(s, "Team, provenance and next steps (organizer requirement: team roles, originality and "
         "resource disclosure, previous work, supporting links). Disclose the reused MTTWorldModel "
         "engine explicitly — it predates this competition. Team name is Barmp; replace the "
         "human roster placeholder with confirmed names, affiliations and actual roles before export. "
         "AI agent seat aliases are not human entrants. Never include "
         "the application ID.")

prs.save(OUT)
print(f"wrote {OUT} ({OUT.stat().st_size} bytes, {len(prs.slides)} slides)")
