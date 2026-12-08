# مكتبة airpilot_blackbox للغة APL

مكتبة airpilot_blackbox للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `airpilot_blackbox`.

## التثبيت

```
عمار مكتبة تحميل airpilot_blackbox
```

أو من داخل مشروعك:

```apl
استورد airpilot_blackbox
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `airpilot_blackbox`، فلازم تكون متسطبة:

```
pip install airpilot-blackbox
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 40، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يربيلوت_بلاكبوكس_اناليتيكس_اناليز_تول_وساج` | `airpilot_blackbox.analytics.analyze_tool_usage` | دالة |
| `يربيلوت_بلاكبوكس_اناليتيكس_كالكولات_ذاكرة_مؤقتة_ميتريكس` | `airpilot_blackbox.analytics.calculate_cache_metrics` | دالة |
| `يربيلوت_بلاكبوكس_اناليتيكس_كالكولات_ريسبونس_تيميس` | `airpilot_blackbox.analytics.calculate_response_times` | دالة |
| `يربيلوت_بلاكبوكس_بارسير_وساج_بارسير` | `airpilot_blackbox.parser.UsageParser` | دالة |
| `يربيلوت_بلاكبوكس_بارسير_وساج_بارسير_بارس_كل_لوجس` | `airpilot_blackbox.parser.UsageParser.parse_all_logs` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير` | `airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير_جلب_موديل_بريسينج` | `airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher.get_model_pricing` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير_فيتش_بريسينج` | `airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher.fetch_pricing` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_فيتشير_موديل_بريسينج` | `airpilot_blackbox.pricing_fetcher.ModelPricing` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_فيتشير_موديل_بريسينج_إلى_ميليون_توكين_كوستس` | `airpilot_blackbox.pricing_fetcher.ModelPricing.to_million_token_costs` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_كوست_كالكولاتور` | `airpilot_blackbox.pricing.CostCalculator` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_كوست_كالكولاتور_كالكولات_كوستس` | `airpilot_blackbox.pricing.CostCalculator.calculate_costs` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_نورماليز_موديل_اسم` | `airpilot_blackbox.pricing.normalize_model_name` | دالة |
| `يربيلوت_بلاكبوكس_كلي_اناليز_كلاود_دير_راو` | `airpilot_blackbox.cli.analyze_claude_dir_raw` | دالة |
| `يربيلوت_بلاكبوكس_كلي_اناليز_يمبل` | `airpilot_blackbox.cli.analyze_impl` | دالة |
| `يربيلوت_بلاكبوكس_كلي_بارس_كل_فيليس_جلوبالي` | `airpilot_blackbox.cli.parse_all_files_globally` | دالة |
| `يربيلوت_بلاكبوكس_كلي_بروسيس_ينتري_جلوبال` | `airpilot_blackbox.cli.process_entry_global` | دالة |
| `يربيلوت_بلاكبوكس_كلي_جد_دوكير_كلاود_ديرس` | `airpilot_blackbox.cli.find_docker_claude_dirs` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_تول_وساج` | `airpilot_blackbox.cli.display_tool_usage` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_ديلي_بريكدون` | `airpilot_blackbox.cli.display_daily_breakdown` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_ذاكرة_مؤقتة_اناليتيكس` | `airpilot_blackbox.cli.display_cache_analytics` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_ريسبونس_وقت_اناليسيس` | `airpilot_blackbox.cli.display_response_time_analysis` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_ريسولتس` | `airpilot_blackbox.cli.display_results` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_سيسيون_بريكدون` | `airpilot_blackbox.cli.display_session_breakdown` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_موديل_بريكدون` | `airpilot_blackbox.cli.display_model_breakdown` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_وفيرال_إحصاءات` | `airpilot_blackbox.cli.display_overall_stats` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ديسبلي_ينهانسيد_تول_وساج` | `airpilot_blackbox.cli.display_enhanced_tool_usage` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ريتش_كونتيكست` | `airpilot_blackbox.cli.RichContext` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ريتش_كونتيكست_جلب_هيلب` | `airpilot_blackbox.cli.RichContext.get_help` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ريتش_هيلب_فورماتير` | `airpilot_blackbox.cli.RichHelpFormatter` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ريتش_هيلب_فورماتير_فورمات_هيلب` | `airpilot_blackbox.cli.RichHelpFormatter.format_help` | دالة |
| `يربيلوت_بلاكبوكس_كلي_شو_فيرسيون` | `airpilot_blackbox.cli.show_version` | دالة |
| `يربيلوت_بلاكبوكس_كلي_شو_هيلب` | `airpilot_blackbox.cli.show_help` | دالة |
| `يربيلوت_بلاكبوكس_كلي_فورمات_دوراتيون` | `airpilot_blackbox.cli.format_duration` | دالة |
| `يربيلوت_بلاكبوكس_كلي_فورمات_رقم` | `airpilot_blackbox.cli.format_number` | دالة |
| `يربيلوت_بلاكبوكس_كلي_فورمات_كوست` | `airpilot_blackbox.cli.format_cost` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ماك_جسون_سيرياليزابل` | `airpilot_blackbox.cli.make_json_serializable` | دالة |
| `يربيلوت_بلاكبوكس_كلي_ميرج_إحصاءات_اند_كوستس` | `airpilot_blackbox.cli.merge_stats_and_costs` | دالة |
| `يربيلوت_بلاكبوكس_كلي_مين` | `airpilot_blackbox.cli.main` | دالة |
| `يربيلوت_بلاكبوكس_كلي_هاندل_دوكير_اناليسيس_راو` | `airpilot_blackbox.cli.handle_docker_analysis_raw` | دالة |
| `يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير_ليتيلم_URL` | `airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher.LITELLM_URL` | ثابت |
