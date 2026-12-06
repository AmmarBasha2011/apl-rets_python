# مكتبة rets_python للغة APL

مكتبة rets للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rets`.

## التثبيت

```
عمار مكتبة تحميل rets_python
```

أو من داخل مشروعك:

```apl
استورد rets
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rets`، فلازم تكون متسطبة:

```
pip install rets-python
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 34، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريتس_كلينت_ديكودير_ريكورد_ديكودير` | `rets.client.decoder.RecordDecoder` | دالة |
| `ريتس_كلينت_ديكودير_ريكورد_ديكودير_ديكود` | `rets.client.decoder.RecordDecoder.decode` | دالة |
| `ريتس_كلينت_ريساورك_ريساورك` | `rets.client.resource.Resource` | دالة |
| `ريتس_كلينت_ريساورك_ريساورك_جلب_كلاس` | `rets.client.resource.Resource.get_class` | دالة |
| `ريتس_كلينت_ريساورك_ريساورك_جلب_وبجيكت_نوع` | `rets.client.resource.Resource.get_object_type` | دالة |
| `ريتس_كلينت_ريساورك_كلاس_ريساورك_كلاس` | `rets.client.resource_class.ResourceClass` | دالة |
| `ريتس_كلينت_ريساورك_كلاس_ريساورك_كلاس_سيرتش` | `rets.client.resource_class.ResourceClass.search` | دالة |
| `ريتس_كلينت_ريكورد_ريكورد` | `rets.client.record.Record` | دالة |
| `ريتس_كلينت_كلينت_ريتس_كلينت` | `rets.client.client.RetsClient` | دالة |
| `ريتس_كلينت_كلينت_ريتس_كلينت_جلب_ريساورك` | `rets.client.client.RetsClient.get_resource` | دالة |
| `ريتس_كلينت_وبجيكت_نوع_وبجيكت_نوع` | `rets.client.object_type.ObjectType` | دالة |
| `ريتس_كلينت_وبجيكت_نوع_وبجيكت_نوع_جلب` | `rets.client.object_type.ObjectType.get` | دالة |
| `ريتس_كلينت_وتيلس_جلب_ميتاداتا_بيانات` | `rets.client.utils.get_metadata_data` | دالة |
| `ريتس_هتب_بارسيرس_بارس_بارس_سيرتش` | `rets.http.parsers.parse.parse_search` | دالة |
| `ريتس_هتب_بارسيرس_بارس_بارس_سيستيم` | `rets.http.parsers.parse.parse_system` | دالة |
| `ريتس_هتب_بارسيرس_بارس_بارس_كابابيليتي_ورلس` | `rets.http.parsers.parse.parse_capability_urls` | دالة |
| `ريتس_هتب_بارسيرس_بارس_بارس_كسمل` | `rets.http.parsers.parse.parse_xml` | دالة |
| `ريتس_هتب_بارسيرس_بارس_بارس_ميتاداتا` | `rets.http.parsers.parse.parse_metadata` | دالة |
| `ريتس_هتب_بيانات_سيرتش_نتيجة` | `rets.http.data.SearchResult` | دالة |
| `ريتس_هتب_بيانات_سيستيم_ميتاداتا` | `rets.http.data.SystemMetadata` | دالة |
| `ريتس_هتب_بيانات_ميتاداتا` | `rets.http.data.Metadata` | دالة |
| `ريتس_هتب_بيانات_وبجيكت` | `rets.http.data.Object` | دالة |
| `ريتس_هتب_كلينت_ريتس_هتب_كلينت` | `rets.http.client.RetsHttpClient` | دالة |
| `ريتس_هتب_كلينت_ريتس_هتب_كلينت_جلب_سيستيم_ميتاداتا` | `rets.http.client.RetsHttpClient.get_system_metadata` | دالة |
| `ريتس_هتب_كلينت_ريتس_هتب_كلينت_جلب_ميتاداتا` | `rets.http.client.RetsHttpClient.get_metadata` | دالة |
| `ريتس_هتب_كلينت_ريتس_هتب_كلينت_جلب_وبجيكت` | `rets.http.client.RetsHttpClient.get_object` | دالة |
| `ريتس_هتب_كلينت_ريتس_هتب_كلينت_سيرتش` | `rets.http.client.RetsHttpClient.search` | دالة |
| `ريتس_هتب_كلينت_ريتس_هتب_كلينت_لوجاوت` | `rets.http.client.RetsHttpClient.logout` | دالة |
| `ريتس_هتب_كلينت_ريتس_هتب_كلينت_لوجين` | `rets.http.client.RetsHttpClient.login` | دالة |
| `ريتس_يرورس_ريتس_ابي_خطأ` | `rets.errors.RetsApiError` | دالة |
| `ريتس_يرورس_ريتس_بارس_خطأ` | `rets.errors.RetsParseError` | دالة |
| `ريتس_يرورس_ريتس_خطأ` | `rets.errors.RetsError` | دالة |
| `ريتس_يرورس_ريتس_ريسبونس_خطأ` | `rets.errors.RetsResponseError` | دالة |
| `ريتس_يرورس_ريتس_كلينت_خطأ` | `rets.errors.RetsClientError` | دالة |
| `ريتس_هتب_بارسيرس_بارس_افتراضي_ينكودينج` | `rets.http.parsers.parse.DEFAULT_ENCODING` | ثابت |
