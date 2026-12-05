# پروتکل قفل پیش از اجرا: prompt/schema۲×۲
هدف: تشخیص اثر عملی دو تغییر prompt در مدل ثابت بعد۱۱۰، نه آموزش یا تأیید محصول.

- منبع ثابت: draft468938755/merged-fp16.tar؛ tokenizer Qwen revision7ae557604adf67be50417f59c2c2f167def9a775؛ CPUfp32چهارthread/eager/eval/frozen/inference_mode. هیچoptimizer/backward/update نداریم.
- چهارسلول: original_compact،original_described،clarified_compact،clarified_described. به همان ترتیب ثابت اجرا می‌شوند؛ زمان/بار runner می‌تواند زمان را مخدوش کند، نه ادعای آزمایش تصادفی داریم نه تکرار چندseed.
- عاملsystem: همانSYSTEM یا همان به‌اضافهٔ متن عمومی ثابت در aaip2_prompt_factor_spec.CLARIFICATION؛ نام موضوع/برچسب/پاسخ هیچitem درآن نیست. اثر این دستور بسته‌ای است (عدم‌ابزارمحلی/حفظموضوع/رعایتخروجی)، نه اثر مستقل هرجمله.
- عاملschema: compact ثابت یا همان ساختار با فقط descriptionهای موجود قرارداد اصلی؛ fullschema مستقیم استفاده نمی‌شود تاکلیدهای ساختاری دیگری تغییر نکنند. تست مقایسه پس حذفdescription بایدبرابر باشد. معنا وطول همزمان تغییر می‌کنند؛ علت خالص معنا جدا نمی‌شود. قرارداد اصلی محافظت‌شده دست‌نخورده.
- همان۶۰item ممیزیfoundation:۲۴route،۱۲control،۲۴literal؛۳۰FA۳۰EN. همهdevelopment‌اند. هر۴سلول تمام۶۰خروجی تازه، جمع۲۴۰generation وصفرupdate؛ baselineقدیمی برایصرفه‌جوییreuseنمی‌شود.
- literalهاtoolsندارند؛ درون هرsystem دوعاملschema بایدinputhash وoutputیکسان بدهند (کنترل منفی). این۲۴+۲۴خروجی عمداًدوباره گرفته می‌شوند تاکنترلواقعی باشد.
- generation/scorer/cap ثابت باfoundation:greedybeam1،cfgمشترکfresh/use_model_defaults=False؛route/control۱۹۲،literal۶۴. هیچalias/postprocessing/thresholdتغییر نمی‌کند. عددWarmداده‌شدهدرممیزیقبلی موجب نجات نمره نمی‌شود.
- آمار اصلی: شمارش پاس/valid/engine/cap هرslice، pairedlost/gained برایهرعامل درهرسطح عامل دیگر؛ طول/hashورودی هرمورد، outputخام، وزنSHAوassertversion/grad هرcell. اگرoriginal_compact باfoundationبعد۱۱۰ اختلاف کرد، اختلاف راگزارش می‌کنیم، نمره قدیمی راجایگزین نمی‌کنیم.
- اینآزمون انتخاب خودکارwinner، انتشار یا تغییرپایه ندارد. گیت‌های محصول قبلی ثابت‌اند واین۶۰برایپذیرش مستقل کافی نیست. بهبودحتیبدونافتدراینآزمون فقطنامزدآزمایش مستقل است.
- هرcellآرشیومجزا ودرپایانfactor-evidence.tarدرdraftجدید؛ CIپیشinference؛workflow۱۱۰دقیقه. درخطاpartialصریحاًناقص است. پایشتاپایان،SHA/size/rawتأیید ونتیجه درهمانdocsمرجعپوش می‌شود.
منابع: https://huggingface.co/docs/transformers/chat_extras ؛ https://huggingface.co/docs/transformers/chat_templating_writing ؛ https://scikit-learn.org/stable/common_pitfalls.html
