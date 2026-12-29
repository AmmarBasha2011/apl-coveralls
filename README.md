Last updated: 2026-12-04

# مكتبة coveralls للغة APL

مكتبة coveralls للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `coveralls`.

## التثبيت

```
عمار مكتبة تحميل coveralls
```

أو من داخل مشروعك:

```apl
استورد coveralls
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `coveralls`، فلازم تكون متسطبة:

```
pip install coveralls
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 38، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوفيرالس_ابي_كوفيرالس` | `coveralls.api.Coveralls` | دالة |
| `كوفيرالس_ابي_كوفيرالس_إنشاء_بيانات` | `coveralls.api.Coveralls.create_data` | دالة |
| `كوفيرالس_ابي_كوفيرالس_إنشاء_ريبورت` | `coveralls.api.Coveralls.create_report` | دالة |
| `كوفيرالس_ابي_كوفيرالس_باراليل_فينيش` | `coveralls.api.Coveralls.parallel_finish` | دالة |
| `كوفيرالس_ابي_كوفيرالس_جلب_كوفيراج` | `coveralls.api.Coveralls.get_coverage` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد` | `coveralls.api.Coveralls.load_config` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ابفيور` | `coveralls.api.Coveralls.load_config_from_appveyor` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_بويلدكيت` | `coveralls.api.Coveralls.load_config_from_buildkite` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ترافيس` | `coveralls.api.Coveralls.load_config_from_travis` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_جيثوب` | `coveralls.api.Coveralls.load_config_from_github` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_جينكينس` | `coveralls.api.Coveralls.load_config_from_jenkins` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_جينيريك_سي_ينفيرونمينت` | `coveralls.api.Coveralls.load_config_from_generic_ci_environment` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_سي_ينفيرونمينت` | `coveralls.api.Coveralls.load_config_from_ci_environment` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_سيركل` | `coveralls.api.Coveralls.load_config_from_circle` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_سيمافور` | `coveralls.api.Coveralls.load_config_from_semaphore` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ملف` | `coveralls.api.Coveralls.load_config_from_file` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ونكنون` | `coveralls.api.Coveralls.load_config_from_unknown` | دالة |
| `كوفيرالس_ابي_كوفيرالس_حمّل_إعداد_فروم_ينفيرونمينت` | `coveralls.api.Coveralls.load_config_from_environment` | دالة |
| `كوفيرالس_ابي_كوفيرالس_ديبوج_باد_ينكودينج` | `coveralls.api.Coveralls.debug_bad_encoding` | دالة |
| `كوفيرالس_ابي_كوفيرالس_ساف_ريبورت` | `coveralls.api.Coveralls.save_report` | دالة |
| `كوفيرالس_ابي_كوفيرالس_سوبميت_ريبورت` | `coveralls.api.Coveralls.submit_report` | دالة |
| `كوفيرالس_ابي_كوفيرالس_ميرج` | `coveralls.api.Coveralls.merge` | دالة |
| `كوفيرالس_ابي_كوفيرالس_وير` | `coveralls.api.Coveralls.wear` | دالة |
| `كوفيرالس_ابي_كوفيرالس_ينسور_توكين` | `coveralls.api.Coveralls.ensure_token` | دالة |
| `كوفيرالس_استثناء_كوفيرالس_استثناء` | `coveralls.exception.CoverallsException` | دالة |
| `كوفيرالس_جيت_جيت_برانتش` | `coveralls.git.git_branch` | دالة |
| `كوفيرالس_جيت_جيت_معلومات` | `coveralls.git.git_info` | دالة |
| `كوفيرالس_جيت_جيتلوج` | `coveralls.git.gitlog` | دالة |
| `كوفيرالس_جيت_شغّل_كوماند` | `coveralls.git.run_command` | دالة |
| `كوفيرالس_ريبورتير_كوفيرال_ريبورتير` | `coveralls.reporter.CoverallReporter` | دالة |
| `كوفيرالس_ريبورتير_كوفيرال_ريبورتير_بارس_ملف` | `coveralls.reporter.CoverallReporter.parse_file` | دالة |
| `كوفيرالس_ريبورتير_كوفيرال_ريبورتير_جلب_اركس` | `coveralls.reporter.CoverallReporter.get_arcs` | دالة |
| `كوفيرالس_ريبورتير_كوفيرال_ريبورتير_جلب_هيتس` | `coveralls.reporter.CoverallReporter.get_hits` | دالة |
| `كوفيرالس_ريبورتير_كوفيرال_ريبورتير_ريبورت` | `coveralls.reporter.CoverallReporter.report` | دالة |
| `كوفيرالس_ريبورتير_كوفيرال_ريبورتير_سانيتيز_دير` | `coveralls.reporter.CoverallReporter.sanitize_dir` | دالة |
| `كوفيرالس_كلي_ديبوج` | `coveralls.cli.debug` | دالة |
| `كوفيرالس_كلي_كوفيرالس` | `coveralls.cli.coveralls` | دالة |
| `كوفيرالس_كلي_مين` | `coveralls.cli.main` | دالة |
| `كوفيرالس_كلي_APP_HELP` | `coveralls.cli.APP_HELP` | ثابت |
| `كوفيرالس_كلي_DEBUG_HELP` | `coveralls.cli.DEBUG_HELP` | ثابت |
