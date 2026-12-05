"""مولّد تلقائياً — مكتبة github_action_utils لـ APL.

مكتبة github_action_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية github_action_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GITHUB_ACTION_UTILS_FUNCS = {
    "جيثوب_اكتيون_وتيلس_أضف_بروبليم_ماتشير": "github_action_utils.add_problem_matcher",
    "جيثوب_اكتيون_وتيلس_أضف_ماسك": "github_action_utils.add_mask",
    "جيثوب_اكتيون_وتيلس_إيقاف_كوماندس": "github_action_utils.stop_commands",
    "جيثوب_اكتيون_وتيلس_احذف_بروبليم_ماتشير": "github_action_utils.remove_problem_matcher",
    "جيثوب_اكتيون_وتيلس_بدء_جمّع": "github_action_utils.start_group",
    "جيثوب_اكتيون_وتيلس_بداية_إيقاف_كوماندس": "github_action_utils.begin_stop_commands",
    "جيثوب_اكتيون_وتيلس_جلب_حالة": "github_action_utils.get_state",
    "جيثوب_اكتيون_وتيلس_جلب_وركفلو_ينفيرونمينت_فاريابليس": "github_action_utils.get_workflow_environment_variables",
    "جيثوب_اكتيون_وتيلس_جلب_ينف": "github_action_utils.get_env",
    "جيثوب_اكتيون_وتيلس_جمّع": "github_action_utils.group",
    "جيثوب_اكتيون_وتيلس_خطأ": "github_action_utils.error",
    "جيثوب_اكتيون_وتيلس_ديبوج": "github_action_utils.debug",
    "جيثوب_اكتيون_وتيلس_ساف_حالة": "github_action_utils.save_state",
    "جيثوب_اكتيون_وتيلس_ضبط_اوتبوت": "github_action_utils.set_output",
    "جيثوب_اكتيون_وتيلس_ضبط_كوماند_يتشو": "github_action_utils.set_command_echo",
    "جيثوب_اكتيون_وتيلس_ضبط_ينف": "github_action_utils.set_env",
    "جيثوب_اكتيون_وتيلس_فيل": "github_action_utils.fail",
    "جيثوب_اكتيون_وتيلس_نهاية_إيقاف_كوماندس": "github_action_utils.end_stop_commands",
    "جيثوب_اكتيون_وتيلس_نهاية_جمّع": "github_action_utils.end_group",
    "جيثوب_اكتيون_وتيلس_نوتيك": "github_action_utils.notice",
    "جيثوب_اكتيون_وتيلس_وارنينج": "github_action_utils.warning",
    "جيثوب_اكتيون_وتيلس_يتشو": "github_action_utils.echo",
}

GITHUB_ACTION_UTILS_CONSTS = {
    "جيثوب_اكتيون_وتيلس_اكتيون_ENV_ديليميتير": "github_action_utils.ACTION_ENV_DELIMITER",
    "جيثوب_اكتيون_وتيلس_كوماند_ماركير": "github_action_utils.COMMAND_MARKER",
    "جيثوب_اكتيون_وتيلس_كوماندس_USE_سوبروسيس": "github_action_utils.COMMANDS_USE_SUBPROCESS",
}

IMPORT_MODULES = ['github_action_utils']
IMPORT_CHECK = r"(?<![\w.])(?:github_action_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GITHUB_ACTION_UTILS_HELP = [
    "# github_action_utils - مكتبة github_action_utils للغة APL",
]

_GITHUB_ACTION_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _github_action_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GITHUB_ACTION_UTILS_CONSTS:
        return GITHUB_ACTION_UTILS_CONSTS[word]
    if word in GITHUB_ACTION_UTILS_FUNCS:
        return GITHUB_ACTION_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GITHUB_ACTION_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GITHUB_ACTION_UTILS_TOKEN.sub(_github_action_utils_replace, text)
