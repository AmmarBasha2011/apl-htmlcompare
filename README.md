# مكتبة htmlcompare للغة APL

مكتبة htmlcompare للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `htmlcompare`.

## التثبيت

```
عمار مكتبة تحميل htmlcompare
```

أو من داخل مشروعك:

```apl
استورد htmlcompare
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `htmlcompare`، فلازم تكون متسطبة:

```
pip install HTMLCompare
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتملكومبار_بارسير_بارس_هتمل` | `htmlcompare.parser.parse_html` | دالة |
| `هتملكومبار_تيستوتيلس_اسيرت_ديفيرينت_هتمل` | `htmlcompare.testutils.assert_different_html` | دالة |
| `هتملكومبار_تيستوتيلس_اسيرت_سام_هتمل` | `htmlcompare.testutils.assert_same_html` | دالة |
| `هتملكومبار_خيارات_كومبار_خيارات` | `htmlcompare.options.CompareOptions` | دالة |
| `هتملكومبار_كلي_هتملكومبار_كلي` | `htmlcompare.cli.htmlcompare_cli` | دالة |
| `هتملكومبار_كومبار_كس_كومبار_ستيليشيت` | `htmlcompare.compare_css.compare_stylesheet` | دالة |
| `هتملكومبار_كومبار_كس_كومبار_كس` | `htmlcompare.compare_css.compare_css` | دالة |
| `هتملكومبار_كومبار_كس_نورماليز_ستيليشيت` | `htmlcompare.compare_css.normalize_stylesheet` | دالة |
| `هتملكومبار_كومبار_كس_نورماليز_كس` | `htmlcompare.compare_css.normalize_css` | دالة |
| `هتملكومبار_كومبار_كس_هل_سيباراتور` | `htmlcompare.compare_css.is_separator` | دالة |
| `هتملكومبار_كومبار_كس_هل_وهيتيسباك` | `htmlcompare.compare_css.is_whitespace` | دالة |
| `هتملكومبار_كومبار_كومبار_هتمل` | `htmlcompare.compare.compare_html` | دالة |
| `هتملكومبار_نتيجة_فرق` | `htmlcompare.result.Difference` | دالة |
| `هتملكومبار_نتيجة_فرق_نوع` | `htmlcompare.result.DifferenceType` | دالة |
| `هتملكومبار_نتيجة_كومباريسون_نتيجة` | `htmlcompare.result.ComparisonResult` | دالة |
| `هتملكومبار_نوديس_دوكتيب` | `htmlcompare.nodes.Doctype` | دالة |
| `هتملكومبار_نوديس_دوكومينت` | `htmlcompare.nodes.Document` | دالة |
| `هتملكومبار_نوديس_كومينت` | `htmlcompare.nodes.Comment` | دالة |
| `هتملكومبار_نوديس_كونديتيونال_كومينت` | `htmlcompare.nodes.ConditionalComment` | دالة |
| `هتملكومبار_نوديس_كونديتيونال_كومينت_ماركير` | `htmlcompare.nodes.ConditionalCommentMarker` | دالة |
| `هتملكومبار_نوديس_نص_نود` | `htmlcompare.nodes.TextNode` | دالة |
| `هتملكومبار_نوديس_يليمينت` | `htmlcompare.nodes.Element` | دالة |
| `هتملكومبار_نورماليز_نورماليز_تري` | `htmlcompare.normalize.normalize_tree` | دالة |
| `هتملكومبار_يليمينتس_هل_اتوميك_ينلين_يليمينت` | `htmlcompare.elements.is_atomic_inline_element` | دالة |
| `هتملكومبار_يليمينتس_هل_بريفورماتيد_يليمينت` | `htmlcompare.elements.is_preformatted_element` | دالة |
| `هتملكومبار_يليمينتس_هل_بلوك_يليمينت` | `htmlcompare.elements.is_block_element` | دالة |
| `هتملكومبار_يليمينتس_هل_سيلف_كلوسينج_سيجنيفيكانت` | `htmlcompare.elements.is_self_closing_significant` | دالة |
| `هتملكومبار_يليمينتس_هل_فورسيد_سطر_بريك` | `htmlcompare.elements.is_forced_line_break` | دالة |
| `هتملكومبار_يليمينتس_هل_ينلين_يليمينت` | `htmlcompare.elements.is_inline_element` | دالة |
