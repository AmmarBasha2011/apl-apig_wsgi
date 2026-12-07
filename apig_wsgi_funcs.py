"""مولّد تلقائياً — مكتبة apig_wsgi لـ APL.

مكتبة apig_wsgi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apig_wsgi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIG_WSGI_FUNCS = {
    "ابيج_وسجي_V_1_ريسبونس": "apig_wsgi.V1Response",
    "ابيج_وسجي_V_1_ريسبونس_اس_ابيج_ريسبونس": "apig_wsgi.V1Response.as_apig_response",
    "ابيج_وسجي_V_2_ريسبونس": "apig_wsgi.V2Response",
    "ابيج_وسجي_V_2_ريسبونس_اس_ابيج_ريسبونس": "apig_wsgi.V2Response.as_apig_response",
    "ابيج_وسجي_أساس_ريسبونس": "apig_wsgi.BaseResponse",
    "ابيج_وسجي_أساس_ريسبونس_اس_ابيج_ريسبونس": "apig_wsgi.BaseResponse.as_apig_response",
    "ابيج_وسجي_أساس_ريسبونس_استهلك": "apig_wsgi.BaseResponse.consume",
    "ابيج_وسجي_أساس_ريسبونس_بدء_ريسبونس": "apig_wsgi.BaseResponse.start_response",
    "ابيج_وسجي_جلب_بودي": "apig_wsgi.get_body",
    "ابيج_وسجي_جلب_ينفيرون_ف_1": "apig_wsgi.get_environ_v1",
    "ابيج_وسجي_جلب_ينفيرون_ف_2": "apig_wsgi.get_environ_v2",
    "ابيج_وسجي_ماك_لامبدا_هاندلير": "apig_wsgi.make_lambda_handler",
}

APIG_WSGI_CONSTS = {
    "ابيج_وسجي_ريسيرفيد_URI_تشاراكتيرس": "apig_wsgi.RESERVED_URI_CHARACTERS",
}

IMPORT_MODULES = ['apig_wsgi']
IMPORT_CHECK = r"(?<![\w.])(?:apig_wsgi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIG_WSGI_HELP = [
    "# apig_wsgi - مكتبة apig_wsgi للغة APL",
]

_APIG_WSGI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apig_wsgi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIG_WSGI_CONSTS:
        return APIG_WSGI_CONSTS[word]
    if word in APIG_WSGI_FUNCS:
        return APIG_WSGI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIG_WSGI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIG_WSGI_TOKEN.sub(_apig_wsgi_replace, text)
