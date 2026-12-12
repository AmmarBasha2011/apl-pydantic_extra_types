"""مولّد تلقائياً — مكتبة pydantic_extra_types لـ APL.

مكتبة pydantic_extra_types للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_extra_types، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_EXTRA_TYPES_FUNCS = {
    "بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_براند": "pydantic_extra_types.payment.PaymentCardBrand",
    "بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم": "pydantic_extra_types.payment.PaymentCardNumber",
    "بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات": "pydantic_extra_types.payment.PaymentCardNumber.validate",
    "بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات_براند": "pydantic_extra_types.payment.PaymentCardNumber.validate_brand",
    "بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات_ديجيتس": "pydantic_extra_types.payment.PaymentCardNumber.validate_digits",
    "بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات_لوهن_تشيك_ديجيت": "pydantic_extra_types.payment.PaymentCardNumber.validate_luhn_check_digit",
    "بيدانتيك_يكسترا_أنواع_تيميزون_اسم_تيميزون_اسم_سيتينجس": "pydantic_extra_types.timezone_name.timezone_name_settings",
    "بيدانتيك_يكسترا_أنواع_تيميزون_اسم_جلب_تيميزونيس": "pydantic_extra_types.timezone_name.get_timezones",
    "بيدانتيك_يكسترا_أنواع_تيميزون_اسم_وقت_زون_اسم": "pydantic_extra_types.timezone_name.TimeZoneName",
    "بيدانتيك_يكسترا_أنواع_تيميزون_اسم_وقت_زون_اسم_سيتينجس": "pydantic_extra_types.timezone_name.TimeZoneNameSettings",
    "بيدانتيك_يكسترا_أنواع_دومين_دومين_نص": "pydantic_extra_types.domain.DomainStr",
    "بيدانتيك_يكسترا_أنواع_دومين_دومين_نص_فاليدات": "pydantic_extra_types.domain.DomainStr.validate",
    "بيدانتيك_يكسترا_أنواع_راوتينج_رقم_ABA_راوتينج_رقم": "pydantic_extra_types.routing_number.ABARoutingNumber",
    "بيدانتيك_يكسترا_أنواع_س_3_S_3_مسار": "pydantic_extra_types.s3.S3Path",
    "بيدانتيك_يكسترا_أنواع_كوردينات_كوردينات": "pydantic_extra_types.coordinate.Coordinate",
    "بيدانتيك_يكسترا_أنواع_كوردينات_لاتيتود": "pydantic_extra_types.coordinate.Latitude",
    "بيدانتيك_يكسترا_أنواع_كوردينات_لونجيتود": "pydantic_extra_types.coordinate.Longitude",
    "بيدانتيك_يكسترا_أنواع_كولور_RGBA": "pydantic_extra_types.color.RGBA",
    "بيدانتيك_يكسترا_أنواع_كولور_بارس_صف": "pydantic_extra_types.color.parse_tuple",
    "بيدانتيك_يكسترا_أنواع_كولور_بارس_عشري_الفا": "pydantic_extra_types.color.parse_float_alpha",
    "بيدانتيك_يكسترا_أنواع_كولور_بارس_كولور_قيمة": "pydantic_extra_types.color.parse_color_value",
    "بيدانتيك_يكسترا_أنواع_كولور_بارس_نص": "pydantic_extra_types.color.parse_str",
    "بيدانتيك_يكسترا_أنواع_كولور_بارس_هسل": "pydantic_extra_types.color.parse_hsl",
    "بيدانتيك_يكسترا_أنواع_كولور_عشري_إلى_255": "pydantic_extra_types.color.float_to_255",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور": "pydantic_extra_types.color.Color",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_رجب": "pydantic_extra_types.color.Color.as_rgb",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_رجب_صف": "pydantic_extra_types.color.Color.as_rgb_tuple",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_ناميد": "pydantic_extra_types.color.Color.as_named",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_هسل": "pydantic_extra_types.color.Color.as_hsl",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_هسل_صف": "pydantic_extra_types.color.Color.as_hsl_tuple",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_هيكس": "pydantic_extra_types.color.Color.as_hex",
    "بيدانتيك_يكسترا_أنواع_كولور_كولور_وريجينال": "pydantic_extra_types.color.Color.original",
    "بيدانتيك_يكسترا_أنواع_كولور_ينتس_إلى_رجبا": "pydantic_extra_types.color.ints_to_rgba",
    "بيدانتيك_يكسترا_أنواع_ماك_ادريس_ماك_ادريس": "pydantic_extra_types.mac_address.MacAddress",
    "بيدانتيك_يكسترا_أنواع_ماك_ادريس_ماك_ادريس_فاليدات_ماك_ادريس": "pydantic_extra_types.mac_address.MacAddress.validate_mac_address",
    "بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع": "pydantic_extra_types.path.ResolvedPathType",
    "بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع_فاليدات_جديد": "pydantic_extra_types.path.ResolvedPathType.validate_new",
    "بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع_فاليدات_ديريكتوري": "pydantic_extra_types.path.ResolvedPathType.validate_directory",
    "بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع_فاليدات_ملف": "pydantic_extra_types.path.ResolvedPathType.validate_file",
    "بيدانتيك_يكسترا_أنواع_ميم_أنواع_ميم_نوع": "pydantic_extra_types.mime_types.MimeType",
    "بيدانتيك_يكسترا_أنواع_ميم_أنواع_ميم_نوع_معلومات": "pydantic_extra_types.mime_types.MimeTypeInfo",
    "بيدانتيك_يكسترا_أنواع_ميم_أنواع_نص_ينوم": "pydantic_extra_types.mime_types.StrEnum",
    "بيدانتيك_يكسترا_أنواع_ويد_أنواع_ويد_7": "pydantic_extra_types.uuid_types.uuid7",
    "بيدانتيك_يكسترا_أنواع_ويد_أنواع_ويد_7_إلى_تاريخ_ووقت": "pydantic_extra_types.uuid_types.uuid7_to_datetime",
    "بيدانتيك_يكسترا_أنواع_يبان_IBAN": "pydantic_extra_types.iban.IBAN",
    "بيدانتيك_يكسترا_أنواع_يبوتش_رقم": "pydantic_extra_types.epoch.Number",
    "بيدانتيك_يكسترا_أنواع_يبوتش_ينتيجير": "pydantic_extra_types.epoch.Integer",
    "بيدانتيك_يكسترا_أنواع_يسبن_ISBN": "pydantic_extra_types.isbn.ISBN",
    "بيدانتيك_يكسترا_أنواع_يسبن_ISBN_فاليدات_يسبن_فورمات": "pydantic_extra_types.isbn.ISBN.validate_isbn_format",
    "بيدانتيك_يكسترا_أنواع_يسبن_ISBN_كونفيرت_يسبن_10_إلى_يسبن_13": "pydantic_extra_types.isbn.ISBN.convert_isbn10_to_isbn13",
    "بيدانتيك_يكسترا_أنواع_يسبن_يسبن_10_ديجيت_كالك": "pydantic_extra_types.isbn.isbn10_digit_calc",
    "بيدانتيك_يكسترا_أنواع_يسبن_يسبن_13_ديجيت_كالك": "pydantic_extra_types.isbn.isbn13_digit_calc",
}

PYDANTIC_EXTRA_TYPES_CONSTS = {
    "بيدانتيك_يكسترا_أنواع_ماك_ادريس_مينيموم_طول": "pydantic_extra_types.mac_address.MINIMUM_LENGTH",
    "بيدانتيك_يكسترا_أنواع_يبوتش_رقم_TYPE": "pydantic_extra_types.epoch.Number.TYPE",
    "بيدانتيك_يكسترا_أنواع_يبوتش_ينتيجير_TYPE": "pydantic_extra_types.epoch.Integer.TYPE",
}

IMPORT_MODULES = ['pydantic_extra_types', 'pydantic_extra_types.color', 'pydantic_extra_types.coordinate', 'pydantic_extra_types.domain', 'pydantic_extra_types.epoch', 'pydantic_extra_types.iban', 'pydantic_extra_types.isbn', 'pydantic_extra_types.mac_address', 'pydantic_extra_types.mime_types', 'pydantic_extra_types.path', 'pydantic_extra_types.payment', 'pydantic_extra_types.routing_number', 'pydantic_extra_types.s3', 'pydantic_extra_types.timezone_name', 'pydantic_extra_types.uuid_types']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_extra_types)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_EXTRA_TYPES_HELP = [
    "# pydantic_extra_types - مكتبة pydantic_extra_types للغة APL",
]

_PYDANTIC_EXTRA_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_extra_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_EXTRA_TYPES_CONSTS:
        return PYDANTIC_EXTRA_TYPES_CONSTS[word]
    if word in PYDANTIC_EXTRA_TYPES_FUNCS:
        return PYDANTIC_EXTRA_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_EXTRA_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_EXTRA_TYPES_TOKEN.sub(_pydantic_extra_types_replace, text)
