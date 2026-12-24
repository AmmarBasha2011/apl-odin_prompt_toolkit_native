"""مولّد تلقائياً — مكتبة odin_prompt_toolkit_native لـ APL.

مكتبة odin_prompt_toolkit_native للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية odin_prompt_toolkit_native، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ODIN_PROMPT_TOOLKIT_NATIVE_FUNCS = {
    "ودين_برومبت_تولكيت_ناتيف_ودين_برومبت_تولكيت_ناتيف_سيمهاش_لش_مولتي": "odin_prompt_toolkit_native.odin_prompt_toolkit_native.simhash_lsh_multi",
    "ودين_برومبت_تولكيت_ناتيف_ودين_برومبت_تولكيت_ناتيف_كوسين_فروم_هامينج": "odin_prompt_toolkit_native.odin_prompt_toolkit_native.cosine_from_hamming",
    "ودين_برومبت_تولكيت_ناتيف_ودين_برومبت_تولكيت_ناتيف_كومبوت_يمبيدينج_شا_256": "odin_prompt_toolkit_native.odin_prompt_toolkit_native.compute_embedding_sha256",
    "ودين_برومبت_تولكيت_ناتيف_ودين_برومبت_تولكيت_ناتيف_نورماليز_فيكتور": "odin_prompt_toolkit_native.odin_prompt_toolkit_native.normalize_vector",
    "ودين_برومبت_تولكيت_ناتيف_ودين_برومبت_تولكيت_ناتيف_هامينج_ديستانك_هيكس": "odin_prompt_toolkit_native.odin_prompt_toolkit_native.hamming_distance_hex",
}

ODIN_PROMPT_TOOLKIT_NATIVE_CONSTS = {
}

IMPORT_MODULES = ['odin_prompt_toolkit_native', 'odin_prompt_toolkit_native.odin_prompt_toolkit_native']
IMPORT_CHECK = r"(?<![\w.])(?:odin_prompt_toolkit_native)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ODIN_PROMPT_TOOLKIT_NATIVE_HELP = [
    "# odin_prompt_toolkit_native - مكتبة odin_prompt_toolkit_native للغة APL",
]

_ODIN_PROMPT_TOOLKIT_NATIVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _odin_prompt_toolkit_native_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ODIN_PROMPT_TOOLKIT_NATIVE_CONSTS:
        return ODIN_PROMPT_TOOLKIT_NATIVE_CONSTS[word]
    if word in ODIN_PROMPT_TOOLKIT_NATIVE_FUNCS:
        return ODIN_PROMPT_TOOLKIT_NATIVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ODIN_PROMPT_TOOLKIT_NATIVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ODIN_PROMPT_TOOLKIT_NATIVE_TOKEN.sub(_odin_prompt_toolkit_native_replace, text)
