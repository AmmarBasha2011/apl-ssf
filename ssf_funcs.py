"""مولّد تلقائياً — مكتبة ssf لـ APL.

مكتبة ssf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ssf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SSF_FUNCS = {
    "سف_سف_SSF": "ssf.ssf.SSF",
    "سف_سف_SSF_إلى_بريسيسيون": "ssf.ssf.SSF.toPrecision",
    "سف_سف_SSF_إلى_نص": "ssf.ssf.SSF.to_str",
    "سف_سف_SSF_اوتوكوريكت_فورمات": "ssf.ssf.SSF.autocorrect_format",
    "سف_سف_SSF_جلب_تابل": "ssf.ssf.SSF.get_table",
    "سف_سف_SSF_جلب_تيميزون_وفسيت": "ssf.ssf.SSF.getTimezoneOffset",
    "سف_سف_SSF_جلب_شهر_ناميس": "ssf.ssf.SSF.get_month_names",
    "سف_سف_SSF_جلب_فورمات": "ssf.ssf.SSF.get_format",
    "سف_سف_SSF_جلب_وقت": "ssf.ssf.SSF.getTime",
    "سف_سف_SSF_جلب_يوم_ناميس": "ssf.ssf.SSF.get_day_names",
    "سف_سف_SSF_حمّل": "ssf.ssf.SSF.load",
    "سف_سف_SSF_حمّل_تابل": "ssf.ssf.SSF.load_table",
    "سف_سف_SSF_حمّل_ينتري": "ssf.ssf.SSF.load_entry",
    "سف_سف_SSF_راوند": "ssf.ssf.SSF.round",
    "سف_سف_SSF_راوند_إلى_بريسيسيون": "ssf.ssf.SSF.round_to_precision",
    "سف_سف_SSF_ضبط_شهر_ناميس": "ssf.ssf.SSF.set_month_names",
    "سف_سف_SSF_ضبط_يوم_ناميس": "ssf.ssf.SSF.set_day_names",
    "سف_سف_SSF_فمت_هل_تاريخ": "ssf.ssf.SSF.fmt_is_date",
    "سف_سف_SSF_فورمات": "ssf.ssf.SSF.format",
    "سف_سف_SSF_كاليندار": "ssf.ssf.SSF_CALENDAR",
    "سف_سف_SSF_كاليندار_إلى_افتراضي": "ssf.ssf.SSF_CALENDAR.to_default",
    "سف_سف_SSF_كاليندار_إلى_تشينيس_لونار": "ssf.ssf.SSF_CALENDAR.to_chinese_lunar",
    "سف_سف_SSF_كاليندار_إلى_تيوان": "ssf.ssf.SSF_CALENDAR.to_taiwan",
    "سف_سف_SSF_كاليندار_إلى_ثي_بودهيست": "ssf.ssf.SSF_CALENDAR.to_thai_buddhist",
    "سف_سف_SSF_كاليندار_إلى_جابانيس": "ssf.ssf.SSF_CALENDAR.to_japanese",
    "سف_سف_SSF_كاليندار_إلى_جيويش": "ssf.ssf.SSF_CALENDAR.to_jewish",
    "سف_سف_SSF_كاليندار_إلى_كورين": "ssf.ssf.SSF_CALENDAR.to_korean",
    "سف_سف_SSF_كاليندار_إلى_لوكال": "ssf.ssf.SSF_CALENDAR.to_local",
    "سف_سف_SSF_كاليندار_إلى_لونار_كس_0_ي": "ssf.ssf.SSF_CALENDAR.to_lunar_x0e",
    "سف_سف_SSF_كاليندار_إلى_لونار_كس_11": "ssf.ssf.SSF_CALENDAR.to_lunar_x11",
    "سف_سف_SSF_كاليندار_إلى_لونار_كس_12": "ssf.ssf.SSF_CALENDAR.to_lunar_x12",
    "سف_سف_SSF_كاليندار_إلى_هيجري": "ssf.ssf.SSF_CALENDAR.to_hijri",
    "سف_سف_SSF_كاليندار_إلى_وم_ال_كورا": "ssf.ssf.SSF_CALENDAR.to_um_al_qura",
    "سف_سف_SSF_كاليندار_شهر_ناميس": "ssf.ssf.SSF_CALENDAR.month_names",
    "سف_سف_SSF_كاليندار_فيكسوب_سبيسيال": "ssf.ssf.SSF_CALENDAR.fixup_special",
    "سف_سف_SSF_كاليندار_يوم_ناميس": "ssf.ssf.SSF_CALENDAR.day_names",
    "سف_سف_SSF_لغة": "ssf.ssf.SSF_LOCALE",
    "سف_سف_SSF_لغة_بريفيكس": "ssf.ssf.SSF.locale_prefix",
    "سف_سف_SSF_لغة_كوميفي": "ssf.ssf.SSF_LOCALE.commaify",
    "سف_سف_SSF_لغة_نورماليز_لغة": "ssf.ssf.SSF_LOCALE.normalize_locale",
    "سف_سف_SSF_هل_تاريخ": "ssf.ssf.SSF.is_date",
    "سف_سف_SSF_هل_نص_فمت": "ssf.ssf.SSF.is_text_fmt",
    "سف_سف_كاليندار_SSF_كاليندار": "ssf.ssf_calendar.SSF_CALENDAR",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_تيوان": "ssf.ssf_calendar.SSF_CALENDAR.to_taiwan",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_ثي": "ssf.ssf_calendar.SSF_CALENDAR.to_thai",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_جابانيس": "ssf.ssf_calendar.SSF_CALENDAR.to_japanese",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_جيويش": "ssf.ssf_calendar.SSF_CALENDAR.to_jewish",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_كورين": "ssf.ssf_calendar.SSF_CALENDAR.to_korean",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_لونار_كس_0_ي": "ssf.ssf_calendar.SSF_CALENDAR.to_lunar_x0e",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_لونار_كس_11": "ssf.ssf_calendar.SSF_CALENDAR.to_lunar_x11",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_لونار_كس_12": "ssf.ssf_calendar.SSF_CALENDAR.to_lunar_x12",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_لونار_كس_13": "ssf.ssf_calendar.SSF_CALENDAR.to_lunar_x13",
    "سف_سف_كاليندار_SSF_كاليندار_إلى_هيجري": "ssf.ssf_calendar.SSF_CALENDAR.to_hijri",
    "سف_سف_كاليندار_SSF_كاليندار_شهر_ناميس": "ssf.ssf_calendar.SSF_CALENDAR.month_names",
    "سف_سف_كاليندار_SSF_كاليندار_يوم_ناميس": "ssf.ssf_calendar.SSF_CALENDAR.day_names",
}

SSF_CONSTS = {
    "سف_سف_SSF_كاليندار_HIJRI": "ssf.ssf.SSF_CALENDAR.HIJRI",
    "سف_سف_SSF_كاليندار_THAI_بودهيست": "ssf.ssf.SSF_CALENDAR.THAI_BUDDHIST",
    "سف_سف_SSF_كاليندار_UM_AL_QURA": "ssf.ssf.SSF_CALENDAR.UM_AL_QURA",
    "سف_سف_SSF_كاليندار_تشينيس_LUNAR": "ssf.ssf.SSF_CALENDAR.CHINESE_LUNAR",
    "سف_سف_SSF_كاليندار_تيوان": "ssf.ssf.SSF_CALENDAR.TAIWAN",
    "سف_سف_SSF_كاليندار_جابانيس": "ssf.ssf.SSF_CALENDAR.JAPANESE",
    "سف_سف_SSF_كاليندار_جريجوريان_LOCAL": "ssf.ssf.SSF_CALENDAR.GREGORIAN_LOCAL",
    "سف_سف_SSF_كاليندار_جريجوريان_US": "ssf.ssf.SSF_CALENDAR.GREGORIAN_US",
    "سف_سف_SSF_كاليندار_جريجوريان_ارابيك": "ssf.ssf.SSF_CALENDAR.GREGORIAN_ARABIC",
    "سف_سف_SSF_كاليندار_جريجوريان_ترانسليتيراتيد_فرينتش": "ssf.ssf.SSF_CALENDAR.GREGORIAN_TRANSLITERATED_FRENCH",
    "سف_سف_SSF_كاليندار_جريجوريان_ترانسليتيراتيد_ينجليش": "ssf.ssf.SSF_CALENDAR.GREGORIAN_TRANSLITERATED_ENGLISH",
    "سف_سف_SSF_كاليندار_جريجوريان_ميدل_يستيرن_فرينتش": "ssf.ssf.SSF_CALENDAR.GREGORIAN_MIDDLE_EASTERN_FRENCH",
    "سف_سف_SSF_كاليندار_جيويش": "ssf.ssf.SSF_CALENDAR.JEWISH",
    "سف_سف_SSF_كاليندار_سيستيم_افتراضي": "ssf.ssf.SSF_CALENDAR.SYSTEM_DEFAULT",
    "سف_سف_SSF_كاليندار_كورين": "ssf.ssf.SSF_CALENDAR.KOREAN",
    "سف_سف_SSF_لغة_MAX_AMPM": "ssf.ssf.SSF_LOCALE.MAX_AMPM",
    "سف_سف_SSF_لغة_جانين": "ssf.ssf.SSF_LOCALE.GANNEN",
    "سف_سف_كاليندار_SSF_كاليندار_HIJRI": "ssf.ssf_calendar.SSF_CALENDAR.HIJRI",
    "سف_سف_كاليندار_SSF_كاليندار_THAI": "ssf.ssf_calendar.SSF_CALENDAR.THAI",
    "سف_سف_كاليندار_SSF_كاليندار_افتراضي": "ssf.ssf_calendar.SSF_CALENDAR.DEFAULT",
    "سف_سف_كاليندار_SSF_كاليندار_تيوان": "ssf.ssf_calendar.SSF_CALENDAR.TAIWAN",
    "سف_سف_كاليندار_SSF_كاليندار_جابانيس": "ssf.ssf_calendar.SSF_CALENDAR.JAPANESE",
    "سف_سف_كاليندار_SSF_كاليندار_جريجوريان_LOCAL": "ssf.ssf_calendar.SSF_CALENDAR.GREGORIAN_LOCAL",
    "سف_سف_كاليندار_SSF_كاليندار_جريجوريان_US": "ssf.ssf_calendar.SSF_CALENDAR.GREGORIAN_US",
    "سف_سف_كاليندار_SSF_كاليندار_جريجوريان_ارابيك": "ssf.ssf_calendar.SSF_CALENDAR.GREGORIAN_ARABIC",
    "سف_سف_كاليندار_SSF_كاليندار_جريجوريان_ترانسليتيراتيد_فرينتش": "ssf.ssf_calendar.SSF_CALENDAR.GREGORIAN_TRANSLITERATED_FRENCH",
    "سف_سف_كاليندار_SSF_كاليندار_جريجوريان_ترانسليتيراتيد_ينجليش": "ssf.ssf_calendar.SSF_CALENDAR.GREGORIAN_TRANSLITERATED_ENGLISH",
    "سف_سف_كاليندار_SSF_كاليندار_جريجوريان_ميدل_يستيرن_فرينتش": "ssf.ssf_calendar.SSF_CALENDAR.GREGORIAN_MIDDLE_EASTERN_FRENCH",
    "سف_سف_كاليندار_SSF_كاليندار_جيويش": "ssf.ssf_calendar.SSF_CALENDAR.JEWISH",
    "سف_سف_كاليندار_SSF_كاليندار_كورين": "ssf.ssf_calendar.SSF_CALENDAR.KOREAN",
}

IMPORT_MODULES = ['ssf', 'ssf.ssf', 'ssf.ssf_calendar']
IMPORT_CHECK = r"(?<![\w.])(?:ssf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SSF_HELP = [
    "# ssf - مكتبة ssf للغة APL",
]

_SSF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ssf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SSF_CONSTS:
        return SSF_CONSTS[word]
    if word in SSF_FUNCS:
        return SSF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SSF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SSF_TOKEN.sub(_ssf_replace, text)
