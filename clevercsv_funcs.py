"""مولّد تلقائياً — مكتبة clevercsv لـ APL.

مكتبة auxiliary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية auxiliary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLEVERCSV_FUNCS = {
    "اوكسيلياري_هومان_اسكير": "auxiliary.human.Asker",
    "اوكسيلياري_هومان_اسكير_أغلق": "auxiliary.human.Asker.close",
    "اوكسيلياري_هومان_اسكير_أغلق_فيم": "auxiliary.human.Asker.close_vim",
    "اوكسيلياري_هومان_اسكير_أغلق_ليس": "auxiliary.human.Asker.close_less",
    "اوكسيلياري_هومان_اسكير_اسك_كويستيون": "auxiliary.human.Asker.ask_question",
    "اوكسيلياري_هومان_اسكير_افتح_فيم": "auxiliary.human.Asker.open_vim",
    "اوكسيلياري_هومان_اسكير_افتح_ليس": "auxiliary.human.Asker.open_less",
    "اوكسيلياري_هومان_اسكير_بروسيس": "auxiliary.human.Asker.process",
    "اوكسيلياري_هومان_اسكير_حمّل_ملف": "auxiliary.human.Asker.load_file",
    "اوكسيلياري_هومان_اسكير_كويت": "auxiliary.human.Asker.quit",
    "اوكسيلياري_هومان_اسكير_هيغليغت_حرف": "auxiliary.human.Asker.highlight_char",
    "اوكسيلياري_هومان_انوتات_ملف": "auxiliary.human.annotate_file",
    "اوكسيلياري_هومان_بارس_ارجس": "auxiliary.human.parse_args",
    "اوكسيلياري_هومان_بروسيس": "auxiliary.human.process",
    "اوكسيلياري_هومان_بيرويس": "auxiliary.human.pairwise",
    "اوكسيلياري_هومان_جلب_كوتيتشار_خيارات": "auxiliary.human.get_quotechar_options",
    "اوكسيلياري_هومان_جلب_يسكابيتشار_خيارات": "auxiliary.human.get_escapechar_options",
    "اوكسيلياري_هومان_جلب_ينكودينج": "auxiliary.human.get_encoding",
    "اوكسيلياري_هومان_حمّل_ملف": "auxiliary.human.load_file",
    "اوكسيلياري_هومان_فرّغ_نتيجة": "auxiliary.human.dump_result",
    "اوكسيلياري_هومان_مين": "auxiliary.human.main",
    "اوكسيلياري_هومان_هل_بوتينتيال_يسكابيتشار": "auxiliary.human.is_potential_escapechar",
    "اوكسيلياري_هومان_يملك_ينيتيال_سباك": "auxiliary.human.has_initial_space",
    "اوكسيلياري_هومان_ينيت_تموكس": "auxiliary.human.init_tmux",
}

CLEVERCSV_CONSTS = {
}

IMPORT_MODULES = ['auxiliary', 'auxiliary.human']
IMPORT_CHECK = r"(?<![\w.])(?:auxiliary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLEVERCSV_HELP = [
    "# clevercsv - مكتبة auxiliary للغة APL",
]

_CLEVERCSV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clevercsv_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLEVERCSV_CONSTS:
        return CLEVERCSV_CONSTS[word]
    if word in CLEVERCSV_FUNCS:
        return CLEVERCSV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLEVERCSV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLEVERCSV_TOKEN.sub(_clevercsv_replace, text)
