"""مولّد تلقائياً — مكتبة pytest_regressions لـ APL.

مكتبة pytest_regressions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_regressions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_REGRESSIONS_FUNCS = {
    "بيتيست_ريجريسيونس_أضف_كوستوم_يامل_ريبريسينتير": "pytest_regressions.add_custom_yaml_representer",
    "بيتيست_ريجريسيونس_بلوجين_بيتيست_ادوبتيون": "pytest_regressions.plugin.pytest_addoption",
    "بيتيست_ريجريسيونس_بيانات_ريجريسيون_بيانات_ريجريسيون_فيكستور": "pytest_regressions.data_regression.DataRegressionFixture",
    "بيتيست_ريجريسيونس_بيانات_ريجريسيون_بيانات_ريجريسيون_فيكستور_تشيك": "pytest_regressions.data_regression.DataRegressionFixture.Check",
    "بيتيست_ريجريسيونس_بيانات_ريجريسيون_بيانات_ريجريسيون_فيكستور_تشيك_2": "pytest_regressions.data_regression.DataRegressionFixture.check",
    "بيتيست_ريجريسيونس_بيانات_ريجريسيون_ريجريسيون_يامل_دومبير": "pytest_regressions.data_regression.RegressionYamlDumper",
    "بيتيست_ريجريسيونس_بيانات_ريجريسيون_ريجريسيون_يامل_دومبير_أضف_كوستوم_يامل_ريبريسينتير": "pytest_regressions.data_regression.RegressionYamlDumper.add_custom_yaml_representer",
    "بيتيست_ريجريسيونس_بيانات_ريجريسيون_ريجريسيون_يامل_دومبير_يجنور_الياسيس": "pytest_regressions.data_regression.RegressionYamlDumper.ignore_aliases",
    "بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور": "pytest_regressions.dataframe_regression.DataFrameRegressionFixture",
    "بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_تشيك": "pytest_regressions.dataframe_regression.DataFrameRegressionFixture.check",
    "بيتيست_ريجريسيونس_كومون_بيرفورم_ريجريسيون_تشيك": "pytest_regressions.common.perform_regression_check",
    "بيتيست_ريجريسيونس_كومون_تشيك_نص_فيليس": "pytest_regressions.common.check_text_files",
    "بيتيست_ريجريسيونس_كومون_راوند_ديجيتس_ين_بيانات": "pytest_regressions.common.round_digits_in_data",
    "بيتيست_ريجريسيونس_كومون_ريسولف_تشيك_باثس": "pytest_regressions.common.resolve_check_paths",
    "بيتيست_ريجريسيونس_كومون_يمبورت_خطأ_ميساج": "pytest_regressions.common.import_error_message",
    "بيتيست_ريجريسيونس_ملف_ريجريسيون_ملف_ريجريسيون_فيكستور": "pytest_regressions.file_regression.FileRegressionFixture",
    "بيتيست_ريجريسيونس_ملف_ريجريسيون_ملف_ريجريسيون_فيكستور_تشيك": "pytest_regressions.file_regression.FileRegressionFixture.Check",
    "بيتيست_ريجريسيونس_ملف_ريجريسيون_ملف_ريجريسيون_فيكستور_تشيك_2": "pytest_regressions.file_regression.FileRegressionFixture.check",
    "بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور": "pytest_regressions.ndarrays_regression.NDArraysRegressionFixture",
    "بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور_تشيك": "pytest_regressions.ndarrays_regression.NDArraysRegressionFixture.check",
    "بيتيست_ريجريسيونس_نوم_ريجريسيون_نوميريك_ريجريسيون_فيكستور": "pytest_regressions.num_regression.NumericRegressionFixture",
    "بيتيست_ريجريسيونس_نوم_ريجريسيون_نوميريك_ريجريسيون_فيكستور_تشيك": "pytest_regressions.num_regression.NumericRegressionFixture.check",
    "بيتيست_ريجريسيونس_يماج_ريجريسيون_يماج_ريجريسيون_فيكستور": "pytest_regressions.image_regression.ImageRegressionFixture",
    "بيتيست_ريجريسيونس_يماج_ريجريسيون_يماج_ريجريسيون_فيكستور_تشيك": "pytest_regressions.image_regression.ImageRegressionFixture.check",
}

PYTEST_REGRESSIONS_CONSTS = {
    "بيتيست_ريجريسيونس_بلوجين_TYPE_تشيكينج": "pytest_regressions.plugin.TYPE_CHECKING",
    "بيتيست_ريجريسيونس_بيانات_ريجريسيون_TYPE_تشيكينج": "pytest_regressions.data_regression.TYPE_CHECKING",
    "بيتيست_ريجريسيونس_داتافرام_ريجريسيون_TYPE_تشيكينج": "pytest_regressions.dataframe_regression.TYPE_CHECKING",
    "بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_ديسبلي_MAX_كولومنس": "pytest_regressions.dataframe_regression.DataFrameRegressionFixture.DISPLAY_MAX_COLUMNS",
    "بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_ديسبلي_WIDTH": "pytest_regressions.dataframe_regression.DataFrameRegressionFixture.DISPLAY_WIDTH",
    "بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_ديسبلي_بريسيسيون": "pytest_regressions.dataframe_regression.DataFrameRegressionFixture.DISPLAY_PRECISION",
    "بيتيست_ريجريسيونس_كومون_TYPE_تشيكينج": "pytest_regressions.common.TYPE_CHECKING",
    "بيتيست_ريجريسيونس_ملف_ريجريسيون_TYPE_تشيكينج": "pytest_regressions.file_regression.TYPE_CHECKING",
    "بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور_ثريشولد": "pytest_regressions.ndarrays_regression.NDArraysRegressionFixture.THRESHOLD",
    "بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور_روفورمات": "pytest_regressions.ndarrays_regression.NDArraysRegressionFixture.ROWFORMAT",
    "بيتيست_ريجريسيونس_نداريس_ريجريسيون_TYPE_تشيكينج": "pytest_regressions.ndarrays_regression.TYPE_CHECKING",
    "بيتيست_ريجريسيونس_يماج_ريجريسيون_TYPE_تشيكينج": "pytest_regressions.image_regression.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_regressions', 'pytest_regressions.common', 'pytest_regressions.data_regression', 'pytest_regressions.dataframe_regression', 'pytest_regressions.file_regression', 'pytest_regressions.image_regression', 'pytest_regressions.ndarrays_regression', 'pytest_regressions.num_regression', 'pytest_regressions.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_regressions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_REGRESSIONS_HELP = [
    "# pytest_regressions - مكتبة pytest_regressions للغة APL",
]

_PYTEST_REGRESSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_regressions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_REGRESSIONS_CONSTS:
        return PYTEST_REGRESSIONS_CONSTS[word]
    if word in PYTEST_REGRESSIONS_FUNCS:
        return PYTEST_REGRESSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_REGRESSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_REGRESSIONS_TOKEN.sub(_pytest_regressions_replace, text)
