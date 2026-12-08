"""مولّد تلقائياً — مكتبة bitconvertor لـ APL.

مكتبة bitconvertor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bitconvertor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITCONVERTOR_FUNCS = {
    "بيتكونفيرتور_بيتكونفيرتور_بيناري_إلى_حرف": "bitconvertor.bitconvertor.binary_to_char",
    "بيتكونفيرتور_بيتكونفيرتور_بيناري_إلى_ديسيمال": "bitconvertor.bitconvertor.binary_to_decimal",
    "بيتكونفيرتور_بيتكونفيرتور_بيناري_إلى_نص": "bitconvertor.bitconvertor.binary_to_string",
    "بيتكونفيرتور_بيتكونفيرتور_بيناري_إلى_هيكساديسيمال": "bitconvertor.bitconvertor.binary_to_hexadecimal",
    "بيتكونفيرتور_بيتكونفيرتور_حرف_إلى_بيناري": "bitconvertor.bitconvertor.char_to_binary",
    "بيتكونفيرتور_بيتكونفيرتور_حرف_إلى_ديسيمال": "bitconvertor.bitconvertor.char_to_decimal",
    "بيتكونفيرتور_بيتكونفيرتور_حرف_إلى_هيكساديسيمال": "bitconvertor.bitconvertor.char_to_hexadecimal",
    "بيتكونفيرتور_بيتكونفيرتور_ديسيمال_إلى_بيناري": "bitconvertor.bitconvertor.decimal_to_binary",
    "بيتكونفيرتور_بيتكونفيرتور_ديسيمال_إلى_حرف": "bitconvertor.bitconvertor.decimal_to_char",
    "بيتكونفيرتور_بيتكونفيرتور_ديسيمال_إلى_نص": "bitconvertor.bitconvertor.decimal_to_string",
    "بيتكونفيرتور_بيتكونفيرتور_ديسيمال_إلى_هيكساديسيمال": "bitconvertor.bitconvertor.decimal_to_hexadecimal",
    "بيتكونفيرتور_بيتكونفيرتور_فيريفي_بيناري": "bitconvertor.bitconvertor.verify_binary",
    "بيتكونفيرتور_بيتكونفيرتور_فيريفي_حرف": "bitconvertor.bitconvertor.verify_char",
    "بيتكونفيرتور_بيتكونفيرتور_فيريفي_ديسيمال": "bitconvertor.bitconvertor.verify_decimal",
    "بيتكونفيرتور_بيتكونفيرتور_فيريفي_نص": "bitconvertor.bitconvertor.verify_string",
    "بيتكونفيرتور_بيتكونفيرتور_فيريفي_هيكساديسيمال": "bitconvertor.bitconvertor.verify_hexadecimal",
    "بيتكونفيرتور_بيتكونفيرتور_كلين_بيناري": "bitconvertor.bitconvertor.clean_binary",
    "بيتكونفيرتور_بيتكونفيرتور_كلين_هيكساديسيمال": "bitconvertor.bitconvertor.clean_hexadecimal",
    "بيتكونفيرتور_بيتكونفيرتور_كونفيرسيون_خطأ": "bitconvertor.bitconvertor.ConversionError",
    "بيتكونفيرتور_بيتكونفيرتور_نص_إلى_بيناري": "bitconvertor.bitconvertor.string_to_binary",
    "بيتكونفيرتور_بيتكونفيرتور_نص_إلى_ديسيمال": "bitconvertor.bitconvertor.string_to_decimal",
    "بيتكونفيرتور_بيتكونفيرتور_نص_إلى_هيكساديسيمال": "bitconvertor.bitconvertor.string_to_hexadecimal",
    "بيتكونفيرتور_بيتكونفيرتور_هيكساديسيمال_إلى_بيناري": "bitconvertor.bitconvertor.hexadecimal_to_binary",
    "بيتكونفيرتور_بيتكونفيرتور_هيكساديسيمال_إلى_حرف": "bitconvertor.bitconvertor.hexadecimal_to_char",
    "بيتكونفيرتور_بيتكونفيرتور_هيكساديسيمال_إلى_ديسيمال": "bitconvertor.bitconvertor.hexadecimal_to_decimal",
    "بيتكونفيرتور_بيتكونفيرتور_هيكساديسيمال_إلى_نص": "bitconvertor.bitconvertor.hexadecimal_to_string",
}

BITCONVERTOR_CONSTS = {
}

IMPORT_MODULES = ['bitconvertor', 'bitconvertor.bitconvertor']
IMPORT_CHECK = r"(?<![\w.])(?:bitconvertor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITCONVERTOR_HELP = [
    "# bitconvertor - مكتبة bitconvertor للغة APL",
]

_BITCONVERTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitconvertor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITCONVERTOR_CONSTS:
        return BITCONVERTOR_CONSTS[word]
    if word in BITCONVERTOR_FUNCS:
        return BITCONVERTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITCONVERTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITCONVERTOR_TOKEN.sub(_bitconvertor_replace, text)
