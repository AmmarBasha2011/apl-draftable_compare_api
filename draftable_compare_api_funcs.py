"""مولّد تلقائياً — مكتبة draftable_compare_api لـ APL.

مكتبة draftable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية draftable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRAFTABLE_COMPARE_API_FUNCS = {
    "درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت": "draftable.transport.rest_client.RESTClient",
    "درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت_احذف": "draftable.transport.rest_client.RESTClient.delete",
    "درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت_بوست": "draftable.transport.rest_client.RESTClient.post",
    "درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت_جلب": "draftable.transport.rest_client.RESTClient.get",
    "درافتابل_كلينت_كلينت": "draftable.client.Client",
    "درافتابل_كوماندس_در_كومبار_إنشاء_كلينت": "draftable.commands.dr_compare.create_client",
    "درافتابل_كوماندس_در_كومبار_إنشاء_كومباريسون": "draftable.commands.dr_compare.create_comparison",
    "درافتابل_كوماندس_در_كومبار_احذف_كومباريسون": "draftable.commands.dr_compare.delete_comparison",
    "درافتابل_كوماندس_در_كومبار_افتراضي_كومباريسون_ديسبلي": "draftable.commands.dr_compare.default_comparison_display",
    "درافتابل_كوماندس_در_كومبار_برينت_باسيك_ورلس": "draftable.commands.dr_compare.print_basic_urls",
    "درافتابل_كوماندس_در_كومبار_جلب_كونيكتيون_ارجس": "draftable.commands.dr_compare.get_connection_args",
    "درافتابل_كوماندس_در_كومبار_در_كومبار_مين": "draftable.commands.dr_compare.dr_compare_main",
    "درافتابل_كوماندس_در_كومبار_سيتوب_خطأ": "draftable.commands.dr_compare.SetupError",
    "درافتابل_كوماندس_در_كومبار_شو_بوبليك_ورل": "draftable.commands.dr_compare.show_public_url",
    "درافتابل_كوماندس_در_كومبار_شو_سيجنيد_ورل": "draftable.commands.dr_compare.show_signed_url",
    "درافتابل_كوماندس_در_كومبار_قائمة_كل_كومباريسونس": "draftable.commands.dr_compare.list_all_comparisons",
    "درافتابل_كوماندس_در_كومبار_قائمة_واحد_كومباريسون": "draftable.commands.dr_compare.list_one_comparison",
    "درافتابل_كوماندس_در_كومبار_ماك_وساج": "draftable.commands.dr_compare.make_usage",
    "درافتابل_كوماندس_در_كومبار_ويث_ستد_خيارات": "draftable.commands.dr_compare.with_std_options",
    "درافتابل_وتيليتيس_تيميستامب_اوار_تاريخ_ووقت_إلى_تيميستامب": "draftable.utilities.timestamp.aware_datetime_to_timestamp",
    "درافتابل_وتيليتيس_تيميستامب_بارس_تاريخ_ووقت": "draftable.utilities.timestamp.parse_datetime",
    "درافتابل_وتيليتيس_ورلس_ورل": "draftable.utilities.urls.Url",
    "درافتابل_وتيليتيس_ورلس_ورل_إلى_ألحق": "draftable.utilities.urls.Url.to_append",
    "درافتابل_يندبوينتس_فاليداتيون_فاليدات_فاليد_ونتيل": "draftable.endpoints.validation.validate_valid_until",
    "درافتابل_يندبوينتس_فاليداتيون_فاليدات_ملف": "draftable.endpoints.validation.validate_file",
    "درافتابل_يندبوينتس_فاليداتيون_فاليدات_ملف_نوع": "draftable.endpoints.validation.validate_file_type",
    "درافتابل_يندبوينتس_فاليداتيون_فاليدات_ورل": "draftable.endpoints.validation.validate_url",
    "درافتابل_يندبوينتس_فاليداتيون_فاليدات_يدينتيفير": "draftable.endpoints.validation.validate_identifier",
    "درافتابل_يندبوينتس_فاليداتيون_فاليدات_يكسبورت_كيند": "draftable.endpoints.validation.validate_export_kind",
    "درافتابل_يندبوينتس_فاليداتيون_فاليدات_ينتهي": "draftable.endpoints.validation.validate_expires",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج": "draftable.endpoints.comparisons.changes.Change",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_إلى_قاموس": "draftable.endpoints.comparisons.changes.Change.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_ديتيلس": "draftable.endpoints.comparisons.changes.ChangeDetails",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_ديتيلس_إلى_قاموس": "draftable.endpoints.comparisons.changes.ChangeDetails.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_ديتيلس_فروم_ريسبونس": "draftable.endpoints.comparisons.changes.change_details_from_response",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_سوماري": "draftable.endpoints.comparisons.changes.ChangeSummary",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_سوماري_إلى_قاموس": "draftable.endpoints.comparisons.changes.ChangeSummary.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_دوكومينت_سوماري": "draftable.endpoints.comparisons.changes.DocumentSummary",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_دوكومينت_سوماري_إلى_قاموس": "draftable.endpoints.comparisons.changes.DocumentSummary.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ديليتيون_مارك": "draftable.endpoints.comparisons.changes.DeletionMark",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ديليتيون_مارك_إلى_قاموس": "draftable.endpoints.comparisons.changes.DeletionMark.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريجيون": "draftable.endpoints.comparisons.changes.Region",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريجيون_إلى_قاموس": "draftable.endpoints.comparisons.changes.Region.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريكتانجل": "draftable.endpoints.comparisons.changes.Rectangle",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريكتانجل_إلى_قاموس": "draftable.endpoints.comparisons.changes.Rectangle.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيل": "draftable.endpoints.comparisons.changes.Style",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيل_إلى_قاموس": "draftable.endpoints.comparisons.changes.Style.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيليس_معلومات": "draftable.endpoints.comparisons.changes.StylesInfo",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيليس_معلومات_إلى_قاموس": "draftable.endpoints.comparisons.changes.StylesInfo.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_سوماري": "draftable.endpoints.comparisons.changes.Summary",
    "درافتابل_يندبوينتس_كومباريسونس_تشانجيس_سوماري_إلى_قاموس": "draftable.endpoints.comparisons.changes.Summary.to_dict",
    "درافتابل_يندبوينتس_كومباريسونس_سيجنينج_جلب_فيوير_ورل_سيجناتور": "draftable.endpoints.comparisons.signing.get_viewer_url_signature",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_URL_سيد": "draftable.endpoints.comparisons.sides.URLSide",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_بيانات_فروم_سيد": "draftable.endpoints.comparisons.sides.data_from_side",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_جويس_ملف_نوع_فروم_مسار": "draftable.endpoints.comparisons.sides.guess_file_type_from_path",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_جويس_ملف_نوع_فروم_ورل": "draftable.endpoints.comparisons.sides.guess_file_type_from_url",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد": "draftable.endpoints.comparisons.sides.Side",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد_فروم_ملف": "draftable.endpoints.comparisons.sides.side_from_file",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد_فروم_ملف_مسار": "draftable.endpoints.comparisons.sides.side_from_file_path",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد_فروم_ورل": "draftable.endpoints.comparisons.sides.side_from_url",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_ماك_سيد": "draftable.endpoints.comparisons.sides.make_side",
    "درافتابل_يندبوينتس_كومباريسونس_سيديس_ملف_سيد": "draftable.endpoints.comparisons.sides.FileSide",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسون_كومباريسون": "draftable.endpoints.comparisons.comparison.Comparison",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسون_كومباريسون_سيد": "draftable.endpoints.comparisons.comparison.ComparisonSide",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسون_كومباريسون_فروم_ريسبونس": "draftable.endpoints.comparisons.comparison.comparison_from_response",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_إنشاء": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.create",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_احذف": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.delete",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_بوبليك_فيوير_ورل": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.public_viewer_url",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_تشانج_ديتيلس": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.change_details",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_جلب": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.get",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_سيجنيد_فيوير_ورل": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.signed_viewer_url",
    "درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_كل": "draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.all",
    "درافتابل_يندبوينتس_كومباريسونس_يدينتيفير_جينيرات_يدينتيفير": "draftable.endpoints.comparisons.identifier.generate_identifier",
    "درافتابل_يندبوينتس_يكسبورتس_يكسبورت_يكسبورت": "draftable.endpoints.exports.export.Export",
    "درافتابل_يندبوينتس_يكسبورتس_يكسبورت_يكسبورت_فروم_ريسبونس": "draftable.endpoints.exports.export.export_from_response",
    "درافتابل_يندبوينتس_يكسبورتس_يكسبورتس_يكسبورتس_يندبوينت": "draftable.endpoints.exports.exports.ExportsEndpoint",
    "درافتابل_يندبوينتس_يكسبورتس_يكسبورتس_يكسبورتس_يندبوينت_إنشاء": "draftable.endpoints.exports.exports.ExportsEndpoint.create",
    "درافتابل_يندبوينتس_يكسبورتس_يكسبورتس_يكسبورتس_يندبوينت_جلب": "draftable.endpoints.exports.exports.ExportsEndpoint.get",
    "درافتابل_يندبوينتس_يكسيبتيونس_باد_ريكويست": "draftable.endpoints.exceptions.BadRequest",
    "درافتابل_يندبوينتس_يكسيبتيونس_ريس_فور": "draftable.endpoints.exceptions.raise_for",
    "درافتابل_يندبوينتس_يكسيبتيونس_نوت_فاوند": "draftable.endpoints.exceptions.NotFound",
    "درافتابل_يندبوينتس_يكسيبتيونس_هاندل_ريكويست_استثناء": "draftable.endpoints.exceptions.handle_request_exception",
    "درافتابل_يندبوينتس_يكسيبتيونس_يندبوينت_استثناء": "draftable.endpoints.exceptions.EndpointException",
    "درافتابل_يندبوينتس_يكسيبتيونس_ينفاليد_ارجومينت": "draftable.endpoints.exceptions.InvalidArgument",
    "درافتابل_يندبوينتس_يكسيبتيونس_ينفاليد_مسار": "draftable.endpoints.exceptions.InvalidPath",
}

DRAFTABLE_COMPARE_API_CONSTS = {
    "درافتابل_برودوكتيون_CLOUD_BASE_URL": "draftable.PRODUCTION_CLOUD_BASE_URL",
    "درافتابل_كلينت_برودوكتيون_CLOUD_BASE_URL": "draftable.client.PRODUCTION_CLOUD_BASE_URL",
    "درافتابل_كوماندس_در_كومبار_USAGE_تيمبلات": "draftable.commands.dr_compare.USAGE_TEMPLATE",
    "درافتابل_كوماندس_در_كومبار_ديسكريبتيون": "draftable.commands.dr_compare.DESCRIPTION",
}

IMPORT_MODULES = ['draftable', 'draftable.client', 'draftable.commands.dr_compare', 'draftable.endpoints.comparisons.changes', 'draftable.endpoints.comparisons.comparison', 'draftable.endpoints.comparisons.comparisons', 'draftable.endpoints.comparisons.identifier', 'draftable.endpoints.comparisons.sides', 'draftable.endpoints.comparisons.signing', 'draftable.endpoints.exceptions', 'draftable.endpoints.exports.export', 'draftable.endpoints.exports.exports', 'draftable.endpoints.validation', 'draftable.transport.rest_client', 'draftable.utilities.timestamp', 'draftable.utilities.urls']
IMPORT_CHECK = r"(?<![\w.])(?:draftable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRAFTABLE_COMPARE_API_HELP = [
    "# draftable_compare_api - مكتبة draftable للغة APL",
]

_DRAFTABLE_COMPARE_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _draftable_compare_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRAFTABLE_COMPARE_API_CONSTS:
        return DRAFTABLE_COMPARE_API_CONSTS[word]
    if word in DRAFTABLE_COMPARE_API_FUNCS:
        return DRAFTABLE_COMPARE_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRAFTABLE_COMPARE_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRAFTABLE_COMPARE_API_TOKEN.sub(_draftable_compare_api_replace, text)
