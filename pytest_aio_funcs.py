"""مولّد تلقائياً — مكتبة pytest_aio لـ APL.

مكتبة pytest_aio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_aio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_AIO_FUNCS = {
    "بيتيست_يو_بلوجين_بيتيست_بيفونك_استدعاء": "pytest_aio.plugin.pytest_pyfunc_call",
    "بيتيست_يو_بلوجين_بيتيست_بيكوليكت_ماكيتيم": "pytest_aio.plugin.pytest_pycollect_makeitem",
    "بيتيست_يو_بلوجين_بيتيست_فيكستور_سيتوب": "pytest_aio.plugin.pytest_fixture_setup",
    "بيتيست_يو_بلوجين_يوسليب": "pytest_aio.plugin.aiosleep",
    "بيتيست_يو_بلوجين_يوكونتيكست": "pytest_aio.plugin.aiocontext",
    "بيتيست_يو_بلوجين_يوليب": "pytest_aio.plugin.aiolib",
    "بيتيست_يو_رونيرس_AIO_رونير": "pytest_aio.runners.AIORunner",
    "بيتيست_يو_رونيرس_AIO_رونير_أغلق": "pytest_aio.runners.AIORunner.close",
    "بيتيست_يو_رونيرس_AIO_رونير_شغّل": "pytest_aio.runners.AIORunner.run",
    "بيتيست_يو_رونيرس_تريو_رونير": "pytest_aio.runners.TrioRunner",
    "بيتيست_يو_رونيرس_تريو_رونير_أغلق": "pytest_aio.runners.TrioRunner.close",
    "بيتيست_يو_رونيرس_تريو_رونير_شغّل": "pytest_aio.runners.TrioRunner.run",
    "بيتيست_يو_رونيرس_تريو_رونير_شغّل_كونتيكست": "pytest_aio.runners.TrioRunner.run_context",
    "بيتيست_يو_رونيرس_جلب_رونير": "pytest_aio.runners.get_runner",
    "بيتيست_يو_رونيرس_كوريو_رونير": "pytest_aio.runners.CurioRunner",
    "بيتيست_يو_رونيرس_كوريو_رونير_أغلق": "pytest_aio.runners.CurioRunner.close",
    "بيتيست_يو_رونيرس_كوريو_رونير_شغّل": "pytest_aio.runners.CurioRunner.run",
    "بيتيست_يو_وتيلس_اسينسيو_كونتيكست_تاسك": "pytest_aio.utils.AsyncioContextTask",
    "بيتيست_يو_وتيلس_جلب_تيستفونك": "pytest_aio.utils.get_testfunc",
}

PYTEST_AIO_CONSTS = {
}

IMPORT_MODULES = ['pytest_aio', 'pytest_aio.plugin', 'pytest_aio.runners', 'pytest_aio.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_aio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_AIO_HELP = [
    "# pytest_aio - مكتبة pytest_aio للغة APL",
]

_PYTEST_AIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_aio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_AIO_CONSTS:
        return PYTEST_AIO_CONSTS[word]
    if word in PYTEST_AIO_FUNCS:
        return PYTEST_AIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_AIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_AIO_TOKEN.sub(_pytest_aio_replace, text)
