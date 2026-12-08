"""مولّد تلقائياً — مكتبة flake8_annotations لـ APL.

مكتبة flake8_annotations للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_annotations، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_ANNOTATIONS_FUNCS = {
    "فلاك_8_انوتاتيونس_است_والكير_ارجومينت": "flake8_annotations.ast_walker.Argument",
    "فلاك_8_انوتاتيونس_است_والكير_ارجومينت_فروم_ارج_نود": "flake8_annotations.ast_walker.Argument.from_arg_node",
    "فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور": "flake8_annotations.ast_walker.ReturnVisitor",
    "فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_سويتش_كونتيكست": "flake8_annotations.ast_walker.ReturnVisitor.switch_context",
    "فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "flake8_annotations.ast_walker.ReturnVisitor.visit_AsyncFunctionDef",
    "فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_فيسيت_ريتورن": "flake8_annotations.ast_walker.ReturnVisitor.visit_Return",
    "فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_فيسيت_فونكتيون_ديف": "flake8_annotations.ast_walker.ReturnVisitor.visit_FunctionDef",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون": "flake8_annotations.ast_walker.Function",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_انوتاتيد_ارجومينتس": "flake8_annotations.ast_walker.Function.get_annotated_arguments",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_فونكتيون_نوع": "flake8_annotations.ast_walker.Function.get_function_type",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_كلاس_مزخرف_نوع": "flake8_annotations.ast_walker.Function.get_class_decorator_type",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_ميسيد_انوتاتيونس": "flake8_annotations.ast_walker.Function.get_missed_annotations",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فروم_فونكتيون_نود": "flake8_annotations.ast_walker.Function.from_function_node",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور": "flake8_annotations.ast_walker.FunctionVisitor",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_سويتش_كونتيكست": "flake8_annotations.ast_walker.FunctionVisitor.switch_context",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "flake8_annotations.ast_walker.FunctionVisitor.visit_AsyncFunctionDef",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_فيسيت_فونكتيون_ديف": "flake8_annotations.ast_walker.FunctionVisitor.visit_FunctionDef",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_فيسيت_كلاس_ديف": "flake8_annotations.ast_walker.FunctionVisitor.visit_ClassDef",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_كولون_سيكير": "flake8_annotations.ast_walker.Function.colon_seeker",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_هل_ديناميكالي_تيبيد": "flake8_annotations.ast_walker.Function.is_dynamically_typed",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_هل_فولي_انوتاتيد": "flake8_annotations.ast_walker.Function.is_fully_annotated",
    "فلاك_8_انوتاتيونس_است_والكير_فونكتيون_يملك_مزخرف": "flake8_annotations.ast_walker.Function.has_decorator",
    "فلاك_8_انوتاتيونس_تشيكير_كلاسيفي_خطأ": "flake8_annotations.checker.classify_error",
    "فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير": "flake8_annotations.checker.TypeHintChecker",
    "فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير_أضف_خيارات": "flake8_annotations.checker.TypeHintChecker.add_options",
    "فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير_بارس_خيارات": "flake8_annotations.checker.TypeHintChecker.parse_options",
    "فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير_شغّل": "flake8_annotations.checker.TypeHintChecker.run",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان01": "flake8_annotations.error_codes.ANN001",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان01_إلى_فلاك_8": "flake8_annotations.error_codes.ANN001.to_flake8",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان02": "flake8_annotations.error_codes.ANN002",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان02_إلى_فلاك_8": "flake8_annotations.error_codes.ANN002.to_flake8",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان03": "flake8_annotations.error_codes.ANN003",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان03_إلى_فلاك_8": "flake8_annotations.error_codes.ANN003.to_flake8",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان101": "flake8_annotations.error_codes.ANN101",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان102": "flake8_annotations.error_codes.ANN102",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان201": "flake8_annotations.error_codes.ANN201",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان202": "flake8_annotations.error_codes.ANN202",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان203": "flake8_annotations.error_codes.ANN203",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان204": "flake8_annotations.error_codes.ANN204",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان205": "flake8_annotations.error_codes.ANN205",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان206": "flake8_annotations.error_codes.ANN206",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان401": "flake8_annotations.error_codes.ANN401",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_ان402": "flake8_annotations.error_codes.ANN402",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ": "flake8_annotations.error_codes.Error",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ_إلى_فلاك_8": "flake8_annotations.error_codes.Error.to_flake8",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ_فروم_ارجومينت": "flake8_annotations.error_codes.Error.from_argument",
    "فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ_فروم_فونكتيون": "flake8_annotations.error_codes.Error.from_function",
    "فلاك_8_انوتاتيونس_ينومس_انوتاتيون_نوع": "flake8_annotations.enums.AnnotationType",
    "فلاك_8_انوتاتيونس_ينومس_فونكتيون_نوع": "flake8_annotations.enums.FunctionType",
    "فلاك_8_انوتاتيونس_ينومس_كلاس_مزخرف_نوع": "flake8_annotations.enums.ClassDecoratorType",
}

FLAKE8_ANNOTATIONS_CONSTS = {
}

IMPORT_MODULES = ['flake8_annotations', 'flake8_annotations.ast_walker', 'flake8_annotations.checker', 'flake8_annotations.enums', 'flake8_annotations.error_codes']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_annotations)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_ANNOTATIONS_HELP = [
    "# flake8_annotations - مكتبة flake8_annotations للغة APL",
]

_FLAKE8_ANNOTATIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_annotations_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_ANNOTATIONS_CONSTS:
        return FLAKE8_ANNOTATIONS_CONSTS[word]
    if word in FLAKE8_ANNOTATIONS_FUNCS:
        return FLAKE8_ANNOTATIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_ANNOTATIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_ANNOTATIONS_TOKEN.sub(_flake8_annotations_replace, text)
