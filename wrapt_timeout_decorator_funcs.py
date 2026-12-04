"""مولّد تلقائياً — مكتبة wrapt_timeout_decorator لـ APL.

مكتبة wrapt_timeout_decorator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wrapt_timeout_decorator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WRAPT_TIMEOUT_DECORATOR_FUNCS = {
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout",
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة_ادجوست_سليبينج_وقت": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout.adjust_sleeping_time",
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة_انتظار_ونتيل_بروسيس_ستارتيد": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout.wait_until_process_started",
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة_كانسيل": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout.cancel",
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة_كانسيل_سوبروسيس_واس_كيليد": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout.cancel_subprocess_was_killed",
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة_هل_نتيجة_ريدي_عند_ث_بيب": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout.is_result_ready_on_the_pipe",
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة_هل_نتيجة_ريدي_عند_ث_بيب_ويث_مهلة": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout.is_result_ready_on_the_pipe_with_timeout",
    "ورابت_مهلة_مزخرف_وراب_فونكتيون_مولتيبروسيس_مهلة_وقت_هل_وفير": "wrapt_timeout_decorator.wrap_function_multiprocess.Timeout.time_is_over",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_جلب_باد_بيكلينج_أنواع": "wrapt_timeout_decorator.wrap_helper.get_bad_pickling_types",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_جلب_باد_بيكلينج_وبجيكتس": "wrapt_timeout_decorator.wrap_helper.get_bad_pickling_objects",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_جلب_وبجيكت_اسم": "wrapt_timeout_decorator.wrap_helper.get_object_name",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_ديتيكت_ونبيكابل_وبجيكتس": "wrapt_timeout_decorator.wrap_helper.detect_unpickable_objects",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_ديتيكت_ونبيكابل_وبجيكتس_اند_ريريس": "wrapt_timeout_decorator.wrap_helper.detect_unpickable_objects_and_reraise",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_ريس_استثناء": "wrapt_timeout_decorator.wrap_helper.raise_exception",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_ضبط_سوبروسيس_ستارتينج_ميثود": "wrapt_timeout_decorator.wrap_helper.set_subprocess_starting_method",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_هل_سيستيم_نوافذ": "wrapt_timeout_decorator.wrap_helper.is_system_windows",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_هل_ين_مين_ثريد": "wrapt_timeout_decorator.wrap_helper.is_in_main_thread",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير": "wrapt_timeout_decorator.wrap_helper.WrapHelper",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_اسحب_كوارجس": "wrapt_timeout_decorator.wrap_helper.WrapHelper.pop_kwargs",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_جديد_الارم_هاندلير": "wrapt_timeout_decorator.wrap_helper.WrapHelper.new_alarm_handler",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_ريستور_ولد_الارم_هاندلير": "wrapt_timeout_decorator.wrap_helper.WrapHelper.restore_old_alarm_handler",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_ساف_ولد_اند_ضبط_جديد_الارم_هاندلير": "wrapt_timeout_decorator.wrap_helper.WrapHelper.save_old_and_set_new_alarm_handler",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_ضبط_سيجنالس_إلى_خطأ_يف_نوت_بوسيبل": "wrapt_timeout_decorator.wrap_helper.WrapHelper.set_signals_to_false_if_not_possible",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_فورمات_سوبروسيس_استثناء_ميساج": "wrapt_timeout_decorator.wrap_helper.WrapHelper.format_subprocess_exception_message",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_فورمات_مهلة_استثناء_ميساج": "wrapt_timeout_decorator.wrap_helper.WrapHelper.format_timeout_exception_message",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_كونفيرت_مهلة_جيفين_إلى_عشري": "wrapt_timeout_decorator.wrap_helper.WrapHelper.convert_timeout_given_to_float",
    "ورابت_مهلة_مزخرف_وراب_هيلبير_وراب_هيلبير_يفال_يف_ريكويريد": "wrapt_timeout_decorator.wrap_helper.WrapHelper.eval_if_required",
    "ورابت_مهلة_مزخرف_ورابت_مهلة_مزخرف_كلي_معلومات": "wrapt_timeout_decorator.wrapt_timeout_decorator_cli.info",
    "ورابت_مهلة_مزخرف_ورابت_مهلة_مزخرف_مهلة": "wrapt_timeout_decorator.wrapt_timeout_decorator.timeout",
    "ورابت_مهلة_مزخرف_ورابت_مهلة_مزخرف_ورابيد_ويث_مهلة": "wrapt_timeout_decorator.wrapt_timeout_decorator.wrapped_with_timeout",
    "ورابت_مهلة_مزخرف_ورابت_مهلة_مزخرف_ورابيد_ويث_مهلة_بروسيس": "wrapt_timeout_decorator.wrapt_timeout_decorator.wrapped_with_timeout_process",
    "ورابت_مهلة_مزخرف_ورابت_مهلة_مزخرف_ورابيد_ويث_مهلة_سيجنالس": "wrapt_timeout_decorator.wrapt_timeout_decorator.wrapped_with_timeout_signals",
}

WRAPT_TIMEOUT_DECORATOR_CONSTS = {
}

IMPORT_MODULES = ['wrapt_timeout_decorator', 'wrapt_timeout_decorator.wrap_function_multiprocess', 'wrapt_timeout_decorator.wrap_helper', 'wrapt_timeout_decorator.wrapt_timeout_decorator', 'wrapt_timeout_decorator.wrapt_timeout_decorator_cli']
IMPORT_CHECK = r"(?<![\w.])(?:wrapt_timeout_decorator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WRAPT_TIMEOUT_DECORATOR_HELP = [
    "# wrapt_timeout_decorator - مكتبة wrapt_timeout_decorator للغة APL",
]

_WRAPT_TIMEOUT_DECORATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wrapt_timeout_decorator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WRAPT_TIMEOUT_DECORATOR_CONSTS:
        return WRAPT_TIMEOUT_DECORATOR_CONSTS[word]
    if word in WRAPT_TIMEOUT_DECORATOR_FUNCS:
        return WRAPT_TIMEOUT_DECORATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WRAPT_TIMEOUT_DECORATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WRAPT_TIMEOUT_DECORATOR_TOKEN.sub(_wrapt_timeout_decorator_replace, text)
