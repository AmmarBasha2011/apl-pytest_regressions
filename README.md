Last updated: 2026-12-07

# مكتبة pytest_regressions للغة APL

مكتبة pytest_regressions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_regressions`.

## التثبيت

```
عمار مكتبة تحميل pytest_regressions
```

أو من داخل مشروعك:

```apl
استورد pytest_regressions
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_regressions`، فلازم تكون متسطبة:

```
pip install pytest-regressions
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 24، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_ريجريسيونس_أضف_كوستوم_يامل_ريبريسينتير` | `pytest_regressions.add_custom_yaml_representer` | دالة |
| `بيتيست_ريجريسيونس_بلوجين_بيتيست_ادوبتيون` | `pytest_regressions.plugin.pytest_addoption` | دالة |
| `بيتيست_ريجريسيونس_بيانات_ريجريسيون_بيانات_ريجريسيون_فيكستور` | `pytest_regressions.data_regression.DataRegressionFixture` | دالة |
| `بيتيست_ريجريسيونس_بيانات_ريجريسيون_بيانات_ريجريسيون_فيكستور_تشيك` | `pytest_regressions.data_regression.DataRegressionFixture.Check` | دالة |
| `بيتيست_ريجريسيونس_بيانات_ريجريسيون_بيانات_ريجريسيون_فيكستور_تشيك_2` | `pytest_regressions.data_regression.DataRegressionFixture.check` | دالة |
| `بيتيست_ريجريسيونس_بيانات_ريجريسيون_ريجريسيون_يامل_دومبير` | `pytest_regressions.data_regression.RegressionYamlDumper` | دالة |
| `بيتيست_ريجريسيونس_بيانات_ريجريسيون_ريجريسيون_يامل_دومبير_أضف_كوستوم_يامل_ريبريسينتير` | `pytest_regressions.data_regression.RegressionYamlDumper.add_custom_yaml_representer` | دالة |
| `بيتيست_ريجريسيونس_بيانات_ريجريسيون_ريجريسيون_يامل_دومبير_يجنور_الياسيس` | `pytest_regressions.data_regression.RegressionYamlDumper.ignore_aliases` | دالة |
| `بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور` | `pytest_regressions.dataframe_regression.DataFrameRegressionFixture` | دالة |
| `بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_تشيك` | `pytest_regressions.dataframe_regression.DataFrameRegressionFixture.check` | دالة |
| `بيتيست_ريجريسيونس_كومون_بيرفورم_ريجريسيون_تشيك` | `pytest_regressions.common.perform_regression_check` | دالة |
| `بيتيست_ريجريسيونس_كومون_تشيك_نص_فيليس` | `pytest_regressions.common.check_text_files` | دالة |
| `بيتيست_ريجريسيونس_كومون_راوند_ديجيتس_ين_بيانات` | `pytest_regressions.common.round_digits_in_data` | دالة |
| `بيتيست_ريجريسيونس_كومون_ريسولف_تشيك_باثس` | `pytest_regressions.common.resolve_check_paths` | دالة |
| `بيتيست_ريجريسيونس_كومون_يمبورت_خطأ_ميساج` | `pytest_regressions.common.import_error_message` | دالة |
| `بيتيست_ريجريسيونس_ملف_ريجريسيون_ملف_ريجريسيون_فيكستور` | `pytest_regressions.file_regression.FileRegressionFixture` | دالة |
| `بيتيست_ريجريسيونس_ملف_ريجريسيون_ملف_ريجريسيون_فيكستور_تشيك` | `pytest_regressions.file_regression.FileRegressionFixture.Check` | دالة |
| `بيتيست_ريجريسيونس_ملف_ريجريسيون_ملف_ريجريسيون_فيكستور_تشيك_2` | `pytest_regressions.file_regression.FileRegressionFixture.check` | دالة |
| `بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور` | `pytest_regressions.ndarrays_regression.NDArraysRegressionFixture` | دالة |
| `بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور_تشيك` | `pytest_regressions.ndarrays_regression.NDArraysRegressionFixture.check` | دالة |
| `بيتيست_ريجريسيونس_نوم_ريجريسيون_نوميريك_ريجريسيون_فيكستور` | `pytest_regressions.num_regression.NumericRegressionFixture` | دالة |
| `بيتيست_ريجريسيونس_نوم_ريجريسيون_نوميريك_ريجريسيون_فيكستور_تشيك` | `pytest_regressions.num_regression.NumericRegressionFixture.check` | دالة |
| `بيتيست_ريجريسيونس_يماج_ريجريسيون_يماج_ريجريسيون_فيكستور` | `pytest_regressions.image_regression.ImageRegressionFixture` | دالة |
| `بيتيست_ريجريسيونس_يماج_ريجريسيون_يماج_ريجريسيون_فيكستور_تشيك` | `pytest_regressions.image_regression.ImageRegressionFixture.check` | دالة |
| `بيتيست_ريجريسيونس_بلوجين_TYPE_تشيكينج` | `pytest_regressions.plugin.TYPE_CHECKING` | ثابت |
| `بيتيست_ريجريسيونس_بيانات_ريجريسيون_TYPE_تشيكينج` | `pytest_regressions.data_regression.TYPE_CHECKING` | ثابت |
| `بيتيست_ريجريسيونس_داتافرام_ريجريسيون_TYPE_تشيكينج` | `pytest_regressions.dataframe_regression.TYPE_CHECKING` | ثابت |
| `بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_ديسبلي_MAX_كولومنس` | `pytest_regressions.dataframe_regression.DataFrameRegressionFixture.DISPLAY_MAX_COLUMNS` | ثابت |
| `بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_ديسبلي_WIDTH` | `pytest_regressions.dataframe_regression.DataFrameRegressionFixture.DISPLAY_WIDTH` | ثابت |
| `بيتيست_ريجريسيونس_داتافرام_ريجريسيون_بيانات_فرام_ريجريسيون_فيكستور_ديسبلي_بريسيسيون` | `pytest_regressions.dataframe_regression.DataFrameRegressionFixture.DISPLAY_PRECISION` | ثابت |
| `بيتيست_ريجريسيونس_كومون_TYPE_تشيكينج` | `pytest_regressions.common.TYPE_CHECKING` | ثابت |
| `بيتيست_ريجريسيونس_ملف_ريجريسيون_TYPE_تشيكينج` | `pytest_regressions.file_regression.TYPE_CHECKING` | ثابت |
| `بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور_ثريشولد` | `pytest_regressions.ndarrays_regression.NDArraysRegressionFixture.THRESHOLD` | ثابت |
| `بيتيست_ريجريسيونس_نداريس_ريجريسيون_ND_اريس_ريجريسيون_فيكستور_روفورمات` | `pytest_regressions.ndarrays_regression.NDArraysRegressionFixture.ROWFORMAT` | ثابت |
| `بيتيست_ريجريسيونس_نداريس_ريجريسيون_TYPE_تشيكينج` | `pytest_regressions.ndarrays_regression.TYPE_CHECKING` | ثابت |
| `بيتيست_ريجريسيونس_يماج_ريجريسيون_TYPE_تشيكينج` | `pytest_regressions.image_regression.TYPE_CHECKING` | ثابت |
