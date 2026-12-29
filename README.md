Last updated: 2026-12-17

# مكتبة tinycss للغة APL

مكتبة tinycss للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tinycss`.

## التثبيت

```
عمار مكتبة تحميل tinycss
```

أو من داخل مشروعك:

```apl
استورد tinycss
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tinycss`، فلازم تكون متسطبة:

```
pip install tinycss
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 62، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تينيكس_باج_3_CSS_باج_3_بارسير` | `tinycss.page3.CSSPage3Parser` | دالة |
| `تينيكس_باج_3_CSS_باج_3_بارسير_بارس_باج_سيليكتور` | `tinycss.page3.CSSPage3Parser.parse_page_selector` | دالة |
| `تينيكس_باج_3_CSS_باج_3_بارسير_بارس_عند_رول` | `tinycss.page3.CSSPage3Parser.parse_at_rule` | دالة |
| `تينيكس_باج_3_مارجين_رول` | `tinycss.page3.MarginRule` | دالة |
| `تينيكس_بارسينج_احذف_وهيتيسباك` | `tinycss.parsing.remove_whitespace` | دالة |
| `تينيكس_بارسينج_بارس_خطأ` | `tinycss.parsing.ParseError` | دالة |
| `تينيكس_بارسينج_ستريب_وهيتيسباك` | `tinycss.parsing.strip_whitespace` | دالة |
| `تينيكس_بارسينج_فاليدات_أي` | `tinycss.parsing.validate_any` | دالة |
| `تينيكس_بارسينج_فاليدات_بلوك` | `tinycss.parsing.validate_block` | دالة |
| `تينيكس_بارسينج_فاليدات_قيمة` | `tinycss.parsing.validate_value` | دالة |
| `تينيكس_بارسينج_قسّم_عند_فاصلة` | `tinycss.parsing.split_on_comma` | دالة |
| `تينيكس_توكين_بيانات_توكين` | `tinycss.token_data.Token` | دالة |
| `تينيكس_توكين_بيانات_توكين_اس_كس` | `tinycss.token_data.Token.as_css` | دالة |
| `تينيكس_توكين_بيانات_توكين_قائمة` | `tinycss.token_data.TokenList` | دالة |
| `تينيكس_توكين_بيانات_توكين_قائمة_اس_كس` | `tinycss.token_data.TokenList.as_css` | دالة |
| `تينيكس_توكين_بيانات_فونكتيون_توكين` | `tinycss.token_data.FunctionToken` | دالة |
| `تينيكس_توكين_بيانات_كونتينير_توكين` | `tinycss.token_data.ContainerToken` | دالة |
| `تينيكس_توكين_بيانات_كونتينير_توكين_اس_كس` | `tinycss.token_data.ContainerToken.as_css` | دالة |
| `تينيكس_توكينيزير_توكينيز_فلات` | `tinycss.tokenizer.tokenize_flat` | دالة |
| `تينيكس_توكينيزير_توكينيز_مجمّع` | `tinycss.tokenizer.tokenize_grouped` | دالة |
| `تينيكس_توكينيزير_ريجراوب` | `tinycss.tokenizer.regroup` | دالة |
| `تينيكس_ديكودينج_تري_ينكودينج` | `tinycss.decoding.try_encoding` | دالة |
| `تينيكس_ديكودينج_ديكود` | `tinycss.decoding.decode` | دالة |
| `تينيكس_ديكودينج_سليسير` | `tinycss.decoding.Slicer` | دالة |
| `تينيكس_ديكودينج_هيكس_2_ري` | `tinycss.decoding.hex2re` | دالة |
| `تينيكس_فونتس_3_CSS_فونتس_3_بارسير` | `tinycss.fonts3.CSSFonts3Parser` | دالة |
| `تينيكس_فونتس_3_CSS_فونتس_3_بارسير_بارس_عند_رول` | `tinycss.fonts3.CSSFonts3Parser.parse_at_rule` | دالة |
| `تينيكس_فونتس_3_CSS_فونتس_3_بارسير_بارس_فونت_فيتور_قيم_فاميلي_ناميس` | `tinycss.fonts3.CSSFonts3Parser.parse_font_feature_values_family_names` | دالة |
| `تينيكس_فونتس_3_فونت_فاك_رول` | `tinycss.fonts3.FontFaceRule` | دالة |
| `تينيكس_فونتس_3_فونت_فيتور_رول` | `tinycss.fonts3.FontFeatureRule` | دالة |
| `تينيكس_فونتس_3_فونت_فيتور_قيم_رول` | `tinycss.fonts3.FontFeatureValuesRule` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير` | `tinycss.css21.CSS21Parser` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_اقرأ_عند_رول` | `tinycss.css21.CSS21Parser.read_at_rule` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_باج_سيليكتور` | `tinycss.css21.CSS21Parser.parse_page_selector` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ديكلاراتيون` | `tinycss.css21.CSS21Parser.parse_declaration` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ديكلاراتيون_قائمة` | `tinycss.css21.CSS21Parser.parse_declaration_list` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ديكلاراتيونس_اند_عند_روليس` | `tinycss.css21.CSS21Parser.parse_declarations_and_at_rules` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_روليس` | `tinycss.css21.CSS21Parser.parse_rules` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_روليسيت` | `tinycss.css21.CSS21Parser.parse_ruleset` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ستيل_اتر` | `tinycss.css21.CSS21Parser.parse_style_attr` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ستيليشيت` | `tinycss.css21.CSS21Parser.parse_stylesheet` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ستيليشيت_بايتات` | `tinycss.css21.CSS21Parser.parse_stylesheet_bytes` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ستيليشيت_ملف` | `tinycss.css21.CSS21Parser.parse_stylesheet_file` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_عند_رول` | `tinycss.css21.CSS21Parser.parse_at_rule` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_قيمة_بريوريتي` | `tinycss.css21.CSS21Parser.parse_value_priority` | دالة |
| `تينيكس_كس_21_CSS_21_بارسير_بارس_ميديا` | `tinycss.css21.CSS21Parser.parse_media` | دالة |
| `تينيكس_كس_21_باج_رول` | `tinycss.css21.PageRule` | دالة |
| `تينيكس_كس_21_ديكلاراتيون` | `tinycss.css21.Declaration` | دالة |
| `تينيكس_كس_21_رول_ضبط` | `tinycss.css21.RuleSet` | دالة |
| `تينيكس_كس_21_ستيليشيت` | `tinycss.css21.Stylesheet` | دالة |
| `تينيكس_كس_21_عند_رول` | `tinycss.css21.AtRule` | دالة |
| `تينيكس_كس_21_ميديا_رول` | `tinycss.css21.MediaRule` | دالة |
| `تينيكس_كس_21_يمبورت_رول` | `tinycss.css21.ImportRule` | دالة |
| `تينيكس_كولور_3_RGBA` | `tinycss.color3.RGBA` | دالة |
| `تينيكس_كولور_3_بارس_الفا` | `tinycss.color3.parse_alpha` | دالة |
| `تينيكس_كولور_3_بارس_رجب` | `tinycss.color3.parse_rgb` | دالة |
| `تينيكس_كولور_3_بارس_فاصلة_سيباراتيد` | `tinycss.color3.parse_comma_separated` | دالة |
| `تينيكس_كولور_3_بارس_كولور` | `tinycss.color3.parse_color` | دالة |
| `تينيكس_كولور_3_بارس_كولور_نص` | `tinycss.color3.parse_color_string` | دالة |
| `تينيكس_كولور_3_بارس_هسل` | `tinycss.color3.parse_hsl` | دالة |
| `تينيكس_كولور_3_هسل_إلى_رجب` | `tinycss.color3.hsl_to_rgb` | دالة |
| `تينيكس_ماك_بارسير` | `tinycss.make_parser` | دالة |
| `تينيكس_توكين_بيانات_توكينس` | `tinycss.token_data.TOKENS` | ثابت |
| `تينيكس_توكين_بيانات_ماكروس` | `tinycss.token_data.MACROS` | ثابت |
| `تينيكس_فيرسيون` | `tinycss.VERSION` | ثابت |
| `تينيكس_فيرسيون_فيرسيون` | `tinycss.version.VERSION` | ثابت |
