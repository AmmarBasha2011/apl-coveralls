"""مولّد تلقائياً — مكتبة coveralls لـ APL.

مكتبة coveralls للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coveralls، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COVERALLS_FUNCS = {
    "كوفيرالس_ابي_كوفيرالس": "coveralls.api.Coveralls",
    "كوفيرالس_ابي_كوفيرالس_إنشاء_بيانات": "coveralls.api.Coveralls.create_data",
    "كوفيرالس_ابي_كوفيرالس_إنشاء_ريبورت": "coveralls.api.Coveralls.create_report",
    "كوفيرالس_ابي_كوفيرالس_باراليل_فينيش": "coveralls.api.Coveralls.parallel_finish",
    "كوفيرالس_ابي_كوفيرالس_جلب_كوفيراج": "coveralls.api.Coveralls.get_coverage",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد": "coveralls.api.Coveralls.load_config",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ابفيور": "coveralls.api.Coveralls.load_config_from_appveyor",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_بويلدكيت": "coveralls.api.Coveralls.load_config_from_buildkite",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ترافيس": "coveralls.api.Coveralls.load_config_from_travis",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_جيثوب": "coveralls.api.Coveralls.load_config_from_github",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_جينكينس": "coveralls.api.Coveralls.load_config_from_jenkins",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_جينيريك_سي_ينفيرونمينت": "coveralls.api.Coveralls.load_config_from_generic_ci_environment",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_سي_ينفيرونمينت": "coveralls.api.Coveralls.load_config_from_ci_environment",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_سيركل": "coveralls.api.Coveralls.load_config_from_circle",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_سيمافور": "coveralls.api.Coveralls.load_config_from_semaphore",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ملف": "coveralls.api.Coveralls.load_config_from_file",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ونكنون": "coveralls.api.Coveralls.load_config_from_unknown",
    "كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ينفيرونمينت": "coveralls.api.Coveralls.load_config_from_environment",
    "كوفيرالس_ابي_كوفيرالس_ديبوج_باد_ينكودينج": "coveralls.api.Coveralls.debug_bad_encoding",
    "كوفيرالس_ابي_كوفيرالس_ساف_ريبورت": "coveralls.api.Coveralls.save_report",
    "كوفيرالس_ابي_كوفيرالس_سوبميت_ريبورت": "coveralls.api.Coveralls.submit_report",
    "كوفيرالس_ابي_كوفيرالس_ميرج": "coveralls.api.Coveralls.merge",
    "كوفيرالس_ابي_كوفيرالس_وير": "coveralls.api.Coveralls.wear",
    "كوفيرالس_ابي_كوفيرالس_ينسور_توكين": "coveralls.api.Coveralls.ensure_token",
    "كوفيرالس_استثناء_كوفيرالس_استثناء": "coveralls.exception.CoverallsException",
    "كوفيرالس_جيت_جيت_برانتش": "coveralls.git.git_branch",
    "كوفيرالس_جيت_جيت_معلومات": "coveralls.git.git_info",
    "كوفيرالس_جيت_جيتلوج": "coveralls.git.gitlog",
    "كوفيرالس_جيت_شغّل_كوماند": "coveralls.git.run_command",
    "كوفيرالس_ريبورتير_كوفيرال_ريبورتير": "coveralls.reporter.CoverallReporter",
    "كوفيرالس_ريبورتير_كوفيرال_ريبورتير_بارس_ملف": "coveralls.reporter.CoverallReporter.parse_file",
    "كوفيرالس_ريبورتير_كوفيرال_ريبورتير_جلب_اركس": "coveralls.reporter.CoverallReporter.get_arcs",
    "كوفيرالس_ريبورتير_كوفيرال_ريبورتير_جلب_هيتس": "coveralls.reporter.CoverallReporter.get_hits",
    "كوفيرالس_ريبورتير_كوفيرال_ريبورتير_ريبورت": "coveralls.reporter.CoverallReporter.report",
    "كوفيرالس_ريبورتير_كوفيرال_ريبورتير_سانيتيز_دير": "coveralls.reporter.CoverallReporter.sanitize_dir",
    "كوفيرالس_كلي_ديبوج": "coveralls.cli.debug",
    "كوفيرالس_كلي_كوفيرالس": "coveralls.cli.coveralls",
    "كوفيرالس_كلي_مين": "coveralls.cli.main",
}

COVERALLS_CONSTS = {
    "كوفيرالس_كلي_APP_HELP": "coveralls.cli.APP_HELP",
    "كوفيرالس_كلي_DEBUG_HELP": "coveralls.cli.DEBUG_HELP",
}

IMPORT_MODULES = ['coveralls', 'coveralls.api', 'coveralls.cli', 'coveralls.exception', 'coveralls.git', 'coveralls.reporter']
IMPORT_CHECK = r"(?<![\w.])(?:coveralls)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COVERALLS_HELP = [
    "# coveralls - مكتبة coveralls للغة APL",
]

_COVERALLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coveralls_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COVERALLS_CONSTS:
        return COVERALLS_CONSTS[word]
    if word in COVERALLS_FUNCS:
        return COVERALLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COVERALLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COVERALLS_TOKEN.sub(_coveralls_replace, text)
