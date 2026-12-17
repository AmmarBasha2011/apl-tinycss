"""مولّد تلقائياً — مكتبة tinycss لـ APL.

مكتبة tinycss للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tinycss، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TINYCSS_FUNCS = {
    "تينيكس_باج_3_CSS_باج_3_بارسير": "tinycss.page3.CSSPage3Parser",
    "تينيكس_باج_3_CSS_باج_3_بارسير_بارس_باج_سيليكتور": "tinycss.page3.CSSPage3Parser.parse_page_selector",
    "تينيكس_باج_3_CSS_باج_3_بارسير_بارس_عند_رول": "tinycss.page3.CSSPage3Parser.parse_at_rule",
    "تينيكس_باج_3_مارجين_رول": "tinycss.page3.MarginRule",
    "تينيكس_بارسينج_احذف_وهيتيسباك": "tinycss.parsing.remove_whitespace",
    "تينيكس_بارسينج_بارس_خطأ": "tinycss.parsing.ParseError",
    "تينيكس_بارسينج_ستريب_وهيتيسباك": "tinycss.parsing.strip_whitespace",
    "تينيكس_بارسينج_فاليدات_أي": "tinycss.parsing.validate_any",
    "تينيكس_بارسينج_فاليدات_بلوك": "tinycss.parsing.validate_block",
    "تينيكس_بارسينج_فاليدات_قيمة": "tinycss.parsing.validate_value",
    "تينيكس_بارسينج_قسّم_عند_فاصلة": "tinycss.parsing.split_on_comma",
    "تينيكس_توكين_بيانات_توكين": "tinycss.token_data.Token",
    "تينيكس_توكين_بيانات_توكين_اس_كس": "tinycss.token_data.Token.as_css",
    "تينيكس_توكين_بيانات_توكين_قائمة": "tinycss.token_data.TokenList",
    "تينيكس_توكين_بيانات_توكين_قائمة_اس_كس": "tinycss.token_data.TokenList.as_css",
    "تينيكس_توكين_بيانات_فونكتيون_توكين": "tinycss.token_data.FunctionToken",
    "تينيكس_توكين_بيانات_كونتينير_توكين": "tinycss.token_data.ContainerToken",
    "تينيكس_توكين_بيانات_كونتينير_توكين_اس_كس": "tinycss.token_data.ContainerToken.as_css",
    "تينيكس_توكينيزير_توكينيز_فلات": "tinycss.tokenizer.tokenize_flat",
    "تينيكس_توكينيزير_توكينيز_مجمّع": "tinycss.tokenizer.tokenize_grouped",
    "تينيكس_توكينيزير_ريجراوب": "tinycss.tokenizer.regroup",
    "تينيكس_ديكودينج_تري_ينكودينج": "tinycss.decoding.try_encoding",
    "تينيكس_ديكودينج_ديكود": "tinycss.decoding.decode",
    "تينيكس_ديكودينج_سليسير": "tinycss.decoding.Slicer",
    "تينيكس_ديكودينج_هيكس_2_ري": "tinycss.decoding.hex2re",
    "تينيكس_فونتس_3_CSS_فونتس_3_بارسير": "tinycss.fonts3.CSSFonts3Parser",
    "تينيكس_فونتس_3_CSS_فونتس_3_بارسير_بارس_عند_رول": "tinycss.fonts3.CSSFonts3Parser.parse_at_rule",
    "تينيكس_فونتس_3_CSS_فونتس_3_بارسير_بارس_فونت_فيتور_قيم_فاميلي_ناميس": "tinycss.fonts3.CSSFonts3Parser.parse_font_feature_values_family_names",
    "تينيكس_فونتس_3_فونت_فاك_رول": "tinycss.fonts3.FontFaceRule",
    "تينيكس_فونتس_3_فونت_فيتور_رول": "tinycss.fonts3.FontFeatureRule",
    "تينيكس_فونتس_3_فونت_فيتور_قيم_رول": "tinycss.fonts3.FontFeatureValuesRule",
    "تينيكس_كس_21_CSS_21_بارسير": "tinycss.css21.CSS21Parser",
    "تينيكس_كس_21_CSS_21_بارسير_اقرأ_عند_رول": "tinycss.css21.CSS21Parser.read_at_rule",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_باج_سيليكتور": "tinycss.css21.CSS21Parser.parse_page_selector",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ديكلاراتيون": "tinycss.css21.CSS21Parser.parse_declaration",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ديكلاراتيون_قائمة": "tinycss.css21.CSS21Parser.parse_declaration_list",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ديكلاراتيونس_اند_عند_روليس": "tinycss.css21.CSS21Parser.parse_declarations_and_at_rules",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_روليس": "tinycss.css21.CSS21Parser.parse_rules",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_روليسيت": "tinycss.css21.CSS21Parser.parse_ruleset",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ستيل_اتر": "tinycss.css21.CSS21Parser.parse_style_attr",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ستيليشيت": "tinycss.css21.CSS21Parser.parse_stylesheet",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ستيليشيت_بايتات": "tinycss.css21.CSS21Parser.parse_stylesheet_bytes",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ستيليشيت_ملف": "tinycss.css21.CSS21Parser.parse_stylesheet_file",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_عند_رول": "tinycss.css21.CSS21Parser.parse_at_rule",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_قيمة_بريوريتي": "tinycss.css21.CSS21Parser.parse_value_priority",
    "تينيكس_كس_21_CSS_21_بارسير_بارس_ميديا": "tinycss.css21.CSS21Parser.parse_media",
    "تينيكس_كس_21_باج_رول": "tinycss.css21.PageRule",
    "تينيكس_كس_21_ديكلاراتيون": "tinycss.css21.Declaration",
    "تينيكس_كس_21_رول_ضبط": "tinycss.css21.RuleSet",
    "تينيكس_كس_21_ستيليشيت": "tinycss.css21.Stylesheet",
    "تينيكس_كس_21_عند_رول": "tinycss.css21.AtRule",
    "تينيكس_كس_21_ميديا_رول": "tinycss.css21.MediaRule",
    "تينيكس_كس_21_يمبورت_رول": "tinycss.css21.ImportRule",
    "تينيكس_كولور_3_RGBA": "tinycss.color3.RGBA",
    "تينيكس_كولور_3_بارس_الفا": "tinycss.color3.parse_alpha",
    "تينيكس_كولور_3_بارس_رجب": "tinycss.color3.parse_rgb",
    "تينيكس_كولور_3_بارس_فاصلة_سيباراتيد": "tinycss.color3.parse_comma_separated",
    "تينيكس_كولور_3_بارس_كولور": "tinycss.color3.parse_color",
    "تينيكس_كولور_3_بارس_كولور_نص": "tinycss.color3.parse_color_string",
    "تينيكس_كولور_3_بارس_هسل": "tinycss.color3.parse_hsl",
    "تينيكس_كولور_3_هسل_إلى_رجب": "tinycss.color3.hsl_to_rgb",
    "تينيكس_ماك_بارسير": "tinycss.make_parser",
}

TINYCSS_CONSTS = {
    "تينيكس_توكين_بيانات_توكينس": "tinycss.token_data.TOKENS",
    "تينيكس_توكين_بيانات_ماكروس": "tinycss.token_data.MACROS",
    "تينيكس_فيرسيون": "tinycss.VERSION",
    "تينيكس_فيرسيون_فيرسيون": "tinycss.version.VERSION",
}

IMPORT_MODULES = ['tinycss', 'tinycss.color3', 'tinycss.css21', 'tinycss.decoding', 'tinycss.fonts3', 'tinycss.page3', 'tinycss.parsing', 'tinycss.token_data', 'tinycss.tokenizer', 'tinycss.version']
IMPORT_CHECK = r"(?<![\w.])(?:tinycss)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TINYCSS_HELP = [
    "# tinycss - مكتبة tinycss للغة APL",
]

_TINYCSS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tinycss_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TINYCSS_CONSTS:
        return TINYCSS_CONSTS[word]
    if word in TINYCSS_FUNCS:
        return TINYCSS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TINYCSS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TINYCSS_TOKEN.sub(_tinycss_replace, text)
