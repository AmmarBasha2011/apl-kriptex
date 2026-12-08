"""مولّد تلقائياً — مكتبة kriptex لـ APL.

مكتبة kriptex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kriptex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KRIPTEX_FUNCS = {
    "كريبتيكس_كريبتيكس_اب_كريبتيكس": "kriptex.kriptex_app.Kriptex",
    "كريبتيكس_كريبتيكس_اب_كريبتيكس_تشانج_سيمبول": "kriptex.kriptex_app.Kriptex.change_symbol",
    "كريبتيكس_كريبتيكس_اب_كريبتيكس_حمّل_سيمبولس": "kriptex.kriptex_app.Kriptex.load_symbols",
    "كريبتيكس_كريبتيكس_اب_كريبتيكس_ديكريبت_ملف": "kriptex.kriptex_app.Kriptex.decrypt_file",
    "كريبتيكس_كريبتيكس_اب_كريبتيكس_ينكريبت_ملف": "kriptex.kriptex_app.Kriptex.encrypt_file",
    "كريبتيكس_كريبتيكس_اب_كريبتيكس_ينيت_UI": "kriptex.kriptex_app.Kriptex.initUI",
    "كريبتيكس_مين_مين": "kriptex.main.main",
    "كريبتيكس_ينكريبتيون_ديكريبت_3_ديس": "kriptex.encryption.decrypt_3des",
    "كريبتيكس_ينكريبتيون_ديكريبت_ايس": "kriptex.encryption.decrypt_aes",
    "كريبتيكس_ينكريبتيون_ديكريبت_رسا": "kriptex.encryption.decrypt_rsa",
    "كريبتيكس_ينكريبتيون_ديكريبت_شا_256": "kriptex.encryption.decrypt_sha256",
    "كريبتيكس_ينكريبتيون_ديكريبت_ملف": "kriptex.encryption.decrypt_file",
    "كريبتيكس_ينكريبتيون_ينكريبت_3_ديس": "kriptex.encryption.encrypt_3des",
    "كريبتيكس_ينكريبتيون_ينكريبت_ايس": "kriptex.encryption.encrypt_aes",
    "كريبتيكس_ينكريبتيون_ينكريبت_رسا": "kriptex.encryption.encrypt_rsa",
    "كريبتيكس_ينكريبتيون_ينكريبت_شا_256": "kriptex.encryption.encrypt_sha256",
    "كريبتيكس_ينكريبتيون_ينكريبت_ملف": "kriptex.encryption.encrypt_file",
}

KRIPTEX_CONSTS = {
    "كريبتيكس_كريبتيكس_اب_افتراضي_URL": "kriptex.kriptex_app.DEFAULT_URL",
}

IMPORT_MODULES = ['kriptex', 'kriptex.encryption', 'kriptex.kriptex_app', 'kriptex.main']
IMPORT_CHECK = r"(?<![\w.])(?:kriptex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KRIPTEX_HELP = [
    "# kriptex - مكتبة kriptex للغة APL",
]

_KRIPTEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kriptex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KRIPTEX_CONSTS:
        return KRIPTEX_CONSTS[word]
    if word in KRIPTEX_FUNCS:
        return KRIPTEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KRIPTEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KRIPTEX_TOKEN.sub(_kriptex_replace, text)
