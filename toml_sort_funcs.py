"""مولّد تلقائياً — مكتبة toml_sort لـ APL.

مكتبة toml_sort للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toml_sort، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOML_SORT_FUNCS = {
    "تومل_رتّب_توملسورت_تومل_رتّب": "toml_sort.tomlsort.TomlSort",
    "تومل_رتّب_توملسورت_تومل_رتّب_رتّب_إعداد": "toml_sort.tomlsort.TomlSort.sort_config",
    "تومل_رتّب_توملسورت_تومل_رتّب_مرتب": "toml_sort.tomlsort.TomlSort.sorted",
    "تومل_رتّب_توملسورت_رتّب_كونفيجوراتيون": "toml_sort.tomlsort.SortConfiguration",
    "تومل_رتّب_توملسورت_رتّب_وفيريد_كونفيجوراتيون": "toml_sort.tomlsort.SortOverrideConfiguration",
    "تومل_رتّب_توملسورت_فورماتينج_كونفيجوراتيون": "toml_sort.tomlsort.FormattingConfiguration",
    "تومل_رتّب_توملسورت_كومينت_كونفيجوراتيون": "toml_sort.tomlsort.CommentConfiguration",
    "تومل_رتّب_كلي_اقرأ_ملف": "toml_sort.cli.read_file",
    "تومل_رتّب_كلي_اكتب_ملف": "toml_sort.cli.write_file",
    "تومل_رتّب_كلي_بارس_إعداد": "toml_sort.cli.parse_config",
    "تومل_رتّب_كلي_بارس_إعداد_وفيريديس": "toml_sort.cli.parse_config_overrides",
    "تومل_رتّب_كلي_بارس_رتّب_أول": "toml_sort.cli.parse_sort_first",
    "تومل_رتّب_كلي_برينتير": "toml_sort.cli.printerr",
    "تومل_رتّب_كلي_جلب_بارسير": "toml_sort.cli.get_parser",
    "تومل_رتّب_كلي_جلب_فيرسيون": "toml_sort.cli.get_version",
    "تومل_رتّب_كلي_حمّل_بيبروجيكت": "toml_sort.cli.load_pyproject",
    "تومل_رتّب_كلي_فاليدات_اند_انسخ": "toml_sort.cli.validate_and_copy",
    "تومل_رتّب_كلي_كلي": "toml_sort.cli.cli",
}

TOML_SORT_CONSTS = {
    "تومل_رتّب_كلي_STD_تدفق": "toml_sort.cli.STD_STREAM",
    "تومل_رتّب_كلي_ينكودينج": "toml_sort.cli.ENCODING",
}

IMPORT_MODULES = ['toml_sort', 'toml_sort.cli', 'toml_sort.tomlsort']
IMPORT_CHECK = r"(?<![\w.])(?:toml_sort)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOML_SORT_HELP = [
    "# toml_sort - مكتبة toml_sort للغة APL",
]

_TOML_SORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toml_sort_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOML_SORT_CONSTS:
        return TOML_SORT_CONSTS[word]
    if word in TOML_SORT_FUNCS:
        return TOML_SORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOML_SORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOML_SORT_TOKEN.sub(_toml_sort_replace, text)
