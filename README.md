Last updated: 2026-12-29

# مكتبة bunsetsu للغة APL

مكتبة bunsetsu للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bunsetsu`.

## التثبيت

```
عمار مكتبة تحميل bunsetsu
```

أو من داخل مشروعك:

```apl
استورد bunsetsu
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bunsetsu`، فلازم تكون متسطبة:

```
pip install bunsetsu
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 28، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_تشونكير_أساس_تشونكير` | `bunsetsu.chunker.BaseChunker` | دالة |
| `مكتبة_تشونكير_أساس_تشونكير_تكرار_تشونكس` | `bunsetsu.chunker.BaseChunker.iter_chunks` | دالة |
| `مكتبة_تشونكير_أساس_تشونكير_مقطع` | `bunsetsu.chunker.BaseChunker.chunk` | دالة |
| `مكتبة_تشونكير_ثابت_حجم_تشونكير` | `bunsetsu.chunker.FixedSizeChunker` | دالة |
| `مكتبة_تشونكير_ثابت_حجم_تشونكير_مقطع` | `bunsetsu.chunker.FixedSizeChunker.chunk` | دالة |
| `مكتبة_تشونكير_ريكورسيف_تشونكير` | `bunsetsu.chunker.RecursiveChunker` | دالة |
| `مكتبة_تشونكير_ريكورسيف_تشونكير_مقطع` | `bunsetsu.chunker.RecursiveChunker.chunk` | دالة |
| `مكتبة_تشونكير_سيمانتيك_تشونكير` | `bunsetsu.chunker.SemanticChunker` | دالة |
| `مكتبة_تشونكير_سيمانتيك_تشونكير_مقطع` | `bunsetsu.chunker.SemanticChunker.chunk` | دالة |
| `مكتبة_تشونكير_مقطع` | `bunsetsu.chunker.Chunk` | دالة |
| `مكتبة_تشونكير_مقطع_نص` | `bunsetsu.chunker.chunk_text` | دالة |
| `مكتبة_توكينيزير_أساس_توكينيزير` | `bunsetsu.tokenizer.BaseTokenizer` | دالة |
| `مكتبة_توكينيزير_أساس_توكينيزير_تكرار_توكينس` | `bunsetsu.tokenizer.BaseTokenizer.iter_tokens` | دالة |
| `مكتبة_توكينيزير_أساس_توكينيزير_توكينيز` | `bunsetsu.tokenizer.BaseTokenizer.tokenize` | دالة |
| `مكتبة_توكينيزير_توكين` | `bunsetsu.tokenizer.Token` | دالة |
| `مكتبة_توكينيزير_توكين_نوع` | `bunsetsu.tokenizer.TokenType` | دالة |
| `مكتبة_توكينيزير_جلب_توكينيزير` | `bunsetsu.tokenizer.get_tokenizer` | دالة |
| `مكتبة_توكينيزير_سوداتشي_توكينيزير` | `bunsetsu.tokenizer.SudachiTokenizer` | دالة |
| `مكتبة_توكينيزير_سوداتشي_توكينيزير_توكينيز` | `bunsetsu.tokenizer.SudachiTokenizer.tokenize` | دالة |
| `مكتبة_توكينيزير_سيمبل_توكينيزير` | `bunsetsu.tokenizer.SimpleTokenizer` | دالة |
| `مكتبة_توكينيزير_سيمبل_توكينيزير_توكينيز` | `bunsetsu.tokenizer.SimpleTokenizer.tokenize` | دالة |
| `مكتبة_توكينيزير_مي_كاب_توكينيزير` | `bunsetsu.tokenizer.MeCabTokenizer` | دالة |
| `مكتبة_توكينيزير_مي_كاب_توكينيزير_توكينيز` | `bunsetsu.tokenizer.MeCabTokenizer.tokenize` | دالة |
| `مكتبة_ينتيجراتيونس_لاما_فهرس_نود_بارسير` | `bunsetsu.integrations.LlamaIndexNodeParser` | دالة |
| `مكتبة_ينتيجراتيونس_لاما_فهرس_نود_بارسير_جلب_نوديس_فروم_دوكومينتس` | `bunsetsu.integrations.LlamaIndexNodeParser.get_nodes_from_documents` | دالة |
| `مكتبة_ينتيجراتيونس_لانج_سلسلة_نص_سبليتير` | `bunsetsu.integrations.LangChainTextSplitter` | دالة |
| `مكتبة_ينتيجراتيونس_لانج_سلسلة_نص_سبليتير_قسّم_دوكومينتس` | `bunsetsu.integrations.LangChainTextSplitter.split_documents` | دالة |
| `مكتبة_ينتيجراتيونس_لانج_سلسلة_نص_سبليتير_قسّم_نص` | `bunsetsu.integrations.LangChainTextSplitter.split_text` | دالة |
| `مكتبة_توكينيزير_توكين_نوع_NOUN` | `bunsetsu.tokenizer.TokenType.NOUN` | ثابت |
| `مكتبة_توكينيزير_توكين_نوع_OTHER` | `bunsetsu.tokenizer.TokenType.OTHER` | ثابت |
| `مكتبة_توكينيزير_توكين_نوع_VERB` | `bunsetsu.tokenizer.TokenType.VERB` | ثابت |
| `مكتبة_توكينيزير_توكين_نوع_ادجيكتيف` | `bunsetsu.tokenizer.TokenType.ADJECTIVE` | ثابت |
| `مكتبة_توكينيزير_توكين_نوع_بارتيكل` | `bunsetsu.tokenizer.TokenType.PARTICLE` | ثابت |
| `مكتبة_توكينيزير_توكين_نوع_بونكتواتيون` | `bunsetsu.tokenizer.TokenType.PUNCTUATION` | ثابت |
| `مكتبة_توكينيزير_توكين_نوع_سيمبول` | `bunsetsu.tokenizer.TokenType.SYMBOL` | ثابت |
