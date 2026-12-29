Last updated: 2026-12-08

# مكتبة flake8_annotations للغة APL

مكتبة flake8_annotations للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flake8_annotations`.

## التثبيت

```
عمار مكتبة تحميل flake8_annotations
```

أو من داخل مشروعك:

```apl
استورد flake8_annotations
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flake8_annotations`، فلازم تكون متسطبة:

```
pip install flake8-annotations
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 50، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاك_8_انوتاتيونس_است_والكير_ارجومينت` | `flake8_annotations.ast_walker.Argument` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_ارجومينت_فروم_ارج_نود` | `flake8_annotations.ast_walker.Argument.from_arg_node` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور` | `flake8_annotations.ast_walker.ReturnVisitor` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_سويتش_كونتيكست` | `flake8_annotations.ast_walker.ReturnVisitor.switch_context` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `flake8_annotations.ast_walker.ReturnVisitor.visit_AsyncFunctionDef` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_فيسيت_ريتورن` | `flake8_annotations.ast_walker.ReturnVisitor.visit_Return` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_ريتورن_فيسيتور_فيسيت_فونكتيون_ديف` | `flake8_annotations.ast_walker.ReturnVisitor.visit_FunctionDef` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون` | `flake8_annotations.ast_walker.Function` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_انوتاتيد_ارجومينتس` | `flake8_annotations.ast_walker.Function.get_annotated_arguments` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_فونكتيون_نوع` | `flake8_annotations.ast_walker.Function.get_function_type` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_كلاس_مزخرف_نوع` | `flake8_annotations.ast_walker.Function.get_class_decorator_type` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_جلب_ميسيد_انوتاتيونس` | `flake8_annotations.ast_walker.Function.get_missed_annotations` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فروم_فونكتيون_نود` | `flake8_annotations.ast_walker.Function.from_function_node` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور` | `flake8_annotations.ast_walker.FunctionVisitor` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_سويتش_كونتيكست` | `flake8_annotations.ast_walker.FunctionVisitor.switch_context` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `flake8_annotations.ast_walker.FunctionVisitor.visit_AsyncFunctionDef` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_فيسيت_فونكتيون_ديف` | `flake8_annotations.ast_walker.FunctionVisitor.visit_FunctionDef` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_فيسيتور_فيسيت_كلاس_ديف` | `flake8_annotations.ast_walker.FunctionVisitor.visit_ClassDef` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_كولون_سيكير` | `flake8_annotations.ast_walker.Function.colon_seeker` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_هل_ديناميكالي_تيبيد` | `flake8_annotations.ast_walker.Function.is_dynamically_typed` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_هل_فولي_انوتاتيد` | `flake8_annotations.ast_walker.Function.is_fully_annotated` | دالة |
| `فلاك_8_انوتاتيونس_است_والكير_فونكتيون_يملك_مزخرف` | `flake8_annotations.ast_walker.Function.has_decorator` | دالة |
| `فلاك_8_انوتاتيونس_تشيكير_كلاسيفي_خطأ` | `flake8_annotations.checker.classify_error` | دالة |
| `فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير` | `flake8_annotations.checker.TypeHintChecker` | دالة |
| `فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير_أضف_خيارات` | `flake8_annotations.checker.TypeHintChecker.add_options` | دالة |
| `فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير_بارس_خيارات` | `flake8_annotations.checker.TypeHintChecker.parse_options` | دالة |
| `فلاك_8_انوتاتيونس_تشيكير_نوع_هينت_تشيكير_شغّل` | `flake8_annotations.checker.TypeHintChecker.run` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان01` | `flake8_annotations.error_codes.ANN001` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان01_إلى_فلاك_8` | `flake8_annotations.error_codes.ANN001.to_flake8` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان02` | `flake8_annotations.error_codes.ANN002` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان02_إلى_فلاك_8` | `flake8_annotations.error_codes.ANN002.to_flake8` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان03` | `flake8_annotations.error_codes.ANN003` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان03_إلى_فلاك_8` | `flake8_annotations.error_codes.ANN003.to_flake8` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان101` | `flake8_annotations.error_codes.ANN101` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان102` | `flake8_annotations.error_codes.ANN102` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان201` | `flake8_annotations.error_codes.ANN201` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان202` | `flake8_annotations.error_codes.ANN202` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان203` | `flake8_annotations.error_codes.ANN203` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان204` | `flake8_annotations.error_codes.ANN204` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان205` | `flake8_annotations.error_codes.ANN205` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان206` | `flake8_annotations.error_codes.ANN206` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان401` | `flake8_annotations.error_codes.ANN401` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_ان402` | `flake8_annotations.error_codes.ANN402` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ` | `flake8_annotations.error_codes.Error` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ_إلى_فلاك_8` | `flake8_annotations.error_codes.Error.to_flake8` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ_فروم_ارجومينت` | `flake8_annotations.error_codes.Error.from_argument` | دالة |
| `فلاك_8_انوتاتيونس_خطأ_كوديس_خطأ_فروم_فونكتيون` | `flake8_annotations.error_codes.Error.from_function` | دالة |
| `فلاك_8_انوتاتيونس_ينومس_انوتاتيون_نوع` | `flake8_annotations.enums.AnnotationType` | دالة |
| `فلاك_8_انوتاتيونس_ينومس_فونكتيون_نوع` | `flake8_annotations.enums.FunctionType` | دالة |
| `فلاك_8_انوتاتيونس_ينومس_كلاس_مزخرف_نوع` | `flake8_annotations.enums.ClassDecoratorType` | دالة |
