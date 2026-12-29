Last updated: 2026-12-05

# مكتبة draftable_compare_api للغة APL

مكتبة draftable للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `draftable`.

## التثبيت

```
عمار مكتبة تحميل draftable_compare_api
```

أو من داخل مشروعك:

```apl
استورد draftable
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `draftable`، فلازم تكون متسطبة:

```
pip install draftable-compare-api
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 86، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت` | `draftable.transport.rest_client.RESTClient` | دالة |
| `درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت_احذف` | `draftable.transport.rest_client.RESTClient.delete` | دالة |
| `درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت_بوست` | `draftable.transport.rest_client.RESTClient.post` | دالة |
| `درافتابل_ترانسبورت_ريست_كلينت_REST_كلينت_جلب` | `draftable.transport.rest_client.RESTClient.get` | دالة |
| `درافتابل_كلينت_كلينت` | `draftable.client.Client` | دالة |
| `درافتابل_كوماندس_در_كومبار_إنشاء_كلينت` | `draftable.commands.dr_compare.create_client` | دالة |
| `درافتابل_كوماندس_در_كومبار_إنشاء_كومباريسون` | `draftable.commands.dr_compare.create_comparison` | دالة |
| `درافتابل_كوماندس_در_كومبار_احذف_كومباريسون` | `draftable.commands.dr_compare.delete_comparison` | دالة |
| `درافتابل_كوماندس_در_كومبار_افتراضي_كومباريسون_ديسبلي` | `draftable.commands.dr_compare.default_comparison_display` | دالة |
| `درافتابل_كوماندس_در_كومبار_برينت_باسيك_ورلس` | `draftable.commands.dr_compare.print_basic_urls` | دالة |
| `درافتابل_كوماندس_در_كومبار_جلب_كونيكتيون_ارجس` | `draftable.commands.dr_compare.get_connection_args` | دالة |
| `درافتابل_كوماندس_در_كومبار_در_كومبار_مين` | `draftable.commands.dr_compare.dr_compare_main` | دالة |
| `درافتابل_كوماندس_در_كومبار_سيتوب_خطأ` | `draftable.commands.dr_compare.SetupError` | دالة |
| `درافتابل_كوماندس_در_كومبار_شو_بوبليك_ورل` | `draftable.commands.dr_compare.show_public_url` | دالة |
| `درافتابل_كوماندس_در_كومبار_شو_سيجنيد_ورل` | `draftable.commands.dr_compare.show_signed_url` | دالة |
| `درافتابل_كوماندس_در_كومبار_قائمة_كل_كومباريسونس` | `draftable.commands.dr_compare.list_all_comparisons` | دالة |
| `درافتابل_كوماندس_در_كومبار_قائمة_واحد_كومباريسون` | `draftable.commands.dr_compare.list_one_comparison` | دالة |
| `درافتابل_كوماندس_در_كومبار_ماك_وساج` | `draftable.commands.dr_compare.make_usage` | دالة |
| `درافتابل_كوماندس_در_كومبار_ويث_ستد_خيارات` | `draftable.commands.dr_compare.with_std_options` | دالة |
| `درافتابل_وتيليتيس_تيميستامب_اوار_تاريخ_ووقت_إلى_تيميستامب` | `draftable.utilities.timestamp.aware_datetime_to_timestamp` | دالة |
| `درافتابل_وتيليتيس_تيميستامب_بارس_تاريخ_ووقت` | `draftable.utilities.timestamp.parse_datetime` | دالة |
| `درافتابل_وتيليتيس_ورلس_ورل` | `draftable.utilities.urls.Url` | دالة |
| `درافتابل_وتيليتيس_ورلس_ورل_إلى_ألحق` | `draftable.utilities.urls.Url.to_append` | دالة |
| `درافتابل_يندبوينتس_فاليداتيون_فاليدات_فاليد_ونتيل` | `draftable.endpoints.validation.validate_valid_until` | دالة |
| `درافتابل_يندبوينتس_فاليداتيون_فاليدات_ملف` | `draftable.endpoints.validation.validate_file` | دالة |
| `درافتابل_يندبوينتس_فاليداتيون_فاليدات_ملف_نوع` | `draftable.endpoints.validation.validate_file_type` | دالة |
| `درافتابل_يندبوينتس_فاليداتيون_فاليدات_ورل` | `draftable.endpoints.validation.validate_url` | دالة |
| `درافتابل_يندبوينتس_فاليداتيون_فاليدات_يدينتيفير` | `draftable.endpoints.validation.validate_identifier` | دالة |
| `درافتابل_يندبوينتس_فاليداتيون_فاليدات_يكسبورت_كيند` | `draftable.endpoints.validation.validate_export_kind` | دالة |
| `درافتابل_يندبوينتس_فاليداتيون_فاليدات_ينتهي` | `draftable.endpoints.validation.validate_expires` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج` | `draftable.endpoints.comparisons.changes.Change` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_إلى_قاموس` | `draftable.endpoints.comparisons.changes.Change.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_ديتيلس` | `draftable.endpoints.comparisons.changes.ChangeDetails` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_ديتيلس_إلى_قاموس` | `draftable.endpoints.comparisons.changes.ChangeDetails.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_ديتيلس_فروم_ريسبونس` | `draftable.endpoints.comparisons.changes.change_details_from_response` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_سوماري` | `draftable.endpoints.comparisons.changes.ChangeSummary` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_تشانج_سوماري_إلى_قاموس` | `draftable.endpoints.comparisons.changes.ChangeSummary.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_دوكومينت_سوماري` | `draftable.endpoints.comparisons.changes.DocumentSummary` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_دوكومينت_سوماري_إلى_قاموس` | `draftable.endpoints.comparisons.changes.DocumentSummary.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ديليتيون_مارك` | `draftable.endpoints.comparisons.changes.DeletionMark` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ديليتيون_مارك_إلى_قاموس` | `draftable.endpoints.comparisons.changes.DeletionMark.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريجيون` | `draftable.endpoints.comparisons.changes.Region` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريجيون_إلى_قاموس` | `draftable.endpoints.comparisons.changes.Region.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريكتانجل` | `draftable.endpoints.comparisons.changes.Rectangle` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ريكتانجل_إلى_قاموس` | `draftable.endpoints.comparisons.changes.Rectangle.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيل` | `draftable.endpoints.comparisons.changes.Style` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيل_إلى_قاموس` | `draftable.endpoints.comparisons.changes.Style.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيليس_معلومات` | `draftable.endpoints.comparisons.changes.StylesInfo` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_ستيليس_معلومات_إلى_قاموس` | `draftable.endpoints.comparisons.changes.StylesInfo.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_سوماري` | `draftable.endpoints.comparisons.changes.Summary` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_تشانجيس_سوماري_إلى_قاموس` | `draftable.endpoints.comparisons.changes.Summary.to_dict` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيجنينج_جلب_فيوير_ورل_سيجناتور` | `draftable.endpoints.comparisons.signing.get_viewer_url_signature` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_URL_سيد` | `draftable.endpoints.comparisons.sides.URLSide` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_بيانات_فروم_سيد` | `draftable.endpoints.comparisons.sides.data_from_side` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_جويس_ملف_نوع_فروم_مسار` | `draftable.endpoints.comparisons.sides.guess_file_type_from_path` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_جويس_ملف_نوع_فروم_ورل` | `draftable.endpoints.comparisons.sides.guess_file_type_from_url` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد` | `draftable.endpoints.comparisons.sides.Side` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد_فروم_ملف` | `draftable.endpoints.comparisons.sides.side_from_file` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد_فروم_ملف_مسار` | `draftable.endpoints.comparisons.sides.side_from_file_path` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_سيد_فروم_ورل` | `draftable.endpoints.comparisons.sides.side_from_url` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_ماك_سيد` | `draftable.endpoints.comparisons.sides.make_side` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_سيديس_ملف_سيد` | `draftable.endpoints.comparisons.sides.FileSide` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسون_كومباريسون` | `draftable.endpoints.comparisons.comparison.Comparison` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسون_كومباريسون_سيد` | `draftable.endpoints.comparisons.comparison.ComparisonSide` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسون_كومباريسون_فروم_ريسبونس` | `draftable.endpoints.comparisons.comparison.comparison_from_response` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_إنشاء` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.create` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_احذف` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.delete` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_بوبليك_فيوير_ورل` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.public_viewer_url` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_تشانج_ديتيلس` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.change_details` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_جلب` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.get` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_سيجنيد_فيوير_ورل` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.signed_viewer_url` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_كومباريسونس_كومباريسونس_يندبوينت_كل` | `draftable.endpoints.comparisons.comparisons.ComparisonsEndpoint.all` | دالة |
| `درافتابل_يندبوينتس_كومباريسونس_يدينتيفير_جينيرات_يدينتيفير` | `draftable.endpoints.comparisons.identifier.generate_identifier` | دالة |
| `درافتابل_يندبوينتس_يكسبورتس_يكسبورت_يكسبورت` | `draftable.endpoints.exports.export.Export` | دالة |
| `درافتابل_يندبوينتس_يكسبورتس_يكسبورت_يكسبورت_فروم_ريسبونس` | `draftable.endpoints.exports.export.export_from_response` | دالة |
| `درافتابل_يندبوينتس_يكسبورتس_يكسبورتس_يكسبورتس_يندبوينت` | `draftable.endpoints.exports.exports.ExportsEndpoint` | دالة |
| `درافتابل_يندبوينتس_يكسبورتس_يكسبورتس_يكسبورتس_يندبوينت_إنشاء` | `draftable.endpoints.exports.exports.ExportsEndpoint.create` | دالة |
| `درافتابل_يندبوينتس_يكسبورتس_يكسبورتس_يكسبورتس_يندبوينت_جلب` | `draftable.endpoints.exports.exports.ExportsEndpoint.get` | دالة |
| `درافتابل_يندبوينتس_يكسيبتيونس_باد_ريكويست` | `draftable.endpoints.exceptions.BadRequest` | دالة |
| `درافتابل_يندبوينتس_يكسيبتيونس_ريس_فور` | `draftable.endpoints.exceptions.raise_for` | دالة |
| `درافتابل_يندبوينتس_يكسيبتيونس_نوت_فاوند` | `draftable.endpoints.exceptions.NotFound` | دالة |
| `درافتابل_يندبوينتس_يكسيبتيونس_هاندل_ريكويست_استثناء` | `draftable.endpoints.exceptions.handle_request_exception` | دالة |
| `درافتابل_يندبوينتس_يكسيبتيونس_يندبوينت_استثناء` | `draftable.endpoints.exceptions.EndpointException` | دالة |
| `درافتابل_يندبوينتس_يكسيبتيونس_ينفاليد_ارجومينت` | `draftable.endpoints.exceptions.InvalidArgument` | دالة |
| `درافتابل_يندبوينتس_يكسيبتيونس_ينفاليد_مسار` | `draftable.endpoints.exceptions.InvalidPath` | دالة |
| `درافتابل_برودوكتيون_CLOUD_BASE_URL` | `draftable.PRODUCTION_CLOUD_BASE_URL` | ثابت |
| `درافتابل_كلينت_برودوكتيون_CLOUD_BASE_URL` | `draftable.client.PRODUCTION_CLOUD_BASE_URL` | ثابت |
| `درافتابل_كوماندس_در_كومبار_USAGE_تيمبلات` | `draftable.commands.dr_compare.USAGE_TEMPLATE` | ثابت |
| `درافتابل_كوماندس_در_كومبار_ديسكريبتيون` | `draftable.commands.dr_compare.DESCRIPTION` | ثابت |
