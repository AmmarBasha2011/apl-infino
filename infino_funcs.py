"""مولّد تلقائياً — مكتبة infino لـ APL.

مكتبة infino للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية infino، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFINO_FUNCS = {
    "ينفينو_الريدي_رونينج_خطأ": "infino.AlreadyRunningError",
    "ينفينو_ستشيما_خطأ": "infino.SchemaError",
    "ينفينو_كونفليكت_خطأ": "infino.ConflictError",
    "ينفينو_كونيكتيون_ميموري_بودجيت_خطأ": "infino.ConnectionMemoryBudgetError",
    "ينفينو_ونافيلابل_خطأ": "infino.UnavailableError",
    "ينفينو_ينفينو_خطأ": "infino.InfinoError",
}

INFINO_CONSTS = {
}

IMPORT_MODULES = ['infino']
IMPORT_CHECK = r"(?<![\w.])(?:infino)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFINO_HELP = [
    "# infino - مكتبة infino للغة APL",
]

_INFINO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _infino_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFINO_CONSTS:
        return INFINO_CONSTS[word]
    if word in INFINO_FUNCS:
        return INFINO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFINO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFINO_TOKEN.sub(_infino_replace, text)
