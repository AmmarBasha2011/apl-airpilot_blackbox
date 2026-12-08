"""مولّد تلقائياً — مكتبة airpilot_blackbox لـ APL.

مكتبة airpilot_blackbox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية airpilot_blackbox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIRPILOT_BLACKBOX_FUNCS = {
    "يربيلوت_بلاكبوكس_اناليتيكس_اناليز_تول_وساج": "airpilot_blackbox.analytics.analyze_tool_usage",
    "يربيلوت_بلاكبوكس_اناليتيكس_كالكولات_ذاكرة_مؤقتة_ميتريكس": "airpilot_blackbox.analytics.calculate_cache_metrics",
    "يربيلوت_بلاكبوكس_اناليتيكس_كالكولات_ريسبونس_تيميس": "airpilot_blackbox.analytics.calculate_response_times",
    "يربيلوت_بلاكبوكس_بارسير_وساج_بارسير": "airpilot_blackbox.parser.UsageParser",
    "يربيلوت_بلاكبوكس_بارسير_وساج_بارسير_بارس_كل_لوجس": "airpilot_blackbox.parser.UsageParser.parse_all_logs",
    "يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير": "airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher",
    "يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير_جلب_موديل_بريسينج": "airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher.get_model_pricing",
    "يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير_فيتش_بريسينج": "airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher.fetch_pricing",
    "يربيلوت_بلاكبوكس_بريسينج_فيتشير_موديل_بريسينج": "airpilot_blackbox.pricing_fetcher.ModelPricing",
    "يربيلوت_بلاكبوكس_بريسينج_فيتشير_موديل_بريسينج_إلى_ميليون_توكين_كوستس": "airpilot_blackbox.pricing_fetcher.ModelPricing.to_million_token_costs",
    "يربيلوت_بلاكبوكس_بريسينج_كوست_كالكولاتور": "airpilot_blackbox.pricing.CostCalculator",
    "يربيلوت_بلاكبوكس_بريسينج_كوست_كالكولاتور_كالكولات_كوستس": "airpilot_blackbox.pricing.CostCalculator.calculate_costs",
    "يربيلوت_بلاكبوكس_بريسينج_نورماليز_موديل_اسم": "airpilot_blackbox.pricing.normalize_model_name",
    "يربيلوت_بلاكبوكس_كلي_اناليز_كلاود_دير_راو": "airpilot_blackbox.cli.analyze_claude_dir_raw",
    "يربيلوت_بلاكبوكس_كلي_اناليز_يمبل": "airpilot_blackbox.cli.analyze_impl",
    "يربيلوت_بلاكبوكس_كلي_بارس_كل_فيليس_جلوبالي": "airpilot_blackbox.cli.parse_all_files_globally",
    "يربيلوت_بلاكبوكس_كلي_بروسيس_ينتري_جلوبال": "airpilot_blackbox.cli.process_entry_global",
    "يربيلوت_بلاكبوكس_كلي_جد_دوكير_كلاود_ديرس": "airpilot_blackbox.cli.find_docker_claude_dirs",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_تول_وساج": "airpilot_blackbox.cli.display_tool_usage",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_ديلي_بريكدون": "airpilot_blackbox.cli.display_daily_breakdown",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_ذاكرة_مؤقتة_اناليتيكس": "airpilot_blackbox.cli.display_cache_analytics",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_ريسبونس_وقت_اناليسيس": "airpilot_blackbox.cli.display_response_time_analysis",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_ريسولتس": "airpilot_blackbox.cli.display_results",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_سيسيون_بريكدون": "airpilot_blackbox.cli.display_session_breakdown",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_موديل_بريكدون": "airpilot_blackbox.cli.display_model_breakdown",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_وفيرال_إحصاءات": "airpilot_blackbox.cli.display_overall_stats",
    "يربيلوت_بلاكبوكس_كلي_ديسبلي_ينهانسيد_تول_وساج": "airpilot_blackbox.cli.display_enhanced_tool_usage",
    "يربيلوت_بلاكبوكس_كلي_ريتش_كونتيكست": "airpilot_blackbox.cli.RichContext",
    "يربيلوت_بلاكبوكس_كلي_ريتش_كونتيكست_جلب_هيلب": "airpilot_blackbox.cli.RichContext.get_help",
    "يربيلوت_بلاكبوكس_كلي_ريتش_هيلب_فورماتير": "airpilot_blackbox.cli.RichHelpFormatter",
    "يربيلوت_بلاكبوكس_كلي_ريتش_هيلب_فورماتير_فورمات_هيلب": "airpilot_blackbox.cli.RichHelpFormatter.format_help",
    "يربيلوت_بلاكبوكس_كلي_شو_فيرسيون": "airpilot_blackbox.cli.show_version",
    "يربيلوت_بلاكبوكس_كلي_شو_هيلب": "airpilot_blackbox.cli.show_help",
    "يربيلوت_بلاكبوكس_كلي_فورمات_دوراتيون": "airpilot_blackbox.cli.format_duration",
    "يربيلوت_بلاكبوكس_كلي_فورمات_رقم": "airpilot_blackbox.cli.format_number",
    "يربيلوت_بلاكبوكس_كلي_فورمات_كوست": "airpilot_blackbox.cli.format_cost",
    "يربيلوت_بلاكبوكس_كلي_ماك_جسون_سيرياليزابل": "airpilot_blackbox.cli.make_json_serializable",
    "يربيلوت_بلاكبوكس_كلي_ميرج_إحصاءات_اند_كوستس": "airpilot_blackbox.cli.merge_stats_and_costs",
    "يربيلوت_بلاكبوكس_كلي_مين": "airpilot_blackbox.cli.main",
    "يربيلوت_بلاكبوكس_كلي_هاندل_دوكير_اناليسيس_راو": "airpilot_blackbox.cli.handle_docker_analysis_raw",
}

AIRPILOT_BLACKBOX_CONSTS = {
    "يربيلوت_بلاكبوكس_بريسينج_فيتشير_ليت_LLM_بريسينج_فيتشير_ليتيلم_URL": "airpilot_blackbox.pricing_fetcher.LiteLLMPricingFetcher.LITELLM_URL",
}

IMPORT_MODULES = ['airpilot_blackbox', 'airpilot_blackbox.analytics', 'airpilot_blackbox.cli', 'airpilot_blackbox.parser', 'airpilot_blackbox.pricing', 'airpilot_blackbox.pricing_fetcher']
IMPORT_CHECK = r"(?<![\w.])(?:airpilot_blackbox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIRPILOT_BLACKBOX_HELP = [
    "# airpilot_blackbox - مكتبة airpilot_blackbox للغة APL",
]

_AIRPILOT_BLACKBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _airpilot_blackbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIRPILOT_BLACKBOX_CONSTS:
        return AIRPILOT_BLACKBOX_CONSTS[word]
    if word in AIRPILOT_BLACKBOX_FUNCS:
        return AIRPILOT_BLACKBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIRPILOT_BLACKBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIRPILOT_BLACKBOX_TOKEN.sub(_airpilot_blackbox_replace, text)
