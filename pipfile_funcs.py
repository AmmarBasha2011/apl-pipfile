"""مولّد تلقائياً — مكتبة pipfile لـ APL.

مكتبة pipfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pipfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIPFILE_FUNCS = {
    "بيبفيل_ابي_بيبفيل": "pipfile.api.Pipfile",
    "بيبفيل_ابي_بيبفيل_اسيرت_ريكويريمينتس": "pipfile.api.Pipfile.assert_requirements",
    "بيبفيل_ابي_بيبفيل_بارسير": "pipfile.api.PipfileParser",
    "بيبفيل_ابي_بيبفيل_بارسير_بارس": "pipfile.api.PipfileParser.parse",
    "بيبفيل_ابي_بيبفيل_جد": "pipfile.api.Pipfile.find",
    "بيبفيل_ابي_بيبفيل_حمّل": "pipfile.api.Pipfile.load",
    "بيبفيل_ابي_بيبفيل_قفل": "pipfile.api.Pipfile.lock",
    "بيبفيل_ابي_حمّل": "pipfile.api.load",
    "بيبفيل_ابي_فورمات_فول_فيرسيون": "pipfile.api.format_full_version",
    "بيبفيل_ابي_والك_وب": "pipfile.api.walk_up",
}

PIPFILE_CONSTS = {
}

IMPORT_MODULES = ['pipfile', 'pipfile.api']
IMPORT_CHECK = r"(?<![\w.])(?:pipfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIPFILE_HELP = [
    "# pipfile - مكتبة pipfile للغة APL",
]

_PIPFILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pipfile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIPFILE_CONSTS:
        return PIPFILE_CONSTS[word]
    if word in PIPFILE_FUNCS:
        return PIPFILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIPFILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIPFILE_TOKEN.sub(_pipfile_replace, text)
