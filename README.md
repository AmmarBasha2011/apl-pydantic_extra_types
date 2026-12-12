# مكتبة pydantic_extra_types للغة APL

مكتبة pydantic_extra_types للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydantic_extra_types`.

## التثبيت

```
عمار مكتبة تحميل pydantic_extra_types
```

أو من داخل مشروعك:

```apl
استورد pydantic_extra_types
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydantic_extra_types`، فلازم تكون متسطبة:

```
pip install pydantic-extra-types
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 52، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_براند` | `pydantic_extra_types.payment.PaymentCardBrand` | دالة |
| `بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم` | `pydantic_extra_types.payment.PaymentCardNumber` | دالة |
| `بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات` | `pydantic_extra_types.payment.PaymentCardNumber.validate` | دالة |
| `بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات_براند` | `pydantic_extra_types.payment.PaymentCardNumber.validate_brand` | دالة |
| `بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات_ديجيتس` | `pydantic_extra_types.payment.PaymentCardNumber.validate_digits` | دالة |
| `بيدانتيك_يكسترا_أنواع_بيمينت_بيمينت_كارد_رقم_فاليدات_لوهن_تشيك_ديجيت` | `pydantic_extra_types.payment.PaymentCardNumber.validate_luhn_check_digit` | دالة |
| `بيدانتيك_يكسترا_أنواع_تيميزون_اسم_تيميزون_اسم_سيتينجس` | `pydantic_extra_types.timezone_name.timezone_name_settings` | دالة |
| `بيدانتيك_يكسترا_أنواع_تيميزون_اسم_جلب_تيميزونيس` | `pydantic_extra_types.timezone_name.get_timezones` | دالة |
| `بيدانتيك_يكسترا_أنواع_تيميزون_اسم_وقت_زون_اسم` | `pydantic_extra_types.timezone_name.TimeZoneName` | دالة |
| `بيدانتيك_يكسترا_أنواع_تيميزون_اسم_وقت_زون_اسم_سيتينجس` | `pydantic_extra_types.timezone_name.TimeZoneNameSettings` | دالة |
| `بيدانتيك_يكسترا_أنواع_دومين_دومين_نص` | `pydantic_extra_types.domain.DomainStr` | دالة |
| `بيدانتيك_يكسترا_أنواع_دومين_دومين_نص_فاليدات` | `pydantic_extra_types.domain.DomainStr.validate` | دالة |
| `بيدانتيك_يكسترا_أنواع_راوتينج_رقم_ABA_راوتينج_رقم` | `pydantic_extra_types.routing_number.ABARoutingNumber` | دالة |
| `بيدانتيك_يكسترا_أنواع_س_3_S_3_مسار` | `pydantic_extra_types.s3.S3Path` | دالة |
| `بيدانتيك_يكسترا_أنواع_كوردينات_كوردينات` | `pydantic_extra_types.coordinate.Coordinate` | دالة |
| `بيدانتيك_يكسترا_أنواع_كوردينات_لاتيتود` | `pydantic_extra_types.coordinate.Latitude` | دالة |
| `بيدانتيك_يكسترا_أنواع_كوردينات_لونجيتود` | `pydantic_extra_types.coordinate.Longitude` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_RGBA` | `pydantic_extra_types.color.RGBA` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_بارس_صف` | `pydantic_extra_types.color.parse_tuple` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_بارس_عشري_الفا` | `pydantic_extra_types.color.parse_float_alpha` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_بارس_كولور_قيمة` | `pydantic_extra_types.color.parse_color_value` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_بارس_نص` | `pydantic_extra_types.color.parse_str` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_بارس_هسل` | `pydantic_extra_types.color.parse_hsl` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_عشري_إلى_255` | `pydantic_extra_types.color.float_to_255` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور` | `pydantic_extra_types.color.Color` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_رجب` | `pydantic_extra_types.color.Color.as_rgb` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_رجب_صف` | `pydantic_extra_types.color.Color.as_rgb_tuple` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_ناميد` | `pydantic_extra_types.color.Color.as_named` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_هسل` | `pydantic_extra_types.color.Color.as_hsl` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_هسل_صف` | `pydantic_extra_types.color.Color.as_hsl_tuple` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور_اس_هيكس` | `pydantic_extra_types.color.Color.as_hex` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_كولور_وريجينال` | `pydantic_extra_types.color.Color.original` | دالة |
| `بيدانتيك_يكسترا_أنواع_كولور_ينتس_إلى_رجبا` | `pydantic_extra_types.color.ints_to_rgba` | دالة |
| `بيدانتيك_يكسترا_أنواع_ماك_ادريس_ماك_ادريس` | `pydantic_extra_types.mac_address.MacAddress` | دالة |
| `بيدانتيك_يكسترا_أنواع_ماك_ادريس_ماك_ادريس_فاليدات_ماك_ادريس` | `pydantic_extra_types.mac_address.MacAddress.validate_mac_address` | دالة |
| `بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع` | `pydantic_extra_types.path.ResolvedPathType` | دالة |
| `بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع_فاليدات_جديد` | `pydantic_extra_types.path.ResolvedPathType.validate_new` | دالة |
| `بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع_فاليدات_ديريكتوري` | `pydantic_extra_types.path.ResolvedPathType.validate_directory` | دالة |
| `بيدانتيك_يكسترا_أنواع_مسار_ريسولفيد_مسار_نوع_فاليدات_ملف` | `pydantic_extra_types.path.ResolvedPathType.validate_file` | دالة |
| `بيدانتيك_يكسترا_أنواع_ميم_أنواع_ميم_نوع` | `pydantic_extra_types.mime_types.MimeType` | دالة |
| `بيدانتيك_يكسترا_أنواع_ميم_أنواع_ميم_نوع_معلومات` | `pydantic_extra_types.mime_types.MimeTypeInfo` | دالة |
| `بيدانتيك_يكسترا_أنواع_ميم_أنواع_نص_ينوم` | `pydantic_extra_types.mime_types.StrEnum` | دالة |
| `بيدانتيك_يكسترا_أنواع_ويد_أنواع_ويد_7` | `pydantic_extra_types.uuid_types.uuid7` | دالة |
| `بيدانتيك_يكسترا_أنواع_ويد_أنواع_ويد_7_إلى_تاريخ_ووقت` | `pydantic_extra_types.uuid_types.uuid7_to_datetime` | دالة |
| `بيدانتيك_يكسترا_أنواع_يبان_IBAN` | `pydantic_extra_types.iban.IBAN` | دالة |
| `بيدانتيك_يكسترا_أنواع_يبوتش_رقم` | `pydantic_extra_types.epoch.Number` | دالة |
| `بيدانتيك_يكسترا_أنواع_يبوتش_ينتيجير` | `pydantic_extra_types.epoch.Integer` | دالة |
| `بيدانتيك_يكسترا_أنواع_يسبن_ISBN` | `pydantic_extra_types.isbn.ISBN` | دالة |
| `بيدانتيك_يكسترا_أنواع_يسبن_ISBN_فاليدات_يسبن_فورمات` | `pydantic_extra_types.isbn.ISBN.validate_isbn_format` | دالة |
| `بيدانتيك_يكسترا_أنواع_يسبن_ISBN_كونفيرت_يسبن_10_إلى_يسبن_13` | `pydantic_extra_types.isbn.ISBN.convert_isbn10_to_isbn13` | دالة |
| `بيدانتيك_يكسترا_أنواع_يسبن_يسبن_10_ديجيت_كالك` | `pydantic_extra_types.isbn.isbn10_digit_calc` | دالة |
| `بيدانتيك_يكسترا_أنواع_يسبن_يسبن_13_ديجيت_كالك` | `pydantic_extra_types.isbn.isbn13_digit_calc` | دالة |
| `بيدانتيك_يكسترا_أنواع_ماك_ادريس_مينيموم_طول` | `pydantic_extra_types.mac_address.MINIMUM_LENGTH` | ثابت |
| `بيدانتيك_يكسترا_أنواع_يبوتش_رقم_TYPE` | `pydantic_extra_types.epoch.Number.TYPE` | ثابت |
| `بيدانتيك_يكسترا_أنواع_يبوتش_ينتيجير_TYPE` | `pydantic_extra_types.epoch.Integer.TYPE` | ثابت |
