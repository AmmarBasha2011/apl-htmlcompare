"""مولّد تلقائياً — مكتبة htmlcompare لـ APL.

مكتبة htmlcompare للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية htmlcompare، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTMLCOMPARE_FUNCS = {
    "هتملكومبار_بارسير_بارس_هتمل": "htmlcompare.parser.parse_html",
    "هتملكومبار_تيستوتيلس_اسيرت_ديفيرينت_هتمل": "htmlcompare.testutils.assert_different_html",
    "هتملكومبار_تيستوتيلس_اسيرت_سام_هتمل": "htmlcompare.testutils.assert_same_html",
    "هتملكومبار_خيارات_كومبار_خيارات": "htmlcompare.options.CompareOptions",
    "هتملكومبار_كلي_هتملكومبار_كلي": "htmlcompare.cli.htmlcompare_cli",
    "هتملكومبار_كومبار_كس_كومبار_ستيليشيت": "htmlcompare.compare_css.compare_stylesheet",
    "هتملكومبار_كومبار_كس_كومبار_كس": "htmlcompare.compare_css.compare_css",
    "هتملكومبار_كومبار_كس_نورماليز_ستيليشيت": "htmlcompare.compare_css.normalize_stylesheet",
    "هتملكومبار_كومبار_كس_نورماليز_كس": "htmlcompare.compare_css.normalize_css",
    "هتملكومبار_كومبار_كس_هل_سيباراتور": "htmlcompare.compare_css.is_separator",
    "هتملكومبار_كومبار_كس_هل_وهيتيسباك": "htmlcompare.compare_css.is_whitespace",
    "هتملكومبار_كومبار_كومبار_هتمل": "htmlcompare.compare.compare_html",
    "هتملكومبار_نتيجة_فرق": "htmlcompare.result.Difference",
    "هتملكومبار_نتيجة_فرق_نوع": "htmlcompare.result.DifferenceType",
    "هتملكومبار_نتيجة_كومباريسون_نتيجة": "htmlcompare.result.ComparisonResult",
    "هتملكومبار_نوديس_دوكتيب": "htmlcompare.nodes.Doctype",
    "هتملكومبار_نوديس_دوكومينت": "htmlcompare.nodes.Document",
    "هتملكومبار_نوديس_كومينت": "htmlcompare.nodes.Comment",
    "هتملكومبار_نوديس_كونديتيونال_كومينت": "htmlcompare.nodes.ConditionalComment",
    "هتملكومبار_نوديس_كونديتيونال_كومينت_ماركير": "htmlcompare.nodes.ConditionalCommentMarker",
    "هتملكومبار_نوديس_نص_نود": "htmlcompare.nodes.TextNode",
    "هتملكومبار_نوديس_يليمينت": "htmlcompare.nodes.Element",
    "هتملكومبار_نورماليز_نورماليز_تري": "htmlcompare.normalize.normalize_tree",
    "هتملكومبار_يليمينتس_هل_اتوميك_ينلين_يليمينت": "htmlcompare.elements.is_atomic_inline_element",
    "هتملكومبار_يليمينتس_هل_بريفورماتيد_يليمينت": "htmlcompare.elements.is_preformatted_element",
    "هتملكومبار_يليمينتس_هل_بلوك_يليمينت": "htmlcompare.elements.is_block_element",
    "هتملكومبار_يليمينتس_هل_سيلف_كلوسينج_سيجنيفيكانت": "htmlcompare.elements.is_self_closing_significant",
    "هتملكومبار_يليمينتس_هل_فورسيد_سطر_بريك": "htmlcompare.elements.is_forced_line_break",
    "هتملكومبار_يليمينتس_هل_ينلين_يليمينت": "htmlcompare.elements.is_inline_element",
}

HTMLCOMPARE_CONSTS = {
}

IMPORT_MODULES = ['htmlcompare', 'htmlcompare.cli', 'htmlcompare.compare', 'htmlcompare.compare_css', 'htmlcompare.elements', 'htmlcompare.nodes', 'htmlcompare.normalize', 'htmlcompare.options', 'htmlcompare.parser', 'htmlcompare.result', 'htmlcompare.testutils']
IMPORT_CHECK = r"(?<![\w.])(?:htmlcompare)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTMLCOMPARE_HELP = [
    "# htmlcompare - مكتبة htmlcompare للغة APL",
]

_HTMLCOMPARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _htmlcompare_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTMLCOMPARE_CONSTS:
        return HTMLCOMPARE_CONSTS[word]
    if word in HTMLCOMPARE_FUNCS:
        return HTMLCOMPARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTMLCOMPARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTMLCOMPARE_TOKEN.sub(_htmlcompare_replace, text)
