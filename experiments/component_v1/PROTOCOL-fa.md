# پروتکل پیش‌قفل تشخیص اجزا، نه اصلاح محصول
مدل ثابت بعد۱۱۰ازdraft468938755/merged-fp16.tar؛CPUfp32چهارthread،eager،eval/frozen/inference_mode؛tokenizer/config/scorerrouteهمانfoundation. بدونآموزش/optimizer/backward.

۷۶تولیدتازه:۴copy(۲موضوع×۲زبان)،۲۴extract(۶نوع‌منبع×۲موضوع×۲زبان)،۲۴engineباtopicآماده،۲۴routeاصلی. هرزبان۳۸. SYSTEMاصلیثابت؛toolsفقطدرrouteهمانcompact؛بقیهبدونtools. capاجزا۶۴وroute۱۹۲؛greedybeam1/use_model_defaults=False؛seed42. هرخروجیitem/hash/inputlength/raw/tokenlengthدارد.

copy: متن‌موضوعباdelimiterداده‌می‌شود،کپیعیناً. extract: درخواستقدیمیبدونابزار،فقطموضوعبه‌زبانهماندرخواست؛exactبهcanonicaltopicبه‌عنوانمعیاررعایتخروجی،alias-matchبه‌عنوانتشخیصموضوع جداگزارشمی‌شود. engine: enumنام‌هادرprompt،موضوعبه‌عنواناطلاعاتoracleداده‌شده؛فقطیکنام،exact. اینoracleصرفاًتسهیل‌وظیفهتشخیصی‌استوهیچفراخوانواقعیمحصولباoracleساختهنمی‌شود. هیچ‌نتیجه‌ٔجزئی‌معادلrouteموفقنیست.

مثالنقض«کپی‌موفقیعنیفهمفارسی»:کپیفقطوظیفهمکانیکیاست؛تعمیمفهمممنوع. مثالنقض«اجزابهترباشندهمانpipelineحل‌شد»:prompt/context/tools/طول/خروجیتغییرکرده‌اند،نهablationخالصجزء. پژوهشdecompositionدرNLGjudgeازتعمیماطمینانجلوگیریمی‌کند،درماناینمدلرااثباتنمی‌کند.

هیچthreshold/aliasاصلیعوضنمی‌شود؛موفقیتاینممیزیبه‌معنایقبولمحصولنیست. fullrouteباfoundationبعد۱۱۰دوبارهتطبیقraw/inputhashخواهدشد؛اختلافاگربودگزارشمی‌شود،مخفییاجایگزیننمی‌شود. همهقدیمیdevelopmentاند،benchmarkمستقلنیستند.

ذخیرهpartialدر۵۲و۷۶،نسخهپارامتر/gradپس۷۶assert،نهاییcomponent-evidence.tarدرdraftمجزا. CIپیشinference،workflow۶۰دقیقه،فقطیکdispatch،پایشتاپایان. پساجراتأییدSHA/size/artifact/scorer،ثبتنتیجهدرdocsوpush. هیچتعویضbase/train/merge/export/publishخودکارنداریم.
منابع:https://aclanthology.org/2025.findings-naacl.344/ ؛ https://aclanthology.org/2026.emnlp-main.447/ ؛ https://docs.github.com/en/rest/actions/workflows
