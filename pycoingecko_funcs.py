"""مولّد تلقائياً — مكتبة pycoingecko لـ APL.

مكتبة pycoingecko للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycoingecko، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCOINGECKO_FUNCS = {
    "بيكوينجيكو_ابي_كوين_جيكو_API": "pycoingecko.api.CoinGeckoAPI",
    "بيكوينجيكو_ابي_كوين_جيكو_API_بينج": "pycoingecko.api.CoinGeckoAPI.ping",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_اسيت_بلاتفورم_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_asset_platform_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_اسيت_بلاتفورمس": "pycoingecko.api.CoinGeckoAPI.get_asset_platforms",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_بريك": "pycoingecko.api.CoinGeckoAPI.get_price",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_توكين_بريك": "pycoingecko.api.CoinGeckoAPI.get_token_price",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_جلوبال": "pycoingecko.api.CoinGeckoAPI.get_global",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_جلوبال_ديسينتراليزيد_فينانك_ديفي": "pycoingecko.api.CoinGeckoAPI.get_global_decentralized_finance_defi",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_جلوبال_ماركيت_كاب_تشارت": "pycoingecko.api.CoinGeckoAPI.get_global_market_cap_chart",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_ديريفاتيفيس": "pycoingecko.api.CoinGeckoAPI.get_derivatives",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_ديريفاتيفيس_يكستشانجيس": "pycoingecko.api.CoinGeckoAPI.get_derivatives_exchanges",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_ديريفاتيفيس_يكستشانجيس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_derivatives_exchanges_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_ديريفاتيفيس_يكستشانجيس_قائمة": "pycoingecko.api.CoinGeckoAPI.get_derivatives_exchanges_list",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_سوبورتيد_فس_كورينسيس": "pycoingecko.api.CoinGeckoAPI.get_supported_vs_currencies",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_سيرتش_تريندينج": "pycoingecko.api.CoinGeckoAPI.get_search_trending",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كومبانيس_بوبليك_تريسوري_حسب_كوين_يد": "pycoingecko.api.CoinGeckoAPI.get_companies_public_treasury_by_coin_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_إجمالي_سوبلي_تشارت": "pycoingecko.api.CoinGeckoAPI.get_coin_total_supply_chart",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_إجمالي_سوبلي_تشارت_مدى": "pycoingecko.api.CoinGeckoAPI.get_coin_total_supply_chart_range",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_توب_جينيرس_لوسيرس": "pycoingecko.api.CoinGeckoAPI.get_coin_top_gainers_losers",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_تيكير_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_ticker_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_سيركولاتينج_سوبلي_تشارت": "pycoingecko.api.CoinGeckoAPI.get_coin_circulating_supply_chart",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_سيركولاتينج_سوبلي_تشارت_مدى": "pycoingecko.api.CoinGeckoAPI.get_coin_circulating_supply_chart_range",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_ماركيت_تشارت_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_market_chart_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_ماركيت_تشارت_فروم_كونتراكت_ادريس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_market_chart_from_contract_address_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_ماركيت_تشارت_مدى_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_market_chart_range_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_ماركيت_تشارت_مدى_فروم_كونتراكت_ادريس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_market_chart_range_from_contract_address_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_معلومات_فروم_كونتراكت_ادريس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_info_from_contract_address_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_هيستوري_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_history_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_وهلك_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_coin_ohlc_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوين_وهلك_حسب_يد_مدى": "pycoingecko.api.CoinGeckoAPI.get_coin_ohlc_by_id_range",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوينس": "pycoingecko.api.CoinGeckoAPI.get_coins",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوينس_قائمة": "pycoingecko.api.CoinGeckoAPI.get_coins_list",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوينس_قائمة_جديد": "pycoingecko.api.CoinGeckoAPI.get_coins_list_new",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوينس_كاتيجوريس": "pycoingecko.api.CoinGeckoAPI.get_coins_categories",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوينس_كاتيجوريس_قائمة": "pycoingecko.api.CoinGeckoAPI.get_coins_categories_list",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_كوينس_ماركيتس": "pycoingecko.api.CoinGeckoAPI.get_coins_markets",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_نتفس_ماركيت_تشارت_حسب_اسيت_بلاتفورم_يد_اند_كونتراكت_ادريس": "pycoingecko.api.CoinGeckoAPI.get_ntfs_market_chart_by_asset_platform_id_and_contract_address",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_نفتس_تيكيرس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_nfts_tickers_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_نفتس_حسب_اسيت_بلاتفورم_يد_اند_كونتراكت_ادريس": "pycoingecko.api.CoinGeckoAPI.get_nfts_by_asset_platform_id_and_contract_address",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_نفتس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_nfts_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_نفتس_قائمة": "pycoingecko.api.CoinGeckoAPI.get_nfts_list",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_نفتس_ماركيت_تشارت_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_nfts_market_chart_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_نفتس_ماركيتس": "pycoingecko.api.CoinGeckoAPI.get_nfts_markets",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_يكستشانج_راتيس": "pycoingecko.api.CoinGeckoAPI.get_exchange_rates",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_يكستشانجيس_تيكيرس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_exchanges_tickers_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_يكستشانجيس_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_exchanges_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_يكستشانجيس_فولوم_تشارت_حسب_يد": "pycoingecko.api.CoinGeckoAPI.get_exchanges_volume_chart_by_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_يكستشانجيس_فولوم_تشارت_حسب_يد_ويثين_وقت_مدى": "pycoingecko.api.CoinGeckoAPI.get_exchanges_volume_chart_by_id_within_time_range",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_يكستشانجيس_قائمة": "pycoingecko.api.CoinGeckoAPI.get_exchanges_list",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_يكستشانجيس_يد_اسم_قائمة": "pycoingecko.api.CoinGeckoAPI.get_exchanges_id_name_list",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_ينديكسيس": "pycoingecko.api.CoinGeckoAPI.get_indexes",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_ينديكسيس_حسب_ماركيت_يد_اند_فهرس_يد": "pycoingecko.api.CoinGeckoAPI.get_indexes_by_market_id_and_index_id",
    "بيكوينجيكو_ابي_كوين_جيكو_API_جلب_ينديكسيس_قائمة": "pycoingecko.api.CoinGeckoAPI.get_indexes_list",
    "بيكوينجيكو_ابي_كوين_جيكو_API_سيرتش": "pycoingecko.api.CoinGeckoAPI.search",
    "بيكوينجيكو_ابي_كوين_جيكو_API_مفتاح": "pycoingecko.api.CoinGeckoAPI.key",
    "بيكوينجيكو_وتيلس_ارج_بريبروسيسينج": "pycoingecko.utils.arg_preprocessing",
    "بيكوينجيكو_وتيلس_جلب_فاصلة_سيباراتيد_قيم": "pycoingecko.utils.get_comma_separated_values",
    "بيكوينجيكو_وتيلس_فونك_ارجس_بريبروسيسينج": "pycoingecko.utils.func_args_preprocessing",
}

PYCOINGECKO_CONSTS = {
}

IMPORT_MODULES = ['pycoingecko', 'pycoingecko.api', 'pycoingecko.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pycoingecko)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCOINGECKO_HELP = [
    "# pycoingecko - مكتبة pycoingecko للغة APL",
]

_PYCOINGECKO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycoingecko_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCOINGECKO_CONSTS:
        return PYCOINGECKO_CONSTS[word]
    if word in PYCOINGECKO_FUNCS:
        return PYCOINGECKO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCOINGECKO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCOINGECKO_TOKEN.sub(_pycoingecko_replace, text)
