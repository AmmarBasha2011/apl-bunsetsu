"""مولّد تلقائياً — مكتبة bunsetsu لـ APL.

مكتبة bunsetsu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bunsetsu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUNSETSU_FUNCS = {
    "مكتبة_تشونكير_أساس_تشونكير": "bunsetsu.chunker.BaseChunker",
    "مكتبة_تشونكير_أساس_تشونكير_تكرار_تشونكس": "bunsetsu.chunker.BaseChunker.iter_chunks",
    "مكتبة_تشونكير_أساس_تشونكير_مقطع": "bunsetsu.chunker.BaseChunker.chunk",
    "مكتبة_تشونكير_ثابت_حجم_تشونكير": "bunsetsu.chunker.FixedSizeChunker",
    "مكتبة_تشونكير_ثابت_حجم_تشونكير_مقطع": "bunsetsu.chunker.FixedSizeChunker.chunk",
    "مكتبة_تشونكير_ريكورسيف_تشونكير": "bunsetsu.chunker.RecursiveChunker",
    "مكتبة_تشونكير_ريكورسيف_تشونكير_مقطع": "bunsetsu.chunker.RecursiveChunker.chunk",
    "مكتبة_تشونكير_سيمانتيك_تشونكير": "bunsetsu.chunker.SemanticChunker",
    "مكتبة_تشونكير_سيمانتيك_تشونكير_مقطع": "bunsetsu.chunker.SemanticChunker.chunk",
    "مكتبة_تشونكير_مقطع": "bunsetsu.chunker.Chunk",
    "مكتبة_تشونكير_مقطع_نص": "bunsetsu.chunker.chunk_text",
    "مكتبة_توكينيزير_أساس_توكينيزير": "bunsetsu.tokenizer.BaseTokenizer",
    "مكتبة_توكينيزير_أساس_توكينيزير_تكرار_توكينس": "bunsetsu.tokenizer.BaseTokenizer.iter_tokens",
    "مكتبة_توكينيزير_أساس_توكينيزير_توكينيز": "bunsetsu.tokenizer.BaseTokenizer.tokenize",
    "مكتبة_توكينيزير_توكين": "bunsetsu.tokenizer.Token",
    "مكتبة_توكينيزير_توكين_نوع": "bunsetsu.tokenizer.TokenType",
    "مكتبة_توكينيزير_جلب_توكينيزير": "bunsetsu.tokenizer.get_tokenizer",
    "مكتبة_توكينيزير_سوداتشي_توكينيزير": "bunsetsu.tokenizer.SudachiTokenizer",
    "مكتبة_توكينيزير_سوداتشي_توكينيزير_توكينيز": "bunsetsu.tokenizer.SudachiTokenizer.tokenize",
    "مكتبة_توكينيزير_سيمبل_توكينيزير": "bunsetsu.tokenizer.SimpleTokenizer",
    "مكتبة_توكينيزير_سيمبل_توكينيزير_توكينيز": "bunsetsu.tokenizer.SimpleTokenizer.tokenize",
    "مكتبة_توكينيزير_مي_كاب_توكينيزير": "bunsetsu.tokenizer.MeCabTokenizer",
    "مكتبة_توكينيزير_مي_كاب_توكينيزير_توكينيز": "bunsetsu.tokenizer.MeCabTokenizer.tokenize",
    "مكتبة_ينتيجراتيونس_لاما_فهرس_نود_بارسير": "bunsetsu.integrations.LlamaIndexNodeParser",
    "مكتبة_ينتيجراتيونس_لاما_فهرس_نود_بارسير_جلب_نوديس_فروم_دوكومينتس": "bunsetsu.integrations.LlamaIndexNodeParser.get_nodes_from_documents",
    "مكتبة_ينتيجراتيونس_لانج_سلسلة_نص_سبليتير": "bunsetsu.integrations.LangChainTextSplitter",
    "مكتبة_ينتيجراتيونس_لانج_سلسلة_نص_سبليتير_قسّم_دوكومينتس": "bunsetsu.integrations.LangChainTextSplitter.split_documents",
    "مكتبة_ينتيجراتيونس_لانج_سلسلة_نص_سبليتير_قسّم_نص": "bunsetsu.integrations.LangChainTextSplitter.split_text",
}

BUNSETSU_CONSTS = {
    "مكتبة_توكينيزير_توكين_نوع_NOUN": "bunsetsu.tokenizer.TokenType.NOUN",
    "مكتبة_توكينيزير_توكين_نوع_OTHER": "bunsetsu.tokenizer.TokenType.OTHER",
    "مكتبة_توكينيزير_توكين_نوع_VERB": "bunsetsu.tokenizer.TokenType.VERB",
    "مكتبة_توكينيزير_توكين_نوع_ادجيكتيف": "bunsetsu.tokenizer.TokenType.ADJECTIVE",
    "مكتبة_توكينيزير_توكين_نوع_بارتيكل": "bunsetsu.tokenizer.TokenType.PARTICLE",
    "مكتبة_توكينيزير_توكين_نوع_بونكتواتيون": "bunsetsu.tokenizer.TokenType.PUNCTUATION",
    "مكتبة_توكينيزير_توكين_نوع_سيمبول": "bunsetsu.tokenizer.TokenType.SYMBOL",
}

IMPORT_MODULES = ['bunsetsu', 'bunsetsu.chunker', 'bunsetsu.integrations', 'bunsetsu.tokenizer']
IMPORT_CHECK = r"(?<![\w.])(?:bunsetsu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUNSETSU_HELP = [
    "# bunsetsu - مكتبة bunsetsu للغة APL",
]

_BUNSETSU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bunsetsu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUNSETSU_CONSTS:
        return BUNSETSU_CONSTS[word]
    if word in BUNSETSU_FUNCS:
        return BUNSETSU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUNSETSU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUNSETSU_TOKEN.sub(_bunsetsu_replace, text)
