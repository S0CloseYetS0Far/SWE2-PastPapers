"""Question-bank helpers. Each data_*.py file calls these to register questions."""
Q = []          # all questions, in registration order
BY_ID = {}

CHAPTERS = {
    1: {"title": "Introduction", "deck": "introduction.pptx", "slides": 16},
    2: {"title": "Project Management", "deck": "project management.pptx", "slides": 33},
    3: {"title": "Quality Management", "deck": "quality mangment.pptx", "slides": 32},
    4: {"title": "Object-Oriented Analysis & Design", "deck": "object-Oriented sowfware analysis and design.pptx", "slides": 27},
    5: {"title": "Source Code Quality", "deck": "Source code Quality.pptx", "slides": 36},
    6: {"title": "Dependability & Reliability", "deck": "Dependability and reliability.pptx", "slides": 33},
    7: {"title": "Security Engineering", "deck": "security engineering.pptx", "slides": 44},
    8: {"title": "Software Testing", "deck": "Chapter 8- Software Testing.pptx", "slides": 81},
    9: {"title": "Formal Specification", "deck": "Chapter 9 - Formal Specification.pptx", "slides": 11},
    10: {"title": "Software Evolution", "deck": "Chapter 10 - Software Evolution.pptx", "slides": 26},
    11: {"title": "Other Topics (Configuration Management, Patterns, SaaS)", "deck": None},
}

# Older data_*.py files were written before the course order was corrected; map their numbers to CHAPTERS.
# Sources registered with legacy=False already use the CHAPTERS numbering.
RENUMBER = {4: 5, 5: 4, 6: 7, 7: 6, 9: 11, 10: 11}

# Older questions whose decks (chapters 8-10) arrived later: id -> (chapter, slides). "" = topic fits, answer not on a slide.
PLACE = {
    "F26a-4-1": (8, "16, 20–29"), "F26a-4-2": (8, "50, 53"), "F26a-4-3": (8, "78"),
    "F25b-4A": (8, "16, 20–29"), "F25b-4B-1": (8, "50, 53"), "F25b-4B-2": (8, "9–11"), "F25b-4B-3": (8, "55, 60, 70"),
    "F24c-3-1": (8, "23, 27–29"), "F24c-3-2": (8, "48, 50, 53"), "F24c-1-3": (8, "64"),
    "F24b-2-9": (8, "74"), "F24b-2-10": (8, "3"), "F24b-4": (8, "72, 75"),
    "F23c-1-3": (8, "3, 77"), "F23c-1-8": (8, "73, 77"), "F23c-1-9": (8, "7, 72"), "F23c-1-10": (8, "4"),
    "F23c-2-3": (8, "5"), "F23c-2-5": (8, "75, 76"), "F23c-2-6": (8, "3"), "F23c-2-7": (8, "20"),
    "F23a-3": (8, "72, 75"), "F23a-1-1": (8, "60, 64"),
    "F21a-1-7": (8, "49, 50"), "F21a-1-8": (8, "53"), "F21a-3-1": (8, "12, 20, 44"), "F21a-3-2": (8, "23, 27–30"), "M21a-2-3": (8, "55"),
    "Q21-6a": (8, "9, 12"), "Q21-6b": (8, "21"), "Q21-6c": (8, "50, 53"), "Q21-6d": (8, "44"), "Q21-6f": (8, "15, 23"),
    "Q21-2b": (8, "64"), "Q21-2f": (8, "63, 64"),
    "F24c-1-2": (9, ""), "F24b-1-7": (9, ""), "F24b-2-1": (9, ""), "F24b-2-6": (9, ""),
    "F23c-2-9": (9, ""), "F23c-2-10": (9, "3"), "F23a-2-7": (9, ""), "F23a-2-9": (9, ""),
    "F26a-5": (10, "5, 13, 14, 19, 25"), "F25b-5": (10, "3, 5, 9, 13, 22, 25, 26"), "F24c-2": (10, "5, 25, 26"),
    "F23c-1-4": (10, "5"), "F23c-2-1": (10, "19, 22"), "F23c-2-2": (10, ""), "F23c-2-4": (10, ""),
    "F23a-2-1": (10, "4"), "F23a-2-2": (10, "6"), "F23a-2-3": (10, "19"), "F23a-2-4": (10, "16"), "F23a-2-5": (10, "25"),
}

SOURCES = {}


def src(id, label, file, legacy=True):
    SOURCES[id] = {"id": id, "label": label, "file": file}
    if not legacy:
        MODERN.add(id)


MODERN = set()


def _add(d):
    assert d["id"] not in BY_ID, "duplicate id " + d["id"]
    if d["from"][0]["s"] not in MODERN:
        d["ch"] = RENUMBER.get(d["ch"], d["ch"])
    if d["id"] in PLACE:
        d["ch"], d["sl"] = PLACE[d["id"]]
    assert d["ch"] in CHAPTERS, d
    Q.append(d)
    BY_ID[d["id"]] = d
    return d


def _from(s, qn, pg):
    assert s in SOURCES, s
    return [{"s": s, "qn": qn, "pg": pg}]


def mcq(id, ch, sl, tp, q, o, a, e, s, qn, pg=None, **kw):
    """a = index of the correct option (0-based) or letter."""
    if isinstance(a, str):
        a = "abcdefgh".index(a.lower())
    assert 0 <= a < len(o), id
    return _add(dict(id=id, ch=ch, sl=str(sl), tp=tp, t="mcq", q=q, o=o, a=a, e=e, **{"from": _from(s, qn, pg)}, **kw))


def tf(id, ch, sl, tp, q, a, e, s, qn, pg=None, **kw):
    """a = True/False."""
    return _add(dict(id=id, ch=ch, sl=str(sl), tp=tp, t="tf", q=q, a=0 if a else 1, e=e, **{"from": _from(s, qn, pg)}, **kw))


def short(id, ch, sl, tp, q, a, e, s, qn, pg=None, **kw):
    return _add(dict(id=id, ch=ch, sl=str(sl), tp=tp, t="short", q=q, a=a, e=e, **{"from": _from(s, qn, pg)}, **kw))


PENDING = []


def also(id, s, qn, pg=None):
    """The same question appeared again in another exam (resolved after all files load)."""
    assert s in SOURCES, s
    PENDING.append((id, {"s": s, "qn": qn, "pg": pg}))


def table(head, rows):
    h = '<table class="mini"><tr>' + "".join("<th>%s</th>" % c for c in head) + "</tr>"
    for r in rows:
        h += "<tr>" + "".join("<td>%s</td>" % c for c in r) + "</tr>"
    return h + "</table>"


def ol(items):
    return "<ol>" + "".join("<li>%s</li>" % i for i in items) + "</ol>"


def ul(items):
    return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"
