"""مولّد تلقائياً — مكتبة dataclasses_json لـ APL.

مكتبة dataclasses_json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dataclasses_json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATACLASSES_JSON_FUNCS = {
    "داتاكلاسيس_جسون_ابي_بيانات_كلاس_جسون_ميكسين": "dataclasses_json.api.DataClassJsonMixin",
    "داتاكلاسيس_جسون_ابي_بيانات_كلاس_جسون_ميكسين_إلى_جسون": "dataclasses_json.api.DataClassJsonMixin.to_json",
    "داتاكلاسيس_جسون_ابي_بيانات_كلاس_جسون_ميكسين_إلى_قاموس": "dataclasses_json.api.DataClassJsonMixin.to_dict",
    "داتاكلاسيس_جسون_ابي_بيانات_كلاس_جسون_ميكسين_ستشيما": "dataclasses_json.api.DataClassJsonMixin.schema",
    "داتاكلاسيس_جسون_ابي_بيانات_كلاس_جسون_ميكسين_فروم_جسون": "dataclasses_json.api.DataClassJsonMixin.from_json",
    "داتاكلاسيس_جسون_ابي_بيانات_كلاس_جسون_ميكسين_فروم_قاموس": "dataclasses_json.api.DataClassJsonMixin.from_dict",
    "داتاكلاسيس_جسون_ابي_داتاكلاس_جسون": "dataclasses_json.api.dataclass_json",
    "داتاكلاسيس_جسون_سترينجكاس_باسكالكاس": "dataclasses_json.stringcase.pascalcase",
    "داتاكلاسيس_جسون_سترينجكاس_سبينالكاس": "dataclasses_json.stringcase.spinalcase",
    "داتاكلاسيس_جسون_سترينجكاس_سناكيكاس": "dataclasses_json.stringcase.snakecase",
    "داتاكلاسيس_جسون_سترينجكاس_كابيتالكاس": "dataclasses_json.stringcase.capitalcase",
    "داتاكلاسيس_جسون_سترينجكاس_كاميلكاس": "dataclasses_json.stringcase.camelcase",
    "داتاكلاسيس_جسون_سترينجكاس_وبلوكاس": "dataclasses_json.stringcase.uplowcase",
    "داتاكلاسيس_جسون_كفج_إعداد": "dataclasses_json.cfg.config",
    "داتاكلاسيس_جسون_كفج_استثناء": "dataclasses_json.cfg.Exclude",
    "داتاكلاسيس_جسون_كفج_استثناء_NEVER": "dataclasses_json.cfg.Exclude.NEVER",
    "داتاكلاسيس_جسون_كفج_استثناء_دائماً": "dataclasses_json.cfg.Exclude.ALWAYS",
    "داتاكلاسيس_جسون_كفج_ليتير_كاس": "dataclasses_json.cfg.LetterCase",
    "داتاكلاسيس_جسون_كفج_ليتير_كاس_CAMEL": "dataclasses_json.cfg.LetterCase.CAMEL",
    "داتاكلاسيس_جسون_كفج_ليتير_كاس_KEBAB": "dataclasses_json.cfg.LetterCase.KEBAB",
    "داتاكلاسيس_جسون_كفج_ليتير_كاس_SNAKE": "dataclasses_json.cfg.LetterCase.SNAKE",
    "داتاكلاسيس_جسون_كفج_ليتير_كاس_باسكال": "dataclasses_json.cfg.LetterCase.PASCAL",
    "داتاكلاسيس_جسون_كور_فيلد_وفيريد": "dataclasses_json.core.FieldOverride",
    "داتاكلاسيس_جسون_م_بويلد_ستشيما": "dataclasses_json.mm.build_schema",
    "داتاكلاسيس_جسون_م_بويلد_نوع": "dataclasses_json.mm.build_type",
    "داتاكلاسيس_جسون_م_ستشيما": "dataclasses_json.mm.schema",
    "داتاكلاسيس_جسون_م_ستشيما_F": "dataclasses_json.mm.SchemaF",
    "داتاكلاسيس_جسون_م_ستشيما_F_حمّل": "dataclasses_json.mm.SchemaF.load",
    "داتاكلاسيس_جسون_م_ستشيما_F_دومبس": "dataclasses_json.mm.SchemaF.dumps",
    "داتاكلاسيس_جسون_م_ستشيما_F_فرّغ": "dataclasses_json.mm.SchemaF.dump",
    "داتاكلاسيس_جسون_م_ستشيما_F_لودس": "dataclasses_json.mm.SchemaF.loads",
    "داتاكلاسيس_جسون_ونديفينيد_ونديفينيد": "dataclasses_json.undefined.Undefined",
    "داتاكلاسيس_جسون_ونديفينيد_ونديفينيد_باراميتير_خطأ": "dataclasses_json.undefined.UndefinedParameterError",
}

DATACLASSES_JSON_CONSTS = {
}

IMPORT_MODULES = ['dataclasses_json', 'dataclasses_json.api', 'dataclasses_json.cfg', 'dataclasses_json.core', 'dataclasses_json.mm', 'dataclasses_json.stringcase', 'dataclasses_json.undefined']
IMPORT_CHECK = r"(?<![\w.])(?:dataclasses_json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATACLASSES_JSON_HELP = [
    "# dataclasses_json - مكتبة dataclasses_json للغة APL",
]

_DATACLASSES_JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dataclasses_json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATACLASSES_JSON_CONSTS:
        return DATACLASSES_JSON_CONSTS[word]
    if word in DATACLASSES_JSON_FUNCS:
        return DATACLASSES_JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATACLASSES_JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATACLASSES_JSON_TOKEN.sub(_dataclasses_json_replace, text)
