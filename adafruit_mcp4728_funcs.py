"""مولّد تلقائياً — مكتبة adafruit_mcp4728 لـ APL.

مكتبة adafruit_mcp4728 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adafruit_mcp4728، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAFRUIT_MCP4728_FUNCS = {
    "ادافرويت_مكب_4728_CV": "adafruit_mcp4728.CV",
    "ادافرويت_مكب_4728_CV_أضف_قيم": "adafruit_mcp4728.CV.add_values",
    "ادافرويت_مكب_4728_CV_هل_فاليد": "adafruit_mcp4728.CV.is_valid",
    "ادافرويت_مكب_4728_تشانيل": "adafruit_mcp4728.Channel",
    "ادافرويت_مكب_4728_فريف": "adafruit_mcp4728.Vref",
    "ادافرويت_مكب_4728_مكب4728": "adafruit_mcp4728.MCP4728",
    "ادافرويت_مكب_4728_مكب4728_تزامن_جينس": "adafruit_mcp4728.MCP4728.sync_gains",
    "ادافرويت_مكب_4728_مكب4728_تزامن_فريفس": "adafruit_mcp4728.MCP4728.sync_vrefs",
    "ادافرويت_مكب_4728_مكب4728_ريسيت": "adafruit_mcp4728.MCP4728.reset",
    "ادافرويت_مكب_4728_مكب4728_ساف_سيتينجس": "adafruit_mcp4728.MCP4728.save_settings",
    "ادافرويت_مكب_4728_مكب4728_سوفت_حدّث": "adafruit_mcp4728.MCP4728.soft_update",
    "ادافرويت_مكب_4728_مكب4728_واكيوب": "adafruit_mcp4728.MCP4728.wakeup",
}

ADAFRUIT_MCP4728_CONSTS = {
    "ادافرويت_مكب_4728_فريف_VDD": "adafruit_mcp4728.Vref.VDD",
    "ادافرويت_مكب_4728_فريف_ينتيرنال": "adafruit_mcp4728.Vref.INTERNAL",
    "ادافرويت_مكب_4728_مكب4728_افتراضي_ادريس": "adafruit_mcp4728.MCP4728_DEFAULT_ADDRESS",
    "ادافرويت_مكب_4728_مكب4728ا4_افتراضي_ادريس": "adafruit_mcp4728.MCP4728A4_DEFAULT_ADDRESS",
}

IMPORT_MODULES = ['adafruit_mcp4728']
IMPORT_CHECK = r"(?<![\w.])(?:adafruit_mcp4728)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAFRUIT_MCP4728_HELP = [
    "# adafruit_mcp4728 - مكتبة adafruit_mcp4728 للغة APL",
]

_ADAFRUIT_MCP4728_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adafruit_mcp4728_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAFRUIT_MCP4728_CONSTS:
        return ADAFRUIT_MCP4728_CONSTS[word]
    if word in ADAFRUIT_MCP4728_FUNCS:
        return ADAFRUIT_MCP4728_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAFRUIT_MCP4728_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAFRUIT_MCP4728_TOKEN.sub(_adafruit_mcp4728_replace, text)
