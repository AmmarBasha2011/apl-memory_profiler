"""مولّد تلقائياً — مكتبة memory_profiler لـ APL.

مكتبة memory_profiler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية memory_profiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEMORY_PROFILER_FUNCS = {
    "ميموري_بروفيلير_بروفيل": "memory_profiler.profile",
    "ميموري_بروفيلير_تشوس_باكيند": "memory_profiler.choose_backend",
    "ميموري_بروفيلير_حمّل_يبيثون_يكستينسيون": "memory_profiler.load_ipython_extension",
    "ميموري_بروفيلير_سجل_ملف": "memory_profiler.LogFile",
    "ميموري_بروفيلير_سجل_ملف_اكتب": "memory_profiler.LogFile.write",
    "ميموري_بروفيلير_سجل_ملف_فلوش": "memory_profiler.LogFile.flush",
    "ميموري_بروفيلير_سطر_بروفيلير": "memory_profiler.LineProfiler",
    "ميموري_بروفيلير_سطر_بروفيلير_أضف_فونكتيون": "memory_profiler.LineProfiler.add_function",
    "ميموري_بروفيلير_سطر_بروفيلير_تراك_أقصى_ميم": "memory_profiler.LineProfiler.trace_max_mem",
    "ميموري_بروفيلير_سطر_بروفيلير_تراك_ميموري_وساج": "memory_profiler.LineProfiler.trace_memory_usage",
    "ميموري_بروفيلير_سطر_بروفيلير_ديسابل": "memory_profiler.LineProfiler.disable",
    "ميموري_بروفيلير_سطر_بروفيلير_ديسابل_حسب_عدد": "memory_profiler.LineProfiler.disable_by_count",
    "ميموري_بروفيلير_سطر_بروفيلير_رونكتكس": "memory_profiler.LineProfiler.runctx",
    "ميموري_بروفيلير_سطر_بروفيلير_وراب_فونكتيون": "memory_profiler.LineProfiler.wrap_function",
    "ميموري_بروفيلير_سطر_بروفيلير_ينابل": "memory_profiler.LineProfiler.enable",
    "ميموري_بروفيلير_سطر_بروفيلير_ينابل_حسب_عدد": "memory_profiler.LineProfiler.enable_by_count",
    "ميموري_بروفيلير_شغّل_مودول_ويث_بروفيلير": "memory_profiler.run_module_with_profiler",
    "ميموري_بروفيلير_شو_ريسولتس": "memory_profiler.show_results",
    "ميموري_بروفيلير_كود_طبّق": "memory_profiler.CodeMap",
    "ميموري_بروفيلير_كود_طبّق_أضف": "memory_profiler.CodeMap.add",
    "ميموري_بروفيلير_كود_طبّق_تراك": "memory_profiler.CodeMap.trace",
    "ميموري_بروفيلير_كود_طبّق_عناصر": "memory_profiler.CodeMap.items",
    "ميموري_بروفيلير_ميم_تيمير": "memory_profiler.MemTimer",
    "ميموري_بروفيلير_ميم_تيمير_شغّل": "memory_profiler.MemTimer.run",
    "ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس": "memory_profiler.MemoryProfilerMagics",
    "ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس_ريجيستير_ماجيكس": "memory_profiler.MemoryProfilerMagics.register_magics",
    "ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس_مبرون": "memory_profiler.MemoryProfilerMagics.mprun",
    "ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس_ميميت": "memory_profiler.MemoryProfilerMagics.memit",
    "ميموري_بروفيلير_ميموري_وساج": "memory_profiler.memory_usage",
    "ميموري_بروفيلير_ميميت_نتيجة": "memory_profiler.MemitResult",
    "ميموري_بروفيلير_وقت_ستامبير": "memory_profiler.TimeStamper",
    "ميموري_بروفيلير_وقت_ستامبير_أضف_فونكتيون": "memory_profiler.TimeStamper.add_function",
    "ميموري_بروفيلير_وقت_ستامبير_استدعاء_عند_ستاك": "memory_profiler.TimeStamper.call_on_stack",
    "ميموري_بروفيلير_وقت_ستامبير_تيميستامب": "memory_profiler.TimeStamper.timestamp",
    "ميموري_بروفيلير_وقت_ستامبير_شو_ريسولتس": "memory_profiler.TimeStamper.show_results",
    "ميموري_بروفيلير_وقت_ستامبير_وراب_فونكتيون": "memory_profiler.TimeStamper.wrap_function",
    "ميموري_بروفيلير_يكسيك_ويث_بروفيلير": "memory_profiler.exec_with_profiler",
}

MEMORY_PROFILER_CONSTS = {
    "ميموري_بروفيلير_سيجكيل": "memory_profiler.SIGKILL",
}

IMPORT_MODULES = ['memory_profiler']
IMPORT_CHECK = r"(?<![\w.])(?:memory_profiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEMORY_PROFILER_HELP = [
    "# memory_profiler - مكتبة memory_profiler للغة APL",
]

_MEMORY_PROFILER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _memory_profiler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEMORY_PROFILER_CONSTS:
        return MEMORY_PROFILER_CONSTS[word]
    if word in MEMORY_PROFILER_FUNCS:
        return MEMORY_PROFILER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEMORY_PROFILER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEMORY_PROFILER_TOKEN.sub(_memory_profiler_replace, text)
