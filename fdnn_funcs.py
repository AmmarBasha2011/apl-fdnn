"""مولّد تلقائياً — مكتبة fdnn لـ APL.

مكتبة FDNN للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية FDNN، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FDNN_FUNCS = {
    "FDNN_فدن_بويلد_فدن": "FDNN.fdnn.build_fdnn",
    "FDNN_فدن_ريدوك_برود_لير": "FDNN.fdnn.Reduce_Prod_Layer",
    "FDNN_فدن_ريدوك_برود_لير_استدعاء": "FDNN.fdnn.Reduce_Prod_Layer.call",
    "FDNN_فدن_كونكات_لير": "FDNN.fdnn.Concat_Layer",
    "FDNN_فدن_كونكات_لير_استدعاء": "FDNN.fdnn.Concat_Layer.call",
    "FDNN_فدن_ميمبيرشيب_فونكتيون_لير": "FDNN.fdnn.MembershipFunctionLayer",
    "FDNN_فدن_ميمبيرشيب_فونكتيون_لير_استدعاء": "FDNN.fdnn.MembershipFunctionLayer.call",
    "FDNN_فدن_ميمبيرشيب_فونكتيون_لير_بويلد": "FDNN.fdnn.MembershipFunctionLayer.build",
}

FDNN_CONSTS = {
}

IMPORT_MODULES = ['FDNN', 'FDNN.fdnn']
IMPORT_CHECK = r"(?<![\w.])(?:FDNN)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FDNN_HELP = [
    "# fdnn - مكتبة FDNN للغة APL",
]

_FDNN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fdnn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FDNN_CONSTS:
        return FDNN_CONSTS[word]
    if word in FDNN_FUNCS:
        return FDNN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FDNN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FDNN_TOKEN.sub(_fdnn_replace, text)
