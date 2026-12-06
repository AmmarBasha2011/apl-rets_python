"""مولّد تلقائياً — مكتبة rets_python لـ APL.

مكتبة rets للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rets، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RETS_PYTHON_FUNCS = {
    "ريتس_كلينت_ديكودير_ريكورد_ديكودير": "rets.client.decoder.RecordDecoder",
    "ريتس_كلينت_ديكودير_ريكورد_ديكودير_ديكود": "rets.client.decoder.RecordDecoder.decode",
    "ريتس_كلينت_ريساورك_ريساورك": "rets.client.resource.Resource",
    "ريتس_كلينت_ريساورك_ريساورك_جلب_كلاس": "rets.client.resource.Resource.get_class",
    "ريتس_كلينت_ريساورك_ريساورك_جلب_وبجيكت_نوع": "rets.client.resource.Resource.get_object_type",
    "ريتس_كلينت_ريساورك_كلاس_ريساورك_كلاس": "rets.client.resource_class.ResourceClass",
    "ريتس_كلينت_ريساورك_كلاس_ريساورك_كلاس_سيرتش": "rets.client.resource_class.ResourceClass.search",
    "ريتس_كلينت_ريكورد_ريكورد": "rets.client.record.Record",
    "ريتس_كلينت_كلينت_ريتس_كلينت": "rets.client.client.RetsClient",
    "ريتس_كلينت_كلينت_ريتس_كلينت_جلب_ريساورك": "rets.client.client.RetsClient.get_resource",
    "ريتس_كلينت_وبجيكت_نوع_وبجيكت_نوع": "rets.client.object_type.ObjectType",
    "ريتس_كلينت_وبجيكت_نوع_وبجيكت_نوع_جلب": "rets.client.object_type.ObjectType.get",
    "ريتس_كلينت_وتيلس_جلب_ميتاداتا_بيانات": "rets.client.utils.get_metadata_data",
    "ريتس_هتب_بارسيرس_بارس_بارس_سيرتش": "rets.http.parsers.parse.parse_search",
    "ريتس_هتب_بارسيرس_بارس_بارس_سيستيم": "rets.http.parsers.parse.parse_system",
    "ريتس_هتب_بارسيرس_بارس_بارس_كابابيليتي_ورلس": "rets.http.parsers.parse.parse_capability_urls",
    "ريتس_هتب_بارسيرس_بارس_بارس_كسمل": "rets.http.parsers.parse.parse_xml",
    "ريتس_هتب_بارسيرس_بارس_بارس_ميتاداتا": "rets.http.parsers.parse.parse_metadata",
    "ريتس_هتب_بيانات_سيرتش_نتيجة": "rets.http.data.SearchResult",
    "ريتس_هتب_بيانات_سيستيم_ميتاداتا": "rets.http.data.SystemMetadata",
    "ريتس_هتب_بيانات_ميتاداتا": "rets.http.data.Metadata",
    "ريتس_هتب_بيانات_وبجيكت": "rets.http.data.Object",
    "ريتس_هتب_كلينت_ريتس_هتب_كلينت": "rets.http.client.RetsHttpClient",
    "ريتس_هتب_كلينت_ريتس_هتب_كلينت_جلب_سيستيم_ميتاداتا": "rets.http.client.RetsHttpClient.get_system_metadata",
    "ريتس_هتب_كلينت_ريتس_هتب_كلينت_جلب_ميتاداتا": "rets.http.client.RetsHttpClient.get_metadata",
    "ريتس_هتب_كلينت_ريتس_هتب_كلينت_جلب_وبجيكت": "rets.http.client.RetsHttpClient.get_object",
    "ريتس_هتب_كلينت_ريتس_هتب_كلينت_سيرتش": "rets.http.client.RetsHttpClient.search",
    "ريتس_هتب_كلينت_ريتس_هتب_كلينت_لوجاوت": "rets.http.client.RetsHttpClient.logout",
    "ريتس_هتب_كلينت_ريتس_هتب_كلينت_لوجين": "rets.http.client.RetsHttpClient.login",
    "ريتس_يرورس_ريتس_ابي_خطأ": "rets.errors.RetsApiError",
    "ريتس_يرورس_ريتس_بارس_خطأ": "rets.errors.RetsParseError",
    "ريتس_يرورس_ريتس_خطأ": "rets.errors.RetsError",
    "ريتس_يرورس_ريتس_ريسبونس_خطأ": "rets.errors.RetsResponseError",
    "ريتس_يرورس_ريتس_كلينت_خطأ": "rets.errors.RetsClientError",
}

RETS_PYTHON_CONSTS = {
    "ريتس_هتب_بارسيرس_بارس_افتراضي_ينكودينج": "rets.http.parsers.parse.DEFAULT_ENCODING",
}

IMPORT_MODULES = ['rets', 'rets.client.client', 'rets.client.decoder', 'rets.client.object_type', 'rets.client.record', 'rets.client.resource', 'rets.client.resource_class', 'rets.client.utils', 'rets.errors', 'rets.http.client', 'rets.http.data', 'rets.http.parsers.parse', 'rets.http.parsers.parse_object']
IMPORT_CHECK = r"(?<![\w.])(?:rets)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RETS_PYTHON_HELP = [
    "# rets_python - مكتبة rets للغة APL",
]

_RETS_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rets_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RETS_PYTHON_CONSTS:
        return RETS_PYTHON_CONSTS[word]
    if word in RETS_PYTHON_FUNCS:
        return RETS_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RETS_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RETS_PYTHON_TOKEN.sub(_rets_python_replace, text)
