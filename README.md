Last updated: 2026-12-04

# مكتبة memory_profiler للغة APL

مكتبة memory_profiler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `memory_profiler`.

## التثبيت

```
عمار مكتبة تحميل memory_profiler
```

أو من داخل مشروعك:

```apl
استورد memory_profiler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `memory_profiler`، فلازم تكون متسطبة:

```
pip install memory-profiler
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 37، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميموري_بروفيلير_بروفيل` | `memory_profiler.profile` | دالة |
| `ميموري_بروفيلير_تشوس_باكيند` | `memory_profiler.choose_backend` | دالة |
| `ميموري_بروفيلير_حمّل_يبيثون_يكستينسيون` | `memory_profiler.load_ipython_extension` | دالة |
| `ميموري_بروفيلير_سجل_ملف` | `memory_profiler.LogFile` | دالة |
| `ميموري_بروفيلير_سجل_ملف_اكتب` | `memory_profiler.LogFile.write` | دالة |
| `ميموري_بروفيلير_سجل_ملف_فلوش` | `memory_profiler.LogFile.flush` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير` | `memory_profiler.LineProfiler` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_أضف_فونكتيون` | `memory_profiler.LineProfiler.add_function` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_تراك_أقصى_ميم` | `memory_profiler.LineProfiler.trace_max_mem` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_تراك_ميموري_وساج` | `memory_profiler.LineProfiler.trace_memory_usage` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_ديسابل` | `memory_profiler.LineProfiler.disable` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_ديسابل_حسب_عدد` | `memory_profiler.LineProfiler.disable_by_count` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_رونكتكس` | `memory_profiler.LineProfiler.runctx` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_وراب_فونكتيون` | `memory_profiler.LineProfiler.wrap_function` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_ينابل` | `memory_profiler.LineProfiler.enable` | دالة |
| `ميموري_بروفيلير_سطر_بروفيلير_ينابل_حسب_عدد` | `memory_profiler.LineProfiler.enable_by_count` | دالة |
| `ميموري_بروفيلير_شغّل_مودول_ويث_بروفيلير` | `memory_profiler.run_module_with_profiler` | دالة |
| `ميموري_بروفيلير_شو_ريسولتس` | `memory_profiler.show_results` | دالة |
| `ميموري_بروفيلير_كود_طبّق` | `memory_profiler.CodeMap` | دالة |
| `ميموري_بروفيلير_كود_طبّق_أضف` | `memory_profiler.CodeMap.add` | دالة |
| `ميموري_بروفيلير_كود_طبّق_تراك` | `memory_profiler.CodeMap.trace` | دالة |
| `ميموري_بروفيلير_كود_طبّق_عناصر` | `memory_profiler.CodeMap.items` | دالة |
| `ميموري_بروفيلير_ميم_تيمير` | `memory_profiler.MemTimer` | دالة |
| `ميموري_بروفيلير_ميم_تيمير_شغّل` | `memory_profiler.MemTimer.run` | دالة |
| `ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس` | `memory_profiler.MemoryProfilerMagics` | دالة |
| `ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس_ريجيستير_ماجيكس` | `memory_profiler.MemoryProfilerMagics.register_magics` | دالة |
| `ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس_مبرون` | `memory_profiler.MemoryProfilerMagics.mprun` | دالة |
| `ميموري_بروفيلير_ميموري_بروفيلير_ماجيكس_ميميت` | `memory_profiler.MemoryProfilerMagics.memit` | دالة |
| `ميموري_بروفيلير_ميموري_وساج` | `memory_profiler.memory_usage` | دالة |
| `ميموري_بروفيلير_ميميت_نتيجة` | `memory_profiler.MemitResult` | دالة |
| `ميموري_بروفيلير_وقت_ستامبير` | `memory_profiler.TimeStamper` | دالة |
| `ميموري_بروفيلير_وقت_ستامبير_أضف_فونكتيون` | `memory_profiler.TimeStamper.add_function` | دالة |
| `ميموري_بروفيلير_وقت_ستامبير_استدعاء_عند_ستاك` | `memory_profiler.TimeStamper.call_on_stack` | دالة |
| `ميموري_بروفيلير_وقت_ستامبير_تيميستامب` | `memory_profiler.TimeStamper.timestamp` | دالة |
| `ميموري_بروفيلير_وقت_ستامبير_شو_ريسولتس` | `memory_profiler.TimeStamper.show_results` | دالة |
| `ميموري_بروفيلير_وقت_ستامبير_وراب_فونكتيون` | `memory_profiler.TimeStamper.wrap_function` | دالة |
| `ميموري_بروفيلير_يكسيك_ويث_بروفيلير` | `memory_profiler.exec_with_profiler` | دالة |
| `ميموري_بروفيلير_سيجكيل` | `memory_profiler.SIGKILL` | ثابت |
