#!/usr/bin/env python3
"""Adapt the SE4140 Ch4 deck into a TicketQueue UX case-study presentation."""

from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.util import Emu

ROOT = Path("/home/tabs/Projects/C++/TIck_Queue")
SRC = Path("/home/tabs/Downloads/SE4140 Ch4 Resource and Cost Management.pptx")
OUT = ROOT / "TicketQueue_UX_Case_Study.pptx"
ASSETS = ROOT / "pptx_assets"
IMG = Path(
    "/home/tabs/.cursor/projects/home-tabs-Projects-C-TIck-Queue/assets/"
    "How_Your_Decision_Affects_You__My_Business_Life_Turnaround-aef28630-4f11-4cd9-8b00-054e8290d17e.jpg"
)

NSMAP = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def replace_picture(shape, path):
    blip = shape._element.blipFill.blip
    rId = blip.get(
        "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed"
    )
    image_part = shape.part.related_part(rId)
    image_part._blob = Path(path).read_bytes()


def set_runs(shape, pieces):
    """pieces: list of strings mapped onto existing runs, leftover runs cleared."""
    tf = shape.text_frame
    runs = []
    for p in tf.paragraphs:
        runs.extend(p.runs)
    if not runs:
        tf.paragraphs[0].text = "".join(pieces)
        return
    for i, run in enumerate(runs):
        run.text = pieces[i] if i < len(pieces) else ""


def set_all_text(shape, text):
    tf = shape.text_frame
    first = True
    for p in tf.paragraphs:
        if p.runs:
            if first:
                p.runs[0].text = text
                for r in p.runs[1:]:
                    r.text = ""
                first = False
            else:
                for r in p.runs:
                    r.text = ""
        elif first:
            p.text = text
            first = False


def set_paragraphs(shape, lines):
    paras = list(shape.text_frame.paragraphs)
    for i, p in enumerate(paras):
        txt = lines[i] if i < len(lines) else ""
        if p.runs:
            p.runs[0].text = txt
            for r in p.runs[1:]:
                r.text = ""
        else:
            p.text = txt


def set_notes(slide, text):
    notes = slide.notes_slide
    tf = notes.notes_text_frame
    tf.text = text


def iter_named(slide):
    return {s.name: s for s in slide.shapes}


def set_cell(cell, lines):
    if isinstance(lines, str):
        lines = [lines]
    tf = cell.text_frame
    paras = list(tf.paragraphs)
    for i, p in enumerate(paras):
        txt = lines[i] if i < len(lines) else ""
        if p.runs:
            p.runs[0].text = txt
            for r in p.runs[1:]:
                r.text = ""
        else:
            p.text = txt
    extra = lines[len(paras) :]
    if extra:
        # append leftover into last paragraph
        last = paras[-1]
        if last.runs:
            last.runs[0].text = (last.runs[0].text + " " + " ".join(extra)).strip()
        else:
            last.text = " ".join([last.text] + extra)


def fill_table(shape, rows):
    table = shape.table
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            set_cell(table.cell(r, c), val)


def remove_shape(shape):
    el = shape._element
    parent = el.getparent()
    parent.remove(el)


def add_picture(slide, path, left, top, width, height):
    return slide.shapes.add_picture(str(path), left, top, width, height)


def main():
    prs = Presentation(str(SRC))

    # ------------------------------------------------------------------ slide 1
    s = prs.slides[0]
    shapes = list(s.shapes)
    replace_picture(shapes[0], ASSETS / "cover.jpg")
    # hotspots: left road / right road
    set_runs(shapes[5], ["LEFT  ", "CRITICAL PATH"])
    set_runs(shapes[9], ["RIGHT  ", "STABLE PATH"])
    set_all_text(shapes[10], "TICKETQUEUE  ·  HOSPITAL TRIAGE  ·  IVY TECH INDIANAPOLIS")
    set_all_text(shapes[11], "Who goes first?")
    set_all_text(shapes[12], "Emergency classification")
    set_all_text(
        shapes[13],
        "A queue that helps a clerk choose the sickest patient, not the loudest one",
    )
    set_notes(
        s,
        "Open on the fork in the road. This is the emergency-department decision: "
        "two patients, two futures. Ask the room: who goes first, and who decides? "
        "TicketQueue is a UX + C++ project that classifies hospital emergencies into "
        "four urgency levels and always serves the most critical case next. Fairness "
        "is built in: at the same level, earlier arrivals stay earlier. By the end "
        "you will have seen the problem, the priority model, the UML, and the CLI.",
    )

    # ------------------------------------------------------------------ slide 2 — solo presenter
    s = prs.slides[1]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "PRESENTED BY")
    set_all_text(shapes[1], "Samuel Ogar")
    set_all_text(shapes[5], "01")
    set_all_text(shapes[6], "SAMUEL OGAR")
    set_all_text(shapes[7], "Ivy Tech")
    set_all_text(
        shapes[26],
        "Solo project  ·  Emergency classification in hospitals  ·  Ivy Tech Community College, Indianapolis",
    )
    # Drop the other three team rows and sit the remaining card in the middle.
    dy = 1108360
    for idx in range(2, 8):
        shapes[idx].top = shapes[idx].top + dy
    for idx in range(8, 26):
        remove_shape(shapes[idx])
    set_notes(
        s,
        "Introduce yourself: Samuel Ogar, Ivy Tech Community College in Indianapolis. "
        "This is a solo project. TicketQueue is a terminal program that classifies "
        "hospital emergencies and always serves the most critical waiting case next.",
    )

    # ------------------------------------------------------------------ slide 3 components + concepts
    s = prs.slides[2]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "THE SYSTEM")
    set_all_text(shapes[1], "Main components and concepts")
    set_all_text(
        shapes[2],
        "A terminal program: a patient case, a ranked queue, and a clerk menu that refuses bad input.",
    )
    set_all_text(shapes[7], "COMPONENTS")
    set_all_text(shapes[11], "CONCEPTS")
    labels = [
        (12, "Model"),
        (13, "Tkt"),
        (14, "Ticket"),
        (15, "ID, name, complaint"),
        (16, "Scale"),
        (17, "1–4"),
        (18, "Urgency"),
        (19, "Critical → Low"),
        (20, "Structure"),
        (21, "LL"),
        (22, "Linked list"),
        (23, "Sorted nodes"),
        (24, "ADT"),
        (25, "PQ"),
        (26, "PriorityQueue"),
        (27, "The engine"),
        (28, "Interface"),
        (29, "CLI"),
        (30, "Terminal menu"),
        (31, "8 operations"),
        (32, "Safety"),
        (33, "Val"),
        (34, "Validation"),
        (35, "Reject bad input"),
        (36, "Fairness"),
        (37, "FIFO"),
        (38, "Arrival order"),
        (39, "Tie-break at same level"),
    ]
    for idx, text in labels:
        set_all_text(shapes[idx], text)
    set_notes(
        s,
        "Walk the stack of this terminal project. Left, the components: a Ticket "
        "holds the case; urgency is 1 Critical through 4 Low; nodes form a sorted "
        "singly linked list. The highlighted centre is the PriorityQueue ADT — "
        "enqueue, dequeue, peek, find, escalate. Right, the concepts the CLI has "
        "to get right: a menu of eight operations, validation so garbage never "
        "becomes a patient, and arrival order so two Criticals stay fair. "
        "TicketQueue is not a GUI. The terminal is the interface.",
    )

    # ------------------------------------------------------------------ slide 4 table
    s = prs.slides[3]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "THE BIG PICTURE")
    set_all_text(shapes[1], "How each piece of the project connects")
    fill_table(
        shapes[2],
        [
            ["Piece", "What it gives the clerk", "In TicketQueue"],
            [
                ["Problem", "Emergency classification"],
                "A quiet chest pain must outrank a loud sprained ankle.",
                "Without classification, FIFO and noise decide the room.",
            ],
            [
                ["Users", "Clerk + patient"],
                "One actor at the desk; the patient is the ticket.",
                "Support Agent in UML = triage clerk in the hospital story.",
            ],
            [
                ["Priority model", "4 levels"],
                "Critical, High, Medium, Low. Lower number is seen first.",
                "Same scale as ESI-style triage, encoded as 1–4.",
            ],
            [
                ["ADT", "Priority queue"],
                "Always expose the next right case in O(1).",
                "Sorted singly linked list in PriorityQueue.cpp.",
            ],
            [
                ["UML", "Shared picture"],
                "Class, use-case and sequence diagrams keep design honest.",
                "Five diagrams in UML_Diagrams.pdf, on slides 12–14.",
            ],
            [
                ["CLI", "First interface"],
                "Add, resolve, escalate, peek, list, search, stats.",
                "main.cpp: eight operations, validated input, IDs from 1001.",
            ],
        ],
    )
    set_notes(
        s,
        "Two links to stress. First: the hospital story and the C++ types are the "
        "same object. A Ticket is a patient case. Priority is triage. Arrival order "
        "is fairness. Second: the CLI is a UX, not a throwaway. Every prompt is a "
        "decision the clerk must not get wrong: empty names are rejected, urgency "
        "is forced into 1–4, escalate cannot skip past Critical.",
    )

    # ------------------------------------------------------------------ slide 5 TL;DR
    s = prs.slides[4]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "TL;DR")
    set_all_text(shapes[1], "If we stopped here, know this")
    set_all_text(shapes[2], "WHAT")
    set_all_text(
        shapes[3],
        "A designed queue that classifies hospital emergencies into four urgency "
        "levels and always serves the most critical waiting case next.",
    )
    set_all_text(shapes[4], "WHY")
    set_all_text(
        shapes[5],
        "In an emergency department, first-come-first-served can kill. The loudest "
        "patient is not always the sickest. Classification has to be visible and fair.",
    )
    set_all_text(shapes[6], "HOW: FOUR MOVES")
    set_all_text(shapes[10], "01")
    set_all_text(shapes[11], "Classify it")
    set_all_text(
        shapes[12],
        "Name, complaint, urgency 1–4. Invalid input never becomes a case.",
    )
    set_all_text(shapes[13], "PART 1 · SLIDES 9–10")
    set_all_text(shapes[17], "02")
    set_all_text(shapes[18], "Queue it")
    set_all_text(
        shapes[19],
        "Insert already sorted. Same level keeps arrival order.",
    )
    set_all_text(shapes[20], "PART 2 · SLIDES 12–13")
    set_all_text(shapes[24], "03")
    set_all_text(shapes[25], "Serve it")
    set_all_text(
        shapes[26],
        "Peek or resolve the head. The next patient is never a hunt.",
    )
    set_all_text(shapes[27], "PART 2 · SLIDE 14")
    set_all_text(shapes[31], "04")
    set_all_text(shapes[32], "Escalate it")
    set_all_text(
        shapes[33],
        "If they worsen, raise urgency, keep their original arrival, re-insert.",
    )
    set_all_text(shapes[34], "PART 3 · SLIDES 16–17")
    set_notes(
        s,
        "If they only remember one slide, this is it. What: classify, queue, serve. "
        "Why: FIFO and noise are unsafe in an ED. How: four moves that map to the "
        "CLI. Classify is add ticket. Queue is the sorted insert. Serve is peek and "
        "dequeue. Escalate is remove-by-id, new priority, re-insert with the same "
        "arrival order so we do not punish the patient for having been waiting.",
    )

    # ------------------------------------------------------------------ slide 6 analogy
    s = prs.slides[5]
    shapes = list(s.shapes)
    replace_picture(shapes[2], ASSETS / "split_left.jpg")
    set_all_text(shapes[0], "THE BIG PICTURE")
    set_all_text(shapes[1], "Like standing at a fork")
    set_all_text(shapes[6], "CRITICAL  cannot wait")
    set_all_text(shapes[10], "STABLE  can wait")
    set_all_text(shapes[14], "THE CLERK  has to choose")
    set_all_text(
        shapes[15],
        "A fork in the road is the whole product: two patients, one next slot, a decision that must be designed.",
    )
    set_all_text(shapes[16], "IN THE WAITING ROOM")
    set_all_text(shapes[17], "IN TICKETQUEUE")
    pairs = [
        (19, "Two patients, two roads"),
        (21, "Two tickets, two urgencies"),
        (23, "The pause before stepping"),
        (25, "Classify before enqueue"),
        (27, "Whoever shouts louder"),
        (29, "Whoever is more critical"),
        (31, "Arrived earlier, same road"),
        (33, "arrivalOrder tie-break"),
        (35, '"See them in any order"'),
        (37, "Unsafe FIFO / no audit"),
    ]
    for idx, text in pairs:
        set_all_text(shapes[idx], text)
    set_notes(
        s,
        "If you have stood at a fork, you already understand TicketQueue. The left "
        "road is the patient who cannot wait. The right road is the patient who can. "
        "The person in the picture is the clerk. The product's job is to make that "
        "pause short, consistent, and fair. Question for the room: what happens if "
        "the clerk always takes the louder road?",
    )

    # ------------------------------------------------------------------ slide 7 running example
    s = prs.slides[6]
    shapes = list(s.shapes)
    replace_picture(shapes[2], ASSETS / "split_right.jpg")
    set_all_text(shapes[0], "OUR RUNNING EXAMPLE")
    set_all_text(shapes[1], "Meet TicketQueue")
    set_all_text(shapes[6], "CLASSIFY  urgency 1 to 4")
    set_all_text(shapes[10], "SERVE  the head of the queue")
    set_all_text(
        shapes[11],
        "A C++ CLI that lets a triage clerk register, escalate and resolve emergency cases in priority order.",
    )
    set_all_text(shapes[13], "4 levels")
    set_all_text(shapes[14], "Critical → Low")
    set_all_text(shapes[16], "O(1) next")
    set_all_text(shapes[17], "peek and resolve")
    set_all_text(shapes[19], "IDs 1001+")
    set_all_text(shapes[20], "auto-assigned")
    set_all_text(shapes[22], "8 actions")
    set_all_text(shapes[23], "the clerk's menu")
    set_all_text(
        shapes[24],
        "Stack  Ticket.h · PriorityQueue ADT · sorted linked list · main.cpp CLI",
    )
    set_notes(
        s,
        "TicketQueue is the case study for the rest of the deck. Four urgency levels, "
        "IDs from 1001, arrival order as a silent tie-break, eight menu actions. It is "
        "a console interface on purpose: we designed the decisions before the screens. "
        "The UML packet is the illustration of those decisions.",
    )

    # ------------------------------------------------------------------ slide 8 section 01
    s = prs.slides[7]
    shapes = list(s.shapes)
    set_all_text(shapes[1], "01")
    set_paragraphs(shapes[2], ["The problem", "we designed for"])
    set_all_text(
        shapes[3],
        "An emergency desk that is asked to be fast, fair and clinically ordered — at the same time",
    )
    set_notes(
        s,
        "Part one: the UX problem. Not 'how do we write a linked list', but 'how does "
        "a clerk decide who is next without improvising'. The data structure is how "
        "we made that decision durable.",
    )

    # ------------------------------------------------------------------ slide 9 three kinds
    s = prs.slides[8]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "1 · THE PROBLEM")
    set_all_text(shapes[1], "Three people in the story")
    set_all_text(shapes[5], "Patient")
    set_all_text(
        shapes[6],
        "Arrives with a complaint. Cannot safely negotiate their own place in line.",
    )
    set_all_text(shapes[7], "IN TICKETQUEUE")
    set_all_text(
        shapes[8],
        "A Ticket: ID, name, description, priority, arrivalOrder",
    )
    set_all_text(shapes[12], "Clerk")
    set_all_text(
        shapes[13],
        "Has seconds, not a committee. Must classify, find, escalate, and serve.",
    )
    set_all_text(shapes[14], "IN TICKETQUEUE")
    set_all_text(
        shapes[15],
        "The Support Agent in the use-case diagram; the menu in main.cpp",
    )
    set_all_text(shapes[19], "Queue")
    set_all_text(
        shapes[20],
        "The room's memory. If it forgets urgency, the clerk has to remember it.",
    )
    set_all_text(shapes[21], "IN TICKETQUEUE")
    set_all_text(
        shapes[22],
        "PriorityQueue: sorted list, head is always next",
    )
    set_notes(
        s,
        "Every hospital queue has three roles. The patient is not a customer-support "
        "ticket in real life, but in this system they are modelled as one: a named "
        "case with an urgency and an arrival. The clerk is the only actor. The queue "
        "is the product. If the queue does not hold the order, the clerk will invent one.",
    )

    # ------------------------------------------------------------------ slide 10 table + callouts
    s = prs.slides[9]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "1 · THE PROBLEM")
    set_all_text(shapes[1], "Who is next? Read the waiting room")
    fill_table(
        shapes[2],
        [
            ["Case", "Complaint", "Level", "Arrived", "FIFO would", "TQ serves"],
            ["#1001", "Sprained ankle", "4 Low", "1st", "1st", "4th"],
            ["#1002", "High fever", "2 High", "2nd", "2nd", "2nd"],
            ["#1003", "Chest pain", "1 Critical", "3rd", "3rd", "1st"],
            ["#1004", "Headache", "3 Medium", "4th", "4th", "3rd"],
            ["#1005", "Bleeding", "1 Critical", "5th", "5th", "2nd*"],
            ["#1006", "Prescription", "4 Low", "6th", "6th", "Last"],
        ],
    )
    set_all_text(shapes[4], "Same level")
    set_all_text(shapes[6], "More urgent")
    set_all_text(shapes[8], "Unsafe FIFO")
    set_all_text(shapes[12], "The problem")
    set_all_text(
        shapes[13],
        "FIFO would treat the ankle before the chest pain. Noise would too.",
    )
    set_all_text(shapes[17], "The fix")
    set_all_text(
        shapes[18],
        "Critical first. #1003 before #1005 because they arrived earlier.",
    )
    set_all_text(
        shapes[21],
        "Like seven people in a five-seat taxi: the room moves, but not safely, if order is wrong.",
    )
    set_all_text(
        shapes[24],
        "UX link: the queue is the interface. The clerk should never hunt for who is next.",
    )
    set_notes(
        s,
        "Read the table left to right. FIFO and TicketQueue disagree on the first "
        "patient. Chest pain arrived third, but is served first. The second Critical "
        "keeps their arrival: they are served after the earlier Critical, not instead "
        "of them. That is the fairness rule. Escalate later will move someone up a "
        "level without wiping that history.",
    )

    # ------------------------------------------------------------------ slide 11 section 02
    s = prs.slides[10]
    shapes = list(s.shapes)
    set_all_text(shapes[1], "02")
    set_all_text(shapes[2], "Design & architecture")
    set_all_text(
        shapes[3],
        "The UML is the product drawing: classes, actors, and the three core flows",
    )
    set_notes(
        s,
        "Part two: the drawings. We do not show UML as decoration. Class diagram is "
        "the object model the clerk depends on. Use cases are the jobs to be done. "
        "Sequence diagrams are the three flows we refuse to get wrong: add, escalate, resolve.",
    )

    # ------------------------------------------------------------------ slide 12 class diagram
    s = prs.slides[11]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "2 · ARCHITECTURE")
    set_all_text(shapes[1], "Class diagram: the C++ implementation")
    # remove table + pert callout, drop in UML
    remove_shape(shapes[2])
    remove_shape(shapes[3])
    for idx in range(4, 7):
        remove_shape(shapes[idx])
    add_picture(
        s,
        ASSETS / "crop-page-1.png",
        Emu(548640),
        Emu(1417320),
        Emu(11064240),
        Emu(4754880),
    )
    set_notes(
        s,
        "Walk the classes. Ticket is the patient case. Node is a list cell. "
        "PriorityQueue owns the nodes and keeps them sorted with before(). "
        "Main is the clerk's console: add, resolve, escalate, peek, list, search, "
        "stats. Counters hold nextID, nextArrival, created and resolved. Copying "
        "the queue is deleted so we never double-free a patient record.",
    )

    # ------------------------------------------------------------------ slide 13 use case
    s = prs.slides[12]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "2 · ARCHITECTURE")
    set_all_text(shapes[1], "Use cases: the clerk's jobs")
    # remove budget table, chart, and legend texts 2-15
    # Keep title placeholders 0,1 and slide number last
    named = {sh.name: sh for sh in s.shapes}
    remove_shape(named["Budget table"])
    remove_shape(named["Budget split chart"])
    for sh in list(s.shapes):
        if sh.name in {
            "Text 2",
            "Text 3",
            "Shape 4",
            "Text 5",
            "Text 6",
            "Text 7",
            "Shape 8",
            "Text 9",
            "Text 10",
            "Text 11",
            "Shape 12",
            "Text 13",
            "Text 14",
            "Text 15",
        }:
            remove_shape(sh)
    add_picture(
        s,
        ASSETS / "crop-page-5.png",
        Emu(457200),
        Emu(1554480),
        Emu(11216640),
        Emu(4572000),
    )
    set_notes(
        s,
        "One actor: the triage clerk, drawn as Support Agent because the first "
        "implementation is a ticket manager. Eight jobs, all including validate "
        "or find where it matters. Add, escalate, search, resolve next, view next, "
        "view all, statistics, exit. That is the information architecture of the menu. "
        "A hospital UI later should not invent new jobs; it should dress these ones.",
    )

    # ------------------------------------------------------------------ slide 14 sequence add
    s = prs.slides[13]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "2 · CORE FLOWS")
    set_all_text(shapes[1], "Add, escalate, resolve — the three sequences")
    named = {sh.name: sh for sh in s.shapes}
    remove_shape(named["Planned vs actual chart"])
    remove_shape(named["Earned value table"])
    for sh in list(s.shapes):
        if sh.name in {
            "Fuel gauge chip",
            "Fuel gauge icon",
            "Text 3",
            "Course link chip",
            "Course link icon",
            "Text 5",
        }:
            remove_shape(sh)
    # Left: add. Right stacked: escalate, resolve.
    add_picture(
        s,
        ASSETS / "crop-page-2.png",
        Emu(365760),
        Emu(1463040),
        Emu(5943600),
        Emu(4754880),
    )
    add_picture(
        s,
        ASSETS / "crop-page-3.png",
        Emu(6400800),
        Emu(1463040),
        Emu(5303520),
        Emu(2286000),
    )
    add_picture(
        s,
        ASSETS / "crop-page-4.png",
        Emu(6400800),
        Emu(3840480),
        Emu(5303520),
        Emu(2377440),
    )
    set_notes(
        s,
        "Three flows from the UML pack. Left: register a case — name, complaint, "
        "urgency 1–4, sorted insert. Top right: escalate — find, refuse if already "
        "Critical, remove, keep arrivalOrder, re-insert. Bottom right: resolve next "
        "— dequeue the head, or tell the clerk the room is empty. These are the only "
        "three sequences we allowed to stay complicated; everything else is a lookup.",
    )

    # ------------------------------------------------------------------ slide 15 section 03
    s = prs.slides[14]
    shapes = list(s.shapes)
    set_all_text(shapes[1], "03")
    set_all_text(shapes[2], "Flows, trade-offs & craft")
    set_all_text(
        shapes[3],
        "Escalate when they worsen. Resolve the head. Never skip the classification",
    )
    set_notes(
        s,
        "Part three: what happens after the first insert. People get worse. People "
        "get treated. People get looked up. The design has to hold under those moves, "
        "and we have to refuse the tempting shortcuts.",
    )

    # ------------------------------------------------------------------ slide 16 constraints -> UX choices
    s = prs.slides[15]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "3 · DESIGN TRADE-OFFS")
    set_all_text(shapes[1], "Every serving rule has a cost")
    set_all_text(shapes[3], "URGENCY")
    set_all_text(shapes[4], "ARRIVAL")
    set_all_text(shapes[5], "NOISE")
    set_all_text(shapes[6], "Fairness")
    set_all_text(shapes[7], "sits in the middle")
    set_all_text(
        shapes[10],
        "The triage rule: want them seen now? They must be more critical, or earlier at the same level.",
    )
    set_all_text(
        shapes[14],
        "Two arrivals: loud ankle (Low) and quiet chest pain (Critical). Who is next?",
    )
    set_all_text(shapes[16], "A")
    set_all_text(shapes[17], "Serve FIFO")
    set_all_text(shapes[18], "Ankle first")
    set_all_text(shapes[19], "Simple, clinically unsafe")
    set_all_text(shapes[21], "B")
    set_all_text(shapes[22], "Serve loudest")
    set_all_text(shapes[23], "Whoever protests")
    set_all_text(shapes[24], "Rewards noise, hides quiet risk")
    set_all_text(shapes[26], "C")
    set_all_text(shapes[27], "Classify + queue")
    set_all_text(shapes[28], "Chest pain first")
    set_all_text(shapes[29], "TicketQueue: our choice")
    set_all_text(shapes[31], "D")
    set_all_text(shapes[32], "Skip the level")
    set_all_text(shapes[33], "Faster intake")
    set_all_text(shapes[34], "Not an option: no audit, no order")
    set_all_text(
        shapes[35],
        "Whatever you choose: write the rule down. Ours is: lower priority number, then earlier arrival.",
    )
    set_notes(
        s,
        "Ask the room which option they would run at 2 a.m. A is how most informal "
        "queues work. B is how stressed rooms actually behave. C is TicketQueue. D "
        "is the false saving: skip classification to go faster, then nobody can "
        "defend the order. Quality sits in the middle of urgency, arrival and noise: "
        "the product has to protect it.",
    )

    # ------------------------------------------------------------------ slide 17 six moves
    s = prs.slides[16]
    shapes = list(s.shapes)
    set_all_text(shapes[0], "3 · THE INTERFACE")
    set_all_text(shapes[1], "Six operations the clerk actually uses")
    cards = [
        (5, "Enqueue"),
        (6, "Insert already sorted. Critical walks to the head; Low walks to the tail."),
        (7, "O(N) · SORTED LIST"),
        (11, "Resolve next"),
        (12, "Dequeue the head. The next patient is a decision, not a search."),
        (13, "O(1) · DEQUEUE"),
        (17, "Peek next"),
        (18, "See who is next without taking them. Handover, not commitment."),
        (19, "O(1) · PEEK"),
        (23, "Escalate"),
        (24, "They worsen: remove, raise urgency, re-insert, keep arrivalOrder."),
        (25, "FIND + REQUEUE"),
        (29, "Find by ID"),
        (30, "Look up one case in the waiting list when a name is not enough."),
        (31, "O(N) · SEARCH"),
        (35, "Statistics"),
        (36, "How many waiting at each level. The room's load, visible."),
        (37, "COUNT BY LEVEL"),
    ]
    for idx, text in cards:
        set_all_text(shapes[idx], text)
    set_notes(
        s,
        "Six operations, not a feature dump. Enqueue is classify made durable. "
        "Resolve and peek are serve. Escalate is the dangerous flow: we keep arrival "
        "so a late Critical does not jump an earlier Critical. Find and statistics "
        "are how the clerk stays oriented. View-all is the seventh, for the charge "
        "nurse who needs the whole room.",
    )

    # ------------------------------------------------------------------ slide 18 wrap-up
    s = prs.slides[17]
    shapes = list(s.shapes)
    replace_picture(shapes[0], ASSETS / "closing.jpg")
    set_all_text(shapes[4], "CRITICAL  the left-hand road")
    set_all_text(shapes[8], "THE CLERK  the pause")
    set_all_text(shapes[12], "STABLE  the right-hand road")
    set_all_text(shapes[13], "WRAP-UP")
    set_all_text(shapes[14], "Classify. Queue. Serve. Escalate.")
    set_all_text(shapes[16], "Of course we’ll see them in order. We just haven’t classified them yet.")
    set_all_text(shapes[17], "— Every waiting room, until someone names the rule")
    set_all_text(shapes[18], "Questions & discussion")
    set_notes(
        s,
        "Close on the same picture we opened with. The clerk is still at the fork, "
        "but now they have a rule: classify, queue, serve, escalate. Recap the four "
        "moves. Then the quote: it gets a laugh, and it is the ED story — on paper "
        "everyone is 'next' until someone writes the urgency down. Classification is "
        "what turns a scramble into a decision. Then open the floor.",
    )

    prs.save(str(OUT))
    print("saved", OUT, "bytes", OUT.stat().st_size)


if __name__ == "__main__":
    main()
