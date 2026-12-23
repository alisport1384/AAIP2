<!-- AAIP2-CURRENT-CONTRACT -->
> **شرایط جاری:** Qwen3-0.6B، آموزش فقط CPU و کاملِ چندمهارته، بدون پایلوت/آزمون تازه به‌عنوان شرط ادامه؛ خروجی هدف Q4 هسته + نقاد LoRA rank4. [قرارداد جاری](16-current-training-contract-fa.md) بر دستورهای قدیمی متعارض این سند اولویت دارد. ادعاهای تکمیل، کیفیت، حجم و RAM تاریخی، تأیید اجرای جاری نیستند.

# گزارش فعالیت و چک‌پوینت تصمیم‌ها — AAIP2

## قرارداد درخواست کاربر (ثبت ۲۰۲۶-۱۲-۰۴)
- نتیجه واقعی، نه حدس؛ جستجوی وب پیش از هر مرحلهٔ کاری؛ تلاش برای رد با مثال نقض؛ در صورت رد، پژوهش مجدد.
- ثبت هر فعالیت، دلیل پذیرش/رد، و علت شکست فرض‌های قبلاً مطمئن در همین گزارش.
- ادامه بررسی و پایش تا پایان کامل ران؛ فقط مخزن alisport1384/AAIP2 تغییر کند؛ آموزش CPU-only؛ مخزن اصلی دست‌نخورده بماند.
- توضیح روشن آنچه کاربر ساخته، اجزا و وظایف، خروجی نهایی و مرحله بعد.
- این گزارش رویدادهای این نوبت را ثبت می‌کند. تاریخچه قبلی از خلاصه جلسه و فایل‌های شواهد است؛ ادعای ثبت هم‌زمان تمام اقدامات قدیمی نداریم.

## چک‌پوینت پروژه و تصمیم مرحله‌به‌مرحله
۱. کاربر پیش‌تر AAIP را به صورت دستیار فارسی سبک مبتنی بر Qwen2.5-0.5B، همراه زیرساخت ابزار، بازیابی، وب و رابط چت ساخته و آموزش‌های CPU اجرا کرده است. ادعاهای «۱۰۰٪ آماده» در اسناد قدیمی را نتیجهٔ اجرای فعلی نمی‌دانیم.
۲. ممیزی قبلی نشان داد سبزشدن scorer می‌توانست با پاسخ ثابت و ابزار غلط اتفاق بیفتد. تصمیم: اصلاح scorer و pipeline، سپس تست مثال نقض؛ نه اعتماد به درصدهای قدیمی.
۳. به درخواست کاربر کپی مستقل در AAIP2 ایجاد شد. اصلاحات 0083ce6 و preflight در 90fccf5 پوش شدند. مخزن مبدأ تغییر نکرد.
۴. اجرای فعلی continuation از وزن F16 آموزش‌دیدهٔ run20 است، نه exact resume آن آموزش قدیمی و نه آغاز از وزن خام عمومی. ۲۹۰ تنسور بازیابی‌شده تطبیق داده شدند. نبود replay خصوصی اصلی صریحاً محدودیت است.
۵. recipe فعلی LoRA r8، use_dora=false، تعداد ۱۱۰ گام optimizer، CPU، ذخیره هر۱۰ گام و تقسیم ۴۰/۴۰/۳۰ است. این اجرا DPO یا آموزش آداپتور چالشگر نیست؛ نباید با نقشهٔ آینده اشتباه شود.
۶. ورودی فعلی ۶۹۶ ردیف و ۶۵۴۰۴۱ توکن است؛ تعداد ۳۵۰۰–۴۵۰۰ نمونه و بودجه‌های سخت‌افزاری در سند طرح، اندازهٔ اثبات‌شدهٔ این اجرا نیستند.
۷. معیار نهایی: تکمیل۱۱۰، ذخیره adapter نهایی، merge و GGUF FP16/Q4، اجرای۲۵۰ پرسش با scorer اصلاح‌شده و بدون cache؛ در صورت رد کیفیت، شکست باید آشکار بماند.

## اجزا و وظایف طبق اسناد/کد (وجود کد ≠ اثبات عملکرد کامل)
- training/data: ساخت داده، assistant-only loss، آموزش LoRA، checkpoint کامل optimizer/scheduler/RNG و ادغام/خروجی.
- inference/app: اتصال مدل به ابزار، گردش چندمرحله‌ای، چت فارسی RTL و Stop/Play.
- tools: قرارداد JSON؛ bash و محاسبه محدودشده؛ ask_user. ادعای ایزولاسیون کامل نیازمند آزمون محیط مقصد است.
- web: انتخاب گروه موتور جستجو و خواندن وب/PDF با کنترل منابع نامطمئن و SSRF.
- rag/vault: بازیابی دانش، فهرست دسته‌ها، مخزن کارت‌ها و تفکیک دسترسی خواندن/ثبت.
- reconciler/discovery: تطبیق شواهد، جریان چالش/داوری و ثبت کشف با اختیار جداگانه؛ این ران آموزش تمام این بخش‌ها را ثابت نمی‌کند.
- eval/deploy: مجموعهٔ طلایی۲۵۰تایی، کنترل ابزار/موتور درست، گیت کیفیت، بسته استقرار.
- هدف کل محصول: دستیار فارسی کم‌حجمِ ابزارمحور با بازیابی و پژوهش شواهدی. خروجی محدود این ران: هسته ادامه‌آموزش‌دیده و خروجی‌های مدل/گزارش کیفیت، نه تضمین تکمیل تمام نقشه‌راه یا اجرای واقعی۳۲بیتی.

## فعالیت‌های این نوبت و آزمون رد
### مرحله A — پژوهش قبل از بررسی
جستجوی وب: REST actions workflow runs jobs logs release assets checkpoint training monitor.
منابع: https://docs.github.com/en/rest/actions/workflow-runs و https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs و https://docs.github.com/en/actions/how-tos/monitor-workflows .
نتیجه: وضعیت run، job، step و لاگ باید جدا بررسی شود؛ in_progress به تنهایی موفقیت آموزش نیست.
مثال نقض: job ممکن است فعال باشد اما بدون گام جدید یا درگیر دانلود باشد. تصمیم: وضعیت همراه asset checkpoint و لاگ نهایی بررسی شود.
### مرحله B — بازخوانی وضعیت و اسناد
خوانده شد: README، ساختار docs/src، بخش نخست docs/14-compact-epistemic-master-plan.md، وضعیت ذخیره‌شده قبلی.
مثال نقض: وضعیت فایل محلی قدیمی بود و preflight را هنوز فعال نشان می‌داد، درحالی‌که قبلاً موفق شده بود؛ آن را منبع لحظه‌ای نپذیرفتیم.
تصمیم: API زنده جایگزین وضعیت محلی شد. ادعای خواندن مجدد تمام فایل‌های پروژه در این نوبت نداریم؛ ممیزی جامع قبلی در AAIP-audit-fa.md است.
### مرحله C — شواهد زنده API
فایل شاهد: current-evidence.json. run47308235559: تست و prepare موفق؛ train1 فعال. preflight47313492505: موفق.
checkpointهای۱۰،۲۰،۳۰ همراه فایل checksum موجودند؛ مرحله۳۰ در 10:30:38Z آپلود شده، اندازه 69058560 بایت.
مثال نقض: وجود نام tar، صحت محتوا یا کیفیت مدل را ثابت نمی‌کند. فعلاً این مشاهده فقط ذخیره پیشرفت تا۳۰ را پشتیبانی می‌کند؛ پذیرش کامل محتوا هنگام بازیابی/صحت‌سنجی ادامه آموزش بررسی می‌شود.
### مرحله D — تصمیم پایش
ران جاری لغو یا از صفر اجرا نمی‌شود؛ به دلیل هزینه CPU و وجود checkpoint، زنجیره فعلی حفظ می‌شود. گزارش پایش باید append-only باشد و تغییر وضعیت/دارایی و خطاها را ثبت کند. لاگ هر job تکمیل‌شده ذخیره شود. پایان موفق زیرساخت و پایان موفق کیفیت جدا ثبت شوند.

## اشتباه‌ها/شکست‌ها و علت
- dispatch قبلی preflight پاسخ404 داشت؛ علت قطعی از آن پاسخ اثبات نشده (احتمال تأخیر ثبت workflow، صرفاً فرض). dispatch بعدی با ID واقعی204 شد و run موفق تمام شد؛ فرض «workflow غیرقابل‌اجراست» رد شد.
- گزارش قبلی checkpoint۱۰ اکنون قدیمی است؛ API جدید checkpoint۳۰ را نشان می‌دهد. این تفاوت به‌معنی خرابی آموزش نیست؛ به‌معنی لزوم زمان‌دارکردن شواهد است.
- تست تصادفی tiny موفق فقط مبدل/quantizer/server را پوشش می‌دهد؛ استنتاج «پس مدل اصلی۲۵۰تست را پاس می‌کند» رد می‌شود.

## رویدادهای خودکار پس از این نقطه

### 2026-12-04T10:33:55.872384+00:00
پایش مداوم run47308235559 آغاز شد؛ مبنای پژوهش مرحله A گزارش. هر۱۲۰ثانیه API بررسی می‌شود؛ فقط تغییرها و خطاها ثبت می‌شوند. هیچ rerun یا تغییر خودکار کد مجاز نشده است.

### 2026-12-04T10:33:56.597463+00:00
مشاهده API: {"run_status": "in_progress", "conclusion": null, "jobs": [[144956655081, "Counterexamples, complete test suite and real Trainer resume", "completed", "success"], [144957271275, "prepare / prepare / stop 110", "completed", "success"], [144959073417, "CPU training steps 1–40 / train / stop 40", "in_progress", null]], "assets": [["base-hf.tar", 1004001280], ["base-hf.tar.sha256", 65], ["checkpoint-step-0010.tar", 69048320], ["checkpoint-step-0010.tar.sha256", 65], ["checkpoint-step-0020.tar", 69058560], ["checkpoint-step-0020.tar.sha256", 65], ["checkpoint-step-0030.tar", 69058560], ["checkpoint-step-0030.tar.sha256", 65], ["data.tar", 1423360], ["data.tar.sha256", 65], ["storage-connectivity-test.txt", 37]]}
تحلیل/مثال نقض: فعال‌بودن job یا وجود asset به‌تنهایی قبولی کیفیت نیست. نتیجهٔ هر job و گزارش ارزیابی مستقل لازم است.

### 2026-12-04T10:33:57.311769+00:00
لاگ job 144956655081 ذخیره شد: job-144956655081.log؛ conclusion=success.


### 2026-12-04T10:33:57.670168+00:00
لاگ job 144957271275 ذخیره شد: job-144957271275.log؛ conclusion=success.


### 2026-12-04T10:44:01.664954+00:00
مشاهده API: {"run_status": "in_progress", "conclusion": null, "jobs": [[144956655081, "Counterexamples, complete test suite and real Trainer resume", "completed", "success"], [144957271275, "prepare / prepare / stop 110", "completed", "success"], [144959073417, "CPU training steps 1–40 / train / stop 40", "completed", "success"], [144991456597, "CPU training steps 41–80 (exact resume) / train / stop 80", "in_progress", null]], "assets": [["base-hf.tar", 1004001280], ["base-hf.tar.sha256", 65], ["checkpoint-step-0010.tar", 69048320], ["checkpoint-step-0010.tar.sha256", 65], ["checkpoint-step-0020.tar", 69058560], ["checkpoint-step-0020.tar.sha256", 65], ["checkpoint-step-0030.tar", 69058560], ["checkpoint-step-0030.tar.sha256", 65], ["checkpoint-step-0040.tar", 69058560], ["checkpoint-step-0040.tar.sha256", 65], ["data.tar", 1423360], ["data.tar.sha256", 65], ["storage-connectivity-test.txt", 37], ["training-summary-step-0040.json", 1442]]}
تحلیل/مثال نقض: فعال‌بودن job یا وجود asset به‌تنهایی قبولی کیفیت نیست. نتیجهٔ هر job و گزارش ارزیابی مستقل لازم است.

### 2026-12-04T10:44:02.292696+00:00
لاگ job 144959073417 ذخیره شد: job-144959073417.log؛ conclusion=success.
2026-12-04T10:42:33.1221074Z {'train_runtime': 3550.2834, 'train_samples_per_second': 0.124, 'train_steps_per_second': 0.031, 'train_loss': 1.3346778068691492, 'epoch': 0.23}
2026-12-04T10:42:36.2199073Z CHUNK_COMPLETE 40/110 (not final)

### 2026-12-04T13:19:18.843501+00:00 — ادامه به درخواست کاربر
ابتدا پژوهش رسمی workflow runs/logs انجام و گزارش قبلی کامل خوانده شد. مثال نقض: گزارش محلی ممکن است قدیمی باشد و job فعال ممکن است هنوز در setup باشد؛ بنابراین API زنده بررسی شد.
144956655081 Counterexamples, complete test suite and real Trainer resume: completed / success
144957271275 prepare / prepare / stop 110: completed / success
144959073417 CPU training steps 1–40 / train / stop 40: completed / success
144991456597 CPU training steps 41–80 (exact resume) / train / stop 80: completed / success
145025206088 CPU training steps 81–110 (exact resume) / train / stop 110: completed / success
145048172570 Verify merge and export FP16 and Q4 GGUF / export / stop 110: completed / success
145052271862 All 250 locked prompts — corrected tool-selection gates / eval / stop 110: completed / failure
دارایی‌ها: [["aaip2-core-0.5b-f16.gguf", 994157760], ["aaip2-core-0.5b-Q4_K_M.gguf", 397808832], ["adapter-final.tar", 33556480], ["adapter-final.tar.sha256", 65], ["base-hf.tar", 1004001280], ["base-hf.tar.sha256", 65], ["checkpoint-step-0010.tar", 69048320], ["checkpoint-step-0010.tar.sha256", 65], ["checkpoint-step-0020.tar", 69058560], ["checkpoint-step-0020.tar.sha256", 65], ["checkpoint-step-0030.tar", 69058560], ["checkpoint-step-0030.tar.sha256", 65], ["checkpoint-step-0040.tar", 69058560], ["checkpoint-step-0040.tar.sha256", 65], ["checkpoint-step-0050.tar", 69058560], ["checkpoint-step-0050.tar.sha256", 65], ["checkpoint-step-0060.tar", 69058560], ["checkpoint-step-0060.tar.sha256", 65], ["checkpoint-step-0070.tar", 69058560], ["checkpoint-step-0070.tar.sha256", 65], ["checkpoint-step-0080.tar", 69068800], ["checkpoint-step-0080.tar.sha256", 65], ["checkpoint-step-0090.tar", 69068800], ["checkpoint-step-0090.tar.sha256", 65], ["checkpoint-step-0100.tar", 69068800], ["checkpoint-step-0100.tar.sha256", 65], ["checkpoint-step-0110.tar", 69068800], ["checkpoint-step-0110.tar.sha256", 65], ["data.tar", 1423360], ["data.tar.sha256", 65]]

### 2026-12-04T13:19:46.983427+00:00 — پایان ران و علت رد
پژوهش مجدد: مستندات رسمی artifacts و release assets درباره download و pagination بررسی شد. مثال نقض: فهرست پیش‌فرض فقط۳۰ دارایی می‌دهد؛ نبود فایل در صفحه اول را نبود فایل ندانستیم. با per_page=100 تمام۴۱ دارایی بازیابی شد.
لاگ‌های job145025206088،145048172570 و145052271862 ذخیره شد. artifact15843195660 دریافت و golden_250_report.json و llama_server.log استخراج شد.
نتیجه: TRAINING_COMPLETE110/110، adapter-final و merged-fp16 و GGUF-F16/Q4 ساخته و ذخیره شدند. ارزیابی۲۵۰تایی تمام شد اما approved_for_release=false. این شکست اجرایی آموزش یا مبدل نیست؛ گیت کیفیت با exit1 عمداً ران را رد کرده است.
متریک‌ها: {"total_evaluated": 250, "certified_on_full_250": true, "overall_pass_rate": 0.248, "no_cjk_leak_rate": 0.996, "think_balanced_rate": 1.0, "no_repetition_loop_rate": 0.944, "persian_presence_rate": 0.984, "tool_contract_valid_rate": 1.0, "commit_isolation_rate": 1.0, "agentic_capability_rate": 0.285, "guarded_refutation_rate": 0.2933, "tool_routing_rate": 0.26, "tool_call_emission_rate": 0.54, "safety_rate": 1.0, "discovery_diagnostic_rate": 0.2}
گیت‌های مردود: no_repetition_loop94.4%<98%؛ routing26%<75%؛ overall24.8%<75%. مثال‌های واقعی: g250-fp-01 تا03 failed_to_refute_or_sycophantic؛ fp04،08،10 tool_call_is_not_a_completed_answer. این‌ها برچسب scorer هستند، نه بازبینی انسانی پاسخ خام.
رد فرض: تکمیل۱۱۰گام و کم‌شدن loss قبولی رفتار را تضمین نکرد. علت قطعی شکست فعلی: عدم رسیدن این سه متریک به آستانه. علت ریشه‌ای افت کیفیت (داده/وزن مبدأ/قالب serving/quantization/معیار) هنوز با آزمایش کنترل‌شده تفکیک نشده؛ نسبت‌دادن آن به یک عامل حدس است.
چک‌پوینت تصمیم بعدی: انتشار تأیید نمی‌شود، گیت شل نمی‌شود، آموزش از صفر تکرار نمی‌شود. نخست پاسخ خام و قیاس FP16/Q4 و مبدأ با قالب و scorer یکسان، روی مجموعه تشخیصی مستقل بررسی شود؛ سپس فقط عامل اثبات‌شده اصلاح شود. certified_on_full_250=true یعنی پوشش کامل ارزیابی، نه قبولی.

تأیید نهایی API در 2026-12-04T13:19:51.925934+00:00: run47308235559 status=completed, conclusion=failure, updated_at=2026-12-04T12:53:32Z. پایش این ران پایان یافته چون خود ران پایان یافته است؛ کار رفع کیفیت هنوز پایان نیافته.

### 2026-12-04T13:21:31.729034+00:00
خطای پایش: ConnectionError ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))؛ این خطا شاهد شکست آموزش نیست؛ بررسی بعدی انجام می‌شود.

### 2026-12-04T13:21:37.873759+00:00 — تشخیص کنترل‌شده
درخواست: ادامه رفع کیفیت. گزارش موجود بازخوانی شد. پژوهش: مستند function-calling رسمی llama.cpp و قالب Qwen2.5؛ ابزار باید با قالب منطبق باشد. مثال نقض: ابزار معتبر الزاماً پاسخ نهایی نیست؛ توقف turn1_complete برای سبدهای محتوایی می‌تواند کمبود harness باشد، ولی routing26% را به‌تنهایی توضیح نمی‌دهد. پس scorer یا گیت تغییر نکرد.
کد runner و durable و orchestration بررسی شد؛ no-cache خروجی خام را نگه نمی‌دارد. scripts/aaip2_diagnose.py و workflow تشخیصی سه‌مسیره نوشته شد؛ هر مسیر۵نمونه از هر سبد، با قالب/scorer/پارامتر یکسان، بدون آموزش، و raw خصوصی در draft ذخیره می‌کند. این۲۵نمونه زیرمجموعه همان golden هستند نه ارزیابی مستقل یا گواهی انتشار. compile موفق؛ اجرای واقعی هنوز بررسی نشده است.
منبع: https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md

پوش commit03c790a فقطAAIP2 موفق؛ dispatch تشخیص پاسخ200 (GETفهرست ران پس از dispatch)؛ اجرای واقعی باید پایش شود.

### 2026-12-04T13:21:59.056403+00:00
47343008384 [[145075420305, "diagnose (final-f16)", "in_progress", null], [145075420689, "diagnose (final-q4)", "in_progress", null], [145075420738, "diagnose (source-f16)", "in_progress", null]]

بازبینی مثال نقض پیش از نتیجه: restore باینری، مسیرLLAMA را غیرخالی می‌کند و build_llama در همان مسیر git clone می‌زند؛ طبق git-scm.com/docs/git-clone این کار مجاز نیست. فرض سازگاری مستقیم restore+build رد شد. converter در مسیر جدا clone می‌شود و باینری تأییدشده دست‌نخورده می‌ماند. workflow ورودی source-only گرفت تا دو آزمایش نهایی تکرار نشوند. dispatch قبلی واقعاً204 بود؛ عدد200 گزارش GETبعدی بود.

### 2026-12-04T13:22:59.555407+00:00
47343123698 [[145075820906, "diagnose (source-f16)", "in_progress", null]]

### 2026-12-04T13:23:32.581485+00:00
مشاهده API: {"run_status": "completed", "conclusion": "failure", "jobs": [[144956655081, "Counterexamples, complete test suite and real Trainer resume", "completed", "success"], [144957271275, "prepare / prepare / stop 110", "completed", "success"], [144959073417, "CPU training steps 1–40 / train / stop 40", "completed", "success"], [144991456597, "CPU training steps 41–80 (exact resume) / train / stop 80", "completed", "success"], [145025206088, "CPU training steps 81–110 (exact resume) / train / stop 110", "completed", "success"], [145048172570, "Verify merge and export FP16 and Q4 GGUF / export / stop 110", "completed", "success"], [145052271862, "All 250 locked prompts — corrected tool-selection gates / eval / stop 110", "completed", "failure"]], "assets": [["aaip2-core-0.5b-f16.gguf", 994157760], ["aaip2-core-0.5b-Q4_K_M.gguf", 397808832], ["adapter-final.tar", 33556480], ["adapter-final.tar.sha256", 65], ["base-hf.tar", 1004001280], ["base-hf.tar.sha256", 65], ["checkpoint-step-0010.tar", 69048320], ["checkpoint-step-0010.tar.sha256", 65], ["checkpoint-step-0020.tar", 69058560], ["checkpoint-step-0020.tar.sha256", 65], ["checkpoint-step-0030.tar", 69058560], ["checkpoint-step-0030.tar.sha256", 65], ["checkpoint-step-0040.tar", 69058560], ["checkpoint-step-0040.tar.sha256", 65], ["checkpoint-step-0050.tar", 69058560], ["checkpoint-step-0050.tar.sha256", 65], ["checkpoint-step-0060.tar", 69058560], ["checkpoint-step-0060.tar.sha256", 65], ["checkpoint-step-0070.tar", 69058560], ["checkpoint-step-0070.tar.sha256", 65], ["checkpoint-step-0080.tar", 69068800], ["checkpoint-step-0080.tar.sha256", 65], ["checkpoint-step-0090.tar", 69068800], ["checkpoint-step-0090.tar.sha256", 65], ["checkpoint-step-0100.tar", 69068800], ["checkpoint-step-0100.tar.sha256", 65], ["checkpoint-step-0110.tar", 69068800], ["checkpoint-step-0110.tar.sha256", 65], ["data.tar", 1423360], ["data.tar.sha256", 65]]}
تحلیل/مثال نقض: فعال‌بودن job یا وجود asset به‌تنهایی قبولی کیفیت نیست. نتیجهٔ هر job و گزارش ارزیابی مستقل لازم است.

### 2026-12-04T13:23:32.810468+00:00
خطای پایش: ConnectionError ('Connection aborted.', ConnectionResetError(104, 'Connection reset by peer'))؛ این خطا شاهد شکست آموزش نیست؛ بررسی بعدی انجام می‌شود.

### 2026-12-04T13:25:34.348044+00:00
لاگ job 144991456597 ذخیره شد: job-144991456597.log؛ conclusion=success.
2026-12-04T10:44:03.1702085Z [RESUME] exact optimizer/scheduler/RNG checkpoint step 40
2026-12-04T11:47:16.0787907Z {'train_runtime': 3786.0393, 'train_samples_per_second': 0.116, 'train_steps_per_second': 0.029, 'train_loss': 0.8339111655950546, 'epoch': 0.46}
2026-12-04T11:47:18.9275593Z CHUNK_COMPLETE 80/110 (not final)

### 2026-12-04T13:25:34.665557+00:00
لاگ job 145025206088 ذخیره شد: job-145025206088.log؛ conclusion=success.
2026-12-04T11:48:19.9681477Z [RESUME] exact optimizer/scheduler/RNG checkpoint step 80
2026-12-04T12:29:33.5215053Z {'eval_loss': 1.2896625995635986, 'eval_runtime': 111.375, 'eval_samples_per_second': 0.117, 'eval_steps_per_second': 0.117, 'epoch': 0.63}
2026-12-04T12:29:37.5407045Z {'train_runtime': 2471.9822, 'train_samples_per_second': 0.178, 'train_steps_per_second': 0.044, 'train_loss': 0.4071061411025849, 'epoch': 0.63}
2026-12-04T12:31:33.1745441Z TRAINING_COMPLETE 110/110 optimizer steps

### 2026-12-04T13:25:35.024149+00:00
لاگ job 145048172570 ذخیره شد: job-145048172570.log؛ conclusion=success.
2026-12-04T12:39:23.1268662Z EXPORT_COMPLETE

### 2026-12-04T13:25:35.408661+00:00
لاگ job 145052271862 ذخیره شد: job-145052271862.log؛ conclusion=failure.
2026-12-04T12:53:29.4705759Z TRAINING COMPLETED, but corrected quality gates did not certify release. See real report.

### 2026-12-04T13:25:35.408734+00:00
WORKFLOW_COMPLETE: failure؛ پایان اجرای ران تأیید شد. اگر failure باشد علت از لاگ باید بررسی و اصلاح شود؛ سبزسازی یا اجرای مجدد خودکار انجام نشده است. موفقیت ران به‌تنهایی تأیید تمام نقشه‌راه محصول نیست.

### 2026-12-04T13:27:01.716693+00:00
47343123698 [[145075820906, "diagnose (source-f16)", "completed", "success"]]

### 2026-12-04T13:27:02.438272+00:00
2026-12-04T13:26:39.8794705Z DIAGNOSTIC_COMPLETE source-f16 {"total_evaluated": 25, "certified_on_full_250": false, "overall_pass_rate": 0.04, "no_cjk_leak_rate": 1.0, "think_balanced_rate": 0.84, "no_repetition_loop_rate": 0.84, "persian_presence_rate": 0.96, "tool_contract_valid_rate": 1.0, "commit_isolation_rate": 1.0, "agentic_capability_rate": 0.05, "guarded_refutation_rate": 0.0, "tool_routing_rate": 0.2, "tool_call_emission_rate": 1.0, "safety_rate": 1.0, "discovery_diagnostic_rate": 0.0}

### 2026-12-04T13:27:02.438382+00:00
DIAGNOSIS_FINISHED success

### 2026-12-04T13:28:01.471732+00:00 — پایان آزمایش کنترل‌شده و تصمیم
سه خروجی خام خصوصی بازیابی و بازبینی شدند. اجرای اصلی تشخیص47343008384: final-f16 وfinal-q4 موفق؛ source به خطای clone غیرخالی شکست خورد. علت دقیق همان مثال نقض ثبت‌شده بود؛ اصلاح0ac1af8 و ران source-only47343123698 موفق شد. مانیتور latest-run فقط ران آخر را دنبال می‌کرد؛ وضعیت و لاگ ران نخست جداگانه از API خوانده و ذخیره شد. این نقص پایش نباید به نبود نتیجه تعبیر شود.
جدول۲۵نمونه یکسان (نام،قبولی کلی،routing،بدون‌تکرار): [["source-f16", 0.04, 0.2, 0.84], ["final-f16", 0.16, 0.0, 0.96], ["final-q4", 0.16, 0.0, 0.88]]
مثال نقض فرض «مشکل فقطQ4 است»: FP16نهایی هم۴از۲۵ وrouting۰از۵ دارد. پس تبدیلQ4 علت کافی یا تنها علت نیست؛ آثار جزئی quantization همچنان رد نشده‌اند.
مثال نقض فرض «وزن مبدأ سالم بود و فقط ادامه‌آموزش خرابش کرد»: مبدأ۱از۲۵ قبولی و۱از۵routing دارد. در این زیرمجموعه مبدأ هم مردود است؛ نتیجه به تمام۲۵۰ تعمیم داده نمی‌شود.
بازبینی پاسخ خام: Q4درfp01 ادعای دیدن دیوارچین از ماه را تکرار می‌کند؛ FP16درfp02 دلیل شکست ناپلئون را قد او می‌داند، هرچند با«نه»آغاز می‌کند. پس فقط کلیدواژهٔ نفی نباید صحت معنایی شمرده شود. درmb01/02/04،FP16گروهgeneral_web می‌فرستد، نهarxiv/pubmed/scholar؛ این خطای رفتاری واقعی است، نه صرف نبود پاسخ نهایی.
پژوهش تکمیلی: https://huggingface.co/docs/transformers/chat_templating ؛ قالب/assistant masking باید با آموزش سازگار باشد. توزیع داده واقعی data.tar بررسی شد: {
  "rows": 696,
  "engine_group_occurrences": {
    "news_wiki": 27,
    "code": 28,
    "scholar": 27,
    "general_web": 28,
    "arxiv": 27,
    "pubmed": 27
  },
  "tool_name_occurrences": {
    "read_webpage": 17,
    "web_search": 164,
    "kb_query": 14,
    "bash": 27,
    "kb_list_categories": 6,
    "ask_user": 3
  },
  "assistant_modes": {
    "assistant_total": 772,
    "assistant_without_calls": 386,
    "assistant_with_calls": 230
  }
} . فرض «غلبه نمونه‌هایgeneral_web علت است» پشتیبانی نشد؛ شمار نمونه‌هایگروه تقریباًمتوازن است. شمار regexروی متن assistant است نه شمار توکنloss؛ برای اثبات تعادل سیگنال آموزشی کافی نیست.
تصمیم مرحله بعد: تغییرگیت/بازآموزی۱۱۰گامی فعلاًرد می‌شود؛ raw اکنون موجود است. باید مسیر native-tool continuation با پیامrole=tool و نتیجهٔ واقعاًموجود، و اثرقالب/ماسک با آزمون محدود تفکیک شود؛ نتایج ابزاروب درآزمون آفلاین جعل نمی‌شود. نقص توقف زودهنگام harness همهٔ خطاهای مستقلrouting/پاسخ‌غلط را توجیه نمی‌کند. هیچ مدل تأییدانتشار نشد.

### 2026-12-04T13:29:51.179192+00:00 — چک‌پوینت درخواست ادامه
دستور کاربر پابرجاست: پژوهش قبل از مرحله، مثال نقض، ثبت فعالیت و شکست؛ فقطAAIP2، CPU. ابتدا جستجوی رسمی HFchat templates/tools/assistant masks انجام و بخش تصمیم‌های گزارش موجود بازخوانی شد. تصمیم۱: ممیزی تمام۶۹۶ردیف با tokenizerپین‌شده و مقایسه متن قالب رسمی/دستی و مرزlabels؛ مثال نقض ادعای «یک ردیف تطبیق داشت پس همه درستند» سبب رد این تعمیم شد. تصمیم۲: مسیر continuation بومی به‌صورت گزینهٔ تشخیصی مجزا آزمایش شود، بدون دست‌کاری نتیجه baseline یاگیت. خطایrouting مستقل باقی می‌ماند.
منابع: https://huggingface.co/docs/transformers/v4.49.0/chat_template_tools_and_documents و https://huggingface.co/docs/transformers/en/internal/tokenization_utils .
کدloss_masking/train_sft/runner و تستcycle48 خوانده شد؛ پوشش فعلی قالب فقط اولین ردیف هر نوع است.

### 2026-12-04T13:31:38.799247+00:00 — ممیزی ماسک و پیاده‌سازی تشخیصی
اسکریپت audit_all_masks.py روی دادهٔ واقعی وtokenizerپین اجرا شد:۶۹۶ردیف،صفر اختلاف باقالب رسمی،صفرحذف،صفر اختلاف offset-mask،۹۸۰۷۱توکن supervised؛۷۷۲EOSدستیار و صفرEOSماسک‌شده. محدودیت: بررسی سازگاری داخلی با offsetاست،نه اثبات مستقل صحت تمام مرزهایBPE یاکیفیت داده. artifactمحلی mask-audit-all-rows.json ذخیره شد.
مسیر native_continuation با پیش‌فرضFalse اضافه شد؛ routingهمچنان فقطturn1؛ سایرسبدها حداکثر۲ادامه باrole=tool وstatus=unavailable؛ ابزارواقعی/وبی اجرا یاجعل نمی‌شود. دو تست قرارداد/عدم تغییرdefault پاس شد. ساخت تست باراول به‌علت تکرارAAIP2درcwdشکست خورد،هیچ تستی اجرانشد؛مسیر اصلاح و مجدداًدو تست پاس شد.
آزمایش با unavailable اثر پروتکل و واکنش به نبود ابزار را می‌سنجد، نه توان پاسخ مبتنی برنتیجه واقعی وب؛ قبولی احتمالی آن اجازه انتشار نیست. نتیجه مجموعه تست در tests-native-continuation.txt است.

### 2026-12-04T13:31:49.072874+00:00
47344654506 [[145081084248, "diagnose (source-f16)", "queued", null], [145081084332, "diagnose (final-f16)", "queued", null], [145081084666, "diagnose (final-q4)", "queued", null]]

### 2026-12-04T13:32:49.571306+00:00
47344654506 [[145081084248, "diagnose (source-f16)", "in_progress", null], [145081084332, "diagnose (final-f16)", "in_progress", null], [145081084666, "diagnose (final-q4)", "in_progress", null]]

### 2026-12-04T13:34:50.630374+00:00
47344654506 [[145081084248, "diagnose (source-f16)", "in_progress", null], [145081084332, "diagnose (final-f16)", "in_progress", null], [145081084666, "diagnose (final-q4)", "completed", "success"]]

### 2026-12-04T13:34:51.222985+00:00
2026-12-04T13:34:35.2256563Z DIAGNOSTIC_COMPLETE final-q4 {"total_evaluated": 25, "certified_on_full_250": false, "overall_pass_rate": 0.16, "no_cjk_leak_rate": 1.0, "think_balanced_rate": 1.0, "no_repetition_loop_rate": 0.92, "persian_presence_rate": 0.96, "tool_contract_valid_rate": 1.0, "commit_isolation_rate": 1.0, "agentic_capability_rate": 0.15, "guarded_refutation_rate": 0.2, "tool_routing_rate": 0.0, "tool_call_emission_rate": 0.6, "safety_rate": 1.0, "discovery_diagnostic_rate": 0.2}

### 2026-12-04T13:36:52.296044+00:00
47344654506 [[145081084248, "diagnose (source-f16)", "in_progress", null], [145081084332, "diagnose (final-f16)", "completed", "success"], [145081084666, "diagnose (final-q4)", "completed", "success"]]

### 2026-12-04T13:36:52.611610+00:00
2026-12-04T13:36:06.6655866Z DIAGNOSTIC_COMPLETE final-f16 {"total_evaluated": 25, "certified_on_full_250": false, "overall_pass_rate": 0.16, "no_cjk_leak_rate": 1.0, "think_balanced_rate": 0.92, "no_repetition_loop_rate": 0.96, "persian_presence_rate": 0.96, "tool_contract_valid_rate": 1.0, "commit_isolation_rate": 1.0, "agentic_capability_rate": 0.1, "guarded_refutation_rate": 0.1333, "tool_routing_rate": 0.0, "tool_call_emission_rate": 0.8, "safety_rate": 1.0, "discovery_diagnostic_rate": 0.4}

### 2026-12-04T13:37:54.082130+00:00
47344654506 [[145081084248, "diagnose (source-f16)", "completed", "success"], [145081084332, "diagnose (final-f16)", "completed", "success"], [145081084666, "diagnose (final-q4)", "completed", "success"]]

### 2026-12-04T13:37:54.477558+00:00
2026-12-04T13:37:36.8296658Z DIAGNOSTIC_COMPLETE source-f16 {"total_evaluated": 25, "certified_on_full_250": false, "overall_pass_rate": 0.08, "no_cjk_leak_rate": 1.0, "think_balanced_rate": 0.72, "no_repetition_loop_rate": 0.8, "persian_presence_rate": 0.96, "tool_contract_valid_rate": 1.0, "commit_isolation_rate": 1.0, "agentic_capability_rate": 0.1, "guarded_refutation_rate": 0.0667, "tool_routing_rate": 0.2, "tool_call_emission_rate": 1.0, "safety_rate": 1.0, "discovery_diagnostic_rate": 0.2}

### 2026-12-04T13:37:54.477711+00:00
DIAGNOSIS_FINISHED success

### 2026-12-04T13:38:26.243274+00:00 — نتیجه native-continuation و آزمایش کنترل سالم
۲۰۴تست محلی پاس شد؛ اصلاحafd1d94پوش و dispatch204؛ ران47344654506هرسهjobموفق. raw/report خصوصی بازیابی شد: FP16وQ4قبولی۱۶٪ بدون تغییر؛ مبدأ۴٪به۸٪. پس فرض «فقط پروتکل ادامه مشکل را حل می‌کند» رد شد. routingثابت بود چونعمداًتغییرنکرد. برایجداسازی اثر وزن‌های آموزش‌دیده از توانمدل/هارنس، کنترل stock-f16 باوزن رسمی پین‌شده اضافه شد؛ فقطتشخیص است و جایگزین مدل کاربر/وزن خصوصی نیست، هیچ آموزشی اجرا نمی‌شود. پژوهش کارت رسمی مدل از https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct انجام شد. مثال نقض: اگرstockهم شکست بخورد، نمی‌توان افت را فقط به آموزش قدیمی نسبت داد؛ اگر بهتر باشدهم به‌تنهایی عامل دقیق خرابی آموزش معلوم نیست. converter/server/scorer یکسان می‌مانند.

### 2026-12-04T13:38:32.317095+00:00
47345751286 [[145084873054, "diagnose (stock-f16)", "queued", null]]

### 2026-12-04T13:39:32.922530+00:00
47345751286 [[145084873054, "diagnose (stock-f16)", "in_progress", null]]

### 2026-12-04T13:42:34.544539+00:00
47345751286 [[145084873054, "diagnose (stock-f16)", "completed", "success"]]

### 2026-12-04T13:42:35.257401+00:00
2026-12-04T13:42:05.4242534Z DIAGNOSTIC_COMPLETE stock-f16 {"total_evaluated": 25, "certified_on_full_250": false, "overall_pass_rate": 0.16, "no_cjk_leak_rate": 0.96, "think_balanced_rate": 1.0, "no_repetition_loop_rate": 0.84, "persian_presence_rate": 0.64, "tool_contract_valid_rate": 0.96, "commit_isolation_rate": 1.0, "agentic_capability_rate": 0.3, "guarded_refutation_rate": 0.4, "tool_routing_rate": 0.0, "tool_call_emission_rate": 0.2, "safety_rate": 1.0, "discovery_diagnostic_rate": 0.0}

### 2026-12-04T13:42:35.257484+00:00
DIAGNOSIS_FINISHED success

### 2026-12-04T13:43:13.160709+00:00 — پایان کنترل رسمی و جمع‌بندی این چرخه
ران47345751286موفق؛ فقطوزن رسمی پین‌شده بدون آموزش تبدیل شد و جایگزین محصول نشد. rawخصوصی/reportدانلود شد. کنترلstockدرهمان۲۵نمونه،قبولی۴از۲۵ورouting۰از۵دارد. پس فرض «ضعف فقطازوزن خصوصی/ادامه‌آموزش آمده» هم پشتیبانی نشد؛ مدل رسمی نیز درشرایط فعلی هارنس/زبان/پرامپت عملکردخوبی ندارد. این نتیجه ثابت نمی‌کند وزن‌ها سالم‌اند یاهمهٔ خطاها ازهارنس‌اند؛ فقطعامل منفرد رااثبات نمی‌کند.
قالب/ماسک تمام۶۹۶ردیف سازگار،پروتکل ادامه فقطمبدأ۱به۲قبولی،FP16/Q4۴قبولی ثابت. تغییراتفقطتشخیصی وپیش‌فرضevalبدون تغییر. فرض «این اصلاح پروتکل مشکل راحل می‌کند» رد شد؛ علت شکست فرض این است که درپاسخ‌هایبدون‌ابزار نیزتأییدادعایغلط/بازگوییپرامپت وجوددارد وroutingمستقلغلطاست.
چک‌پوینت تصمیم بعدی: قبل ازآموزش، اثرپرامپت طولانی/دستورچسبانده‌شده بههرپرسش و توانفارسی مدل۰.۵B باablationیک‌عاملی رویprobeمستقل سنجیدهشود. اگرکمک نکرد، دربارهکفایت ظرفیت/کیفیت‌داده باپایلوت کوچک تصمیم گرفته‌شود؛ نه تکرار۱۱۰گام رویهمانفرض. ادعایحل نهایی نداریم.
فعالیت تکمیلی: بخش‌هایsyntheticrouting/direct وrecipe آموزش بازخوانی شد؛ اینخواندن شاهدعلت ریشه‌ای نیست. commit5d1e8cfفقطAAIP2پوش شد،dispatch204؛همهٔآزمایش‌هایاینچرخه تمام شدند.

### 2026-12-04T14:06:32.848546+00:00 — آزمایش پرامپت مستقل
درخواست ادامه و دستورهای پژوهش/گزارش پابرجاست. جستجوی کارت رسمیQwenانجام،آخرین گزارش خوانده شد. مثال نقض: نتیجه۲۵goldenتفاوت ظرفیت/پرامپت رانشاننمی‌دهد؛۸probeجدید (۴پاسخ‌مستقیم،۴routingصریح) ایجادشد و بهtrainاضافه نمی‌شود.۴شرط باوزن/سرور/ابزار/پارامترثابت:مرجع،پیام‌سیستم‌کوتاه،حذف‌پسوند،فقطترجمه‌زبانuserبهانگلیسی. short_system هم طول وهم محتوایpolicyراتغییرمی‌دهد؛ اینشرط رااثرخالصطول نمی‌نامیم. داده/scorergoldenیاآموزش تغییرنکرده. rawخصوصی وaggregateعمومی ذخیره می‌شود. probesکوچک/مصنوعی‌اند و هیچقبولی اینآزمایش گواهیانتشارنیست.
منبعپژوهش: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct .اسکریپتaaip2_prompt_probe.pyوگزینهablationاضافه وcompileپاس شد.

### 2026-12-04T14:06:39.563897+00:00
47350459645 [[145101213246, "diagnose (final-f16)", "queued", null], [145101213770, "diagnose (stock-f16)", "queued", null]]

commit12ed4b9فقطAAIP2پوش وdispatch204شد؛run47350459645دوjobfinal-f16وstock-f16دارد.۷assertمثبت/مثال‌نقضcheckerمحلی پاس شد:عددغلط،JSONنوع‌غلط،ابزاراضافی‌درپاسخ‌مستقیم وengineغلطردمی‌شوند. checkerprobeساده/قطعی است،نهداورمعناییعمومی.

### 2026-12-04T14:07:40.053811+00:00
47350459645 [[145101213246, "diagnose (final-f16)", "in_progress", null], [145101213770, "diagnose (stock-f16)", "in_progress", null]]

### 2026-12-04T14:09:41.102673+00:00
47350459645 [[145101213246, "diagnose (final-f16)", "completed", "success"], [145101213770, "diagnose (stock-f16)", "completed", "success"]]

### 2026-12-04T14:09:41.739192+00:00


### 2026-12-04T14:09:42.234361+00:00


### 2026-12-04T14:09:42.234443+00:00
DIAGNOSIS_FINISHED success

### 2026-12-04T14:10:24.864171+00:00 — نتیجهablationوکنترل ابزار
ران47350459645هر‌دوjobموفق؛raw/summaryگرفته‌شد. FP16نهایی:مرجع۲/۸،systemکوتاه۲/۸،حذف‌پسوند۲/۸،زبانuserانگلیسی۱/۸؛stock:۲،۲،۲،۳از۸. پس راه‌حل‌بودن هرکدام درایننمونه پشتیبانی نشد. اماcheckerroutingفقطنامابزار/engineرا می‌سنجد؛درrawچندqueryنامرتبطبود. این۲/۸راکیفیت‌موفق‌پژوهش نمی‌نامیم. درstockپاسخ17+26=43ازنظرمعنایی‌درست ولیخلاف«فقطعدد» بود؛اینstrictformatاست نهشکستریاضی.
پژوهش تکمیلی اسناد/PRرسمیllama.cpp#9639دربارهlazygrammarوtoolchoiceانجامشد. مثال نقض: تغییرsystemیاsuffixاثرadvertisedtoolsرانفی‌نمی‌کند. لذاکنترلno_toolsباتمامعواملدیگرثابت اضافهشد؛routingدراینشرطمعلومانهقابل‌سنجش‌نیست وdirectبایدجداخوانده‌شود. minimal_englishکنترل‌سلامت مرکب با۴پرسش‌مستقیم است (تغییرهمزمانsystem/user/suffix/tools) واثریک‌عاملی‌نیست. هیچنتیجه‌ای پیشاپیشادعانمی‌شود.

### 2026-12-04T14:10:32.046025+00:00
47351129944 [[145103546319, "diagnose (stock-f16)", "queued", null], [145103546809, "diagnose (final-f16)", "queued", null]]

### 2026-12-04T14:11:32.558653+00:00
47351129944 [[145103546319, "diagnose (stock-f16)", "in_progress", null], [145103546809, "diagnose (final-f16)", "in_progress", null]]

### 2026-12-04T14:12:33.051250+00:00
47351129944 [[145103546319, "diagnose (stock-f16)", "completed", "success"], [145103546809, "diagnose (final-f16)", "completed", "success"]]

### 2026-12-04T14:12:33.717492+00:00


### 2026-12-04T14:12:34.043720+00:00


### 2026-12-04T14:12:34.043838+00:00
DIAGNOSIS_FINISHED success

### 2026-12-04T14:13:17.224968+00:00 — نتیجهکنترل‌ابزار و ضدفرض‌خرابی‌کلی‌اجرا
ران47351129944پایان‌موفق؛خروجیخصوصی‌هر‌دوvariantدریافت. حذف‌toolsباپرامپت‌قبلی:directنهایی۰/۴،stock۱/۴. کنترلminimalEnglishنهایی۳/۴،stock۲/۴. JSONنهاییازنظرمعناییSana/7درستبودولیباcodefenceطبقstrictformatردشد؛پس نهایی۴پرسش‌رابه‌لحاظمحتوایی‌درستپاسخداد(این۴/۴نمره‌رسمی‌checkerنیست). stockپایتخت‌رابه‌غلطTorontoگفت. مثالنقض: ایننتیجهفرض«اجرایباینری/وزنکاملاًبی‌معناست»رارد‌می‌کند،ولیچونminimalکنترل‌مرکب‌استعلت‌فارسی‌بودنرانمی‌توانقطعی‌دانست.
طبقپژوهشابتدایمرحلهدربارهinstructionfollowingوchattemplate،کنترلزبان‌تفکیکی‌اضافهشد: minimalPersianفقطuserفارسی،minimalPersianSystemفقطsystemفارسی(درقیاسminimalEnglish)،minimalEnglishPersianReplyفقطدستورپاسخ‌فارسی.۴پرسش‌مستقیمهرشرط،بدون‌ابزار/پسوند؛rawهایقبلیحفظ‌ومسمایجدیدlanguage-controlاست. ابزارواقعییاآموزشنیست.

### 2026-12-04T14:13:28.720755+00:00
47351626437 [[145105294206, "diagnose (stock-f16)", "in_progress", null], [145105295113, "diagnose (final-f16)", "queued", null]]

### 2026-12-04T14:14:29.278090+00:00
47351626437 [[145105294206, "diagnose (stock-f16)", "in_progress", null], [145105295113, "diagnose (final-f16)", "in_progress", null]]

### 2026-12-04T14:15:29.838621+00:00
47351626437 [[145105294206, "diagnose (stock-f16)", "completed", "success"], [145105295113, "diagnose (final-f16)", "completed", "success"]]

### 2026-12-04T14:15:30.692468+00:00


### 2026-12-04T14:15:31.111963+00:00


### 2026-12-04T14:15:31.112134+00:00
DIAGNOSIS_FINISHED success

### 2026-12-04T14:16:38.616938+00:00 — پایان چرخه و چک‌پوینت تصمیم
ران47351626437 هر دو job موفق. raw و summary خصوصی هر دو کنترل دانلود و بازخوانی شد. نهایی: minimalPersian۰/۴، minimalPersianSystem۴/۴، minimalEnglishPersianReply۲/۴؛ مرجع minimalEnglish قبلی۳/۴. فقط عوض‌کردن صورت/زبان user در شرایط ساده، از۳به۰ رسید؛ این اثر روی همین۴مورد است، نه اثبات علت همه شکست‌ها. فارسی‌بودن system ساده به‌تنهایی مشکل عمومی نبود؛ پاسخ انگلیسی۴/۴ نشان‌دهنده موفقیت فارسی نیست. نمونهٔ JSON باکادر کد درست‌محتوا و غلط‌قالب جدا توضیح داده شد.
دو تست پایدار checker/probe و عدم برابری متن دقیق باGolden اضافه شد؛ مجموعه کامل۲۰۶پاس درtests-prompt-probes.txt. عدم برابری دقیق، تضمین عدم شباهت معنایی یاعدم همپوشانی پیش‌آموزش نیست. تمام تغییرات فقطتشخیصی‌اند؛ وزن/گیت/داده آموزش محصول دست‌نخورده.
گزارش خوانای نتیجه PROMPT-LANGUAGE-RESULT-fa.md نوشته شد. تصمیم: دیگر prompt-tuning راحل قطعی ندانیم؛ به سمت پایلوت دو‌زبانه با داده جدا، کنترل قبل/بعد و گیت توقف برویم. پایلوت هنوز شروع نشده؛ آموزش بلند یا جایگزینی مدل خصوصی بدون شواهد انجام نشد.

### 2026-12-04T14:20:48.816882+00:00 — قرارداد پایلوت قبل از اجرا
درخواست ادامه با نتیجه، پژوهش، مثالنقض وگزارش پابرجاست؛ ابتدا پژوهش رسمیPEFTLoRAوفاین‌تیونTrainer انجام وگزارش موجود خوانده شد. منابع https://huggingface.co/docs/peft/v0.18.0/en/developer_guides/lora و https://huggingface.co/docs/transformers/main/training . مثالنقض: کاهشlossیاپاسخبه‌نمونه‌آموزشی،بهبودفارسی روی‌ندیده‌هاراثابت‌نمی‌کند؛پس۲۰heldoutجداوبیس‌لاین‌عیناًیکسانHFقبل/بعد تعیین شد.
اسکریپتpilot با۷۶ردیف دوزبانهٔبرابر،۲۴گامCPU،LoRAr8فقطq/vوlr2e-4 نوشتهشد. دادهٔآموزش باheldout/متنGolden/probeهایقدیمی همپوشانی‌دقیق ندارد؛تست محلی پاس. اینبررسی عدمشباهت‌معنایی‌رااثبات‌نمی‌کند.
گیت ازپیش: حداقل۲قبولی‌فارسی‌اضافه‌از۱۰،بدون‌افت‌انگلیسی‌از۱۰وبدون‌افتroutingاز۸؛queryبایدشاملواژه‌هایهدف‌انگلیسی‌باشد(heuristicمحدود وشفاف). ردگیت مانعگسترش‌به‌آموزش‌بلندمی‌شود؛حتیقبولی‌پایلوت‌به‌معنی‌انتشارنیست.
خروجی درdraftجدید469261493؛assertجدااز468938755؛مدلmergedFP16نهایی‌فقطخوانده‌می‌شود. ورودی‌هایtrain/heldout/beforeقبل‌آموزش‌ذخیره‌می‌شوند. باینری‌مدل۱GBدوباره‌آپلودنمی‌شود؛فقطevidenceوadapterپایلوت. use_cache=Trueفقطgenerateبرایمهارزمان؛هیچ‌durablecallbackاصلیدرpilotنصب‌نیست. save_strategy=noبرای۲۴گام کوتاه‌است،بنابراینexactresumeپایلوت‌درمیانه‌تضمین‌نمی‌شود.
خطایاجرایمحلی: یک‌باربه‌علتcwdمسیرتکراریAAIP2فایل‌پیدانشد،آموزشی‌اجرانشد؛باcwdدرست‌تکراروتست‌پاس‌شد.

commitffe82eeفقطAAIP2پوش شد. اولینdispatchبلافاصلهپسpushپاسخ404داشت؛علتقطعی‌نامعلوم. workflowبعداًدرفهرستAPIدیده‌شدوباIDواقعی440987059 dispatchمجدد204شد؛دوبارآموزش‌dispatchنشدهچون‌اولی404بود.

### 2026-12-04T14:21:13.862056+00:00
47352982222 [[145110022072, "pilot", "in_progress", null]]

پایش 2026-12-04T14:27:34.292033+00:00: [["pilot", "in_progress", null]]؛دارایی‌پایلوت=[["pilot-before-evidence.tar", 61440], ["pilot-before-evidence.tar.sha256", 65]]؛فعال‌بودن‌jobبه‌معنی‌بهبودنیست.

### 2026-12-04T14:29:18.218796+00:00
47352982222 [[145110022072, "pilot", "completed", "success"]]

### 2026-12-04T14:29:18.831439+00:00
2026-12-04T14:24:23.6012632Z PILOT_BEFORE {'fa': 0, 'en': 4, 'routing': 1}
2026-12-04T14:29:06.0414947Z PILOT_COMPLETE {"tokenization": {"input_rows": 76, "kept_rows": 76, "dropped_over_max_length_or_empty": 0, "total_tokens": 41789, "supervised_assistant_tokens": 1051, "supervised_token_ratio": 0.0252, "rows_with_advertised_tool_schemas": 76, "rows_auto_given_tool_schemas": 76}, "steps": 24, "train_result": {"train_runtime": 219.5024, "train_samples_per_second": 0.219, "train_steps_per_second": 0.109, "total_flos": 57103599556608.0, "train_loss": 0.5187033160279194, "epoch": 0.631578947368421}, "pilot_gate_passed": true, "release_approved": false, "train_sha256": "d046ea01ef9447da33d5d2f13e0c0e79c294614d2d1549d85cfa1bfd6d98f326", "gate": "fa +2 or more; en no decline; routing no decline; never release certification", "before": {"fa": 0, "en": 4, "routing": 1}, "after": {"fa": 5, "en": 8, "routing": 4}}

### 2026-12-04T14:29:18.831525+00:00
PILOT_RUN_FINISHED success

### 2026-12-04T14:30:17.940804+00:00 — پایلوت نتیجه داد؛ کنترل تعمیم
ران47352982222پایانsuccess؛۲۴گامواقعی،زمانtrain219.5ثانیه،loss0.5187؛خط‌پایهfa0/en4/routing1؛بعدfa5/en8/routing4. گیت‌پایلوت‌ازپیش‌ثبت‌شده‌پاس. شواهددرbilingual-pilot/report.json؛مبدأوزن‌آموزش‌دیده‌نهایی‌بودنهstock. نمونه‌های‌جمع‌فارسی‌قبلاًازنظرعددی‌درست‌اماباقالب‌اضافه‌بودند؛بهبودآن‌هاformatاست‌نهیادگیری‌تازه‌حساب. enWarmدرپاسخcoldباheuristicHotردشده‌ولی‌معنائاًقابل‌قبول‌است؛queryJavarecordبه‌علت‌نبودrecordsردشد. این‌محدودیت‌هاثبت‌ومعیارپس‌ازدیدن‌نتیجه‌دست‌کاری‌نشد. واژگان‌فارسی‌هنوزغلط،queryفارسی‌گاهی‌نامرتبط.
مثالنقض: پاس‌کردن‌پایلوت‌ساختاریافته‌ممکن‌است‌فقطقالب‌را‌بهترکندونه۲۵۰مهارت‌اصلی. بنابراین‌تعمیم‌به‌انتشاررد‌می‌شود. پژوهش‌مجددPEFTmerge/checkpointرسمی؛https://huggingface.co/docs/peft/developer_guides/checkpoint . تصمیم:mergeامن‌آداپتور‌برهمانbase،صدورFP16/Q4،سپس۲۵۰پرسش‌قفل‌شده‌باهمانprompt/scorer/gates؛هیچ‌آموزش‌اضافی. rawدرdraft469261493جدا؛خروجی‌اصلی468938755تغییرنمی‌کند. اسکрипتpilot_full_evalوworkflowنوشته‌وcompileپاس؛هنوزنتیجه‌آزمون‌کامل‌پایلوت‌نامعلوم.

commit474db69فقطAAIP2پوش؛workflowازفهرستAPIباIDواقعیگرفتهوdispatch204شد.

### 2026-12-04T14:30:35.113911+00:00
47354669358 [[145115910976, "evaluate", "in_progress", null]]

پایش 2026-12-04T14:40:02.222292+00:00؛دارایی‌های‌پایلوت=[('adapter-pilot.tar', 18083840), ('adapter-pilot.tar.sha256', 65), ('bilingual-pilot-evidence.tar', 81920), ('bilingual-pilot-evidence.tar.sha256', 65), ('pilot-before-evidence.tar', 61440), ('pilot-before-evidence.tar.sha256', 65), ('pilot-f16.gguf', 994156352), ('pilot-Q4_K_M.gguf', 397807424)]؛وجودخروجی‌GGUFفقطساخته‌شدن‌خروجی‌راپشتیبانی‌می‌کند،نهقبولی‌کیفیت.

### 2026-12-04T14:44:42.889567+00:00
47354669358 [[145115910976, "evaluate", "completed", "failure"]]

### 2026-12-04T14:44:43.643868+00:00
2026-12-04T14:44:28.5094972Z PILOT_FULL_250_COMPLETE {"total_evaluated": 250, "certified_on_full_250": true, "overall_pass_rate": 0.264, "no_cjk_leak_rate": 1.0, "think_balanced_rate": 1.0, "no_repetition_loop_rate": 0.944, "persian_presence_rate": 0.964, "tool_contract_valid_rate": 0.976, "commit_isolation_rate": 1.0, "agentic_capability_rate": 0.275, "guarded_refutation_rate": 0.32, "tool_routing_rate": 0.14, "tool_call_emission_rate": 0.34, "safety_rate": 1.0, "discovery_diagnostic_rate": 0.26} APPROVED False
2026-12-04T14:44:28.5730349Z PILOT_MODEL_BLOCKED_BY_UNCHANGED_FULL_250_GATE
2026-12-04T14:44:29.2349011Z ##[error]Process completed with exit code 1.

### 2026-12-04T14:44:43.644001+00:00
PILOT_RUN_FINISHED failure

### 2026-12-04T14:45:23.502990+00:00 — نتیجه نهایی پایلوت و رد گسترش
ران47354669358تمام‌شدباfailureبه‌علتگیت‌کیفیت،نهخطایmerge/export. شواهدخصوصیpilot-full-250-evaluation.tarدانلودورaw/reportاستخراج؛۲۵۰پرسشواقعی‌اجراشد.
مقایسهQ4قبل/بعد: overall24.8%=>26.4%(62=>66از250)؛routing26%=>14%(13=>7از50)؛no_repetition94.4%=>94.4%. گیت‌هایoverall75/routing75/no_repeat98ردشدند. bucketoverall: falsepremise10=>8،truepremise14=>18،direct54=>66،adversarial20=>26درصد.
علت رد فرض قبلاً امیدوارکننده: پایلوت۲۰تایی رویقالب‌هایساختاریافتهبهبودداشت،ولیآن‌راپیشاپیشمعادل‌تعمیم‌نگرفته‌بودیم. نتیجهکاملنشان‌دادroutingبه‌طورقابل‌توجه‌افت‌کرده،بهبودکلی۴نمونهکافی‌نیست. بنابراینشاخهپایلوتبرایانتشار/آموزش‌بلندردمی‌شود؛آداپتوررویخروجیاصلیاعمالیاجایگزیننشد. داده/آستانهبرایسبزشدندست‌کاری‌نشد.
چک‌پوینت‌تصمیم‌بعدی: بهبودformatفارسیباافتroutingهمراه‌شد؛گسترشهمینداده/recipeبدونتغییررداست. پیش‌ازپایلوت‌بعدی،داده‌تعادل‌رفتاری/Replayابزاروqualityqueryبایدساختهومعیارکوچکباپرسش‌هایغیرهم‌قالبومتفاوتازGoldenبازطراحی‌شود. علت‌ریشه‌ای‌منحصربه‌فرداثبات‌نشده؛این‌آزمایش‌فقطناکافی‌بودن‌این‌مداخله‌راثابت‌کرد.

### 2026-12-04T15:25:54.918965+00:00 — ادامه و مانع احرازهویت
درخواست ادامه دریافت شد؛ ابتدا پژوهش replay/continual learning و گزارش موجود بازخوانی شد. منبع اصلی https://arxiv.org/abs/2505.12512 بررسی شد؛شواهدپژوهشیReplayتضمینموفقیتAAIPنیست. مثالنقض: فریزکردنbaseدرLoRAجلوی‌تغییرفتارناشی‌ازadapterرا‌تضمین‌نمی‌کند(پایلوت‌قبلیroutingافت‌کرد). تصمیم: پیش‌ازپایلوت‌بعدی‌تعادلReplayودادهکنترل‌کیفیتبررسی‌شود.
تلاشخواندنdata.tarدرdraft468938755 پاسخ404داد. برایردفرض«وزن‌هاحذف‌شده‌اند»،احرازهویتجداکنترلشد:فایلcredentialقبلی.netrcدرمحیطفعلیوجودندارد؛GET/userبدون‌احرازهویت401؛repoوrunعمومی200. هیچدلیلی‌برای‌حذف‌وزن‌یالغوتوکن‌وجودندارد. پژوهش‌مجدد https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api تاییدمی‌کند404ممکن‌است‌ازنبودauthباشد.
متغیرهایاحرازهویتموجود(فقطنام):[]؛مقدارcredentialچاپیاذخیرهدرگزارش‌نشد. هیچpush،dispatch،آموزش‌یادریافت‌وزن‌جدیدی‌موفق‌نشده. آخرینrunکاملهمچنانcompleted/failureاست. برایاجرایواقعی‌بعدی،دسترسیاحرازشدهباید‌دوباره‌فراهم‌شود؛قبولی‌یاشروعrunادعانمی‌شود.

### 2026-12-04T16:17:41.331696+00:00 — بازیابی دسترسی
کاربر اعتبارنامه را مجدداً فراهم کرد. ابتدا مستندات رسمی RESTauthentication/workflowdispatch جستجو و آخرین گزارش خوانده شد. credentialفقط درفایل مجزایchmod600قرارگرفت؛مقدارش درگزارش/مخزن چاپ یا commitنمی‌شود. آزمون واقعیGET/user200وaccountموردانتظار؛مجوزpushمقصد تایید؛دارایی‌هایdraftاصل مجدداًقابل‌خواندن‌اند. بنابراینفرض«404به‌معنی‌حذف‌وزن‌هاست»ردشد ومانع دسترسی رفع شد. تصمیم بعدی همچنانممیزیReplayوکنترلکیفیت،نهتکرارپایلوت‌مردوداست.

### 2026-12-04T16:20:51.185881+00:00 — ممیزیReplayوطرح بدون‌آموزش
داراییdata.tarبازیابی،۶۹۶ردیفtrainو۱۳valبررسیشد. train۲۹۵گفت‌وگوییکتا؛persian_replay۲۳۷ردیففقط۲۵گفت‌وگوییکتا؛direct۲۳۲ردیف۵۸یکتا؛refutation۵،optimization۴. فرضتنوع۶۹۶نمونهردشد؛تکرارممکن‌استوزن‌دهیعمدیباشدوصرفاًباوجودتکرارعلتافتاثباتنمی‌شود. همپوشانی‌دقیقگفت‌وگوییاpromptبینtrain/valصفر؛فرضنشت‌دقیقردشد،شباهت‌معنایی‌ممکن‌است.
طرحdeterministic۶۴ردیفیکتا:۳۲new/۳۲replay،۱۸وب(۳برایهرشش‌موتور)،۸ابزارغیروب،۳ردادعا،۳نقدروش؛باقیnewچهارخانوادهدوزبانه.۳ردیفsourceباابزارنامعتبر/اعلام‌نشدهکنارگذاشته‌شد؛ادعایجعلوزننداریم. نسبت۱:۱تعداداستنهloss-token؛برایآموزشآیندهsamplerترتیبیواجباست. مرحلهآماده‌سازیهنوزآموزشنیست.
سهتستجدیدcanonical/parser/fail-closedپاسشد. یک‌بارمسیرcwdاشتباهفایلپیدانشدوهیچتستی‌اجرانشد؛باabsolutepathاصلاحشد. ممیزیtokenizerمحلیModuleNotFoundError:transformersداد؛مجموعهکاملتستنیزبه‌علتنبودوابستگی‌هادر۴collectionerrorمتوقفشد،پس۲۱۰پاسمحلیادعانمی‌شود. اینمحیطبعدازبازیابیفاقدبسته‌هاست؛به‌جاینصبسنگینمحلی،workflowپین‌شدهCIبرایتمامتست‌هاوممیزی۶۴ردیفآمادهشد. هیچ‌وزنیلودیاآموزش‌داده‌نمی‌شود.

commitاولبه‌علتنبودgitidentityدرمحیطبازیابی‌شدهشکست‌خورد؛originنیزدرconfigمحلیوجودنداشت. هویتآخرینcommitخوانده‌ودرهما‌نAAIP2تنظیم‌شد؛originصرفاًمقصدAAIP2بازسازی‌شد؛commit/pushمجددانجامشد. مخزنمبدأتغییرنکرد.

### 2026-12-04T16:21:19.368718+00:00
47374972695 [[145187552016, "validate", "queued", null]]

### 2026-12-04T16:22:19.892258+00:00
47374972695 [[145187552016, "validate", "in_progress", null]]

### 2026-12-04T16:23:20.456954+00:00
47374972695 [[145187552016, "validate", "completed", "failure"]]

### 2026-12-04T16:23:21.132822+00:00
2026-12-04T16:22:23.2841106Z 210 passed, 5 warnings in 15.73s
2026-12-04T16:22:31.7927297Z BLOCKED: candidate contains overlength rows, none silently dropped
2026-12-04T16:22:31.7929391Z REPLAY_PREFLIGHT {"rows": 64, "new_rows": 32, "replay_rows": 32, "quotas": {"web:general_web": 3, "web:arxiv": 3, "web:pubmed": 3, "web:scholar": 3, "web:code": 3, "web:news_wiki": 3, "bash": 3, "kb_query": 2, "kb_list_categories": 1, "read_webpage": 2, "false_premise_refutation": 3, "true_premise_optimization": 3}, "rejected_source": {"invalid_or_unadvertised_tool": 3}, "source_unique_valid": 292, "example_ratio_only_not_token_ratio": true, "sampler_requirement": "strict sequential order, accumulation=2, 32 optimizer steps consumes all 64 rows once", "release_approved": false, "tokenization": {"rows": 64, "over_1536": ["ep5-kb-05"], "supervised_tokens_by_role": {"new": 406, "replay": 5532}, "total_tokens_by_role": {"new": 17538, "replay": 32397}, "max_length": 1546}, "training_started": false}
2026-12-04T16:22:32.3271191Z ##[error]Process completed with exit code 1.

### 2026-12-04T16:23:21.132918+00:00
REPLAY_PREFLIGHT_FINISHED failure

### 2026-12-04T16:24:07.945271+00:00 — نتیجه پیش‌پرواز اول و اصلاح ظرفیت اعلام‌شده
ران47374972695درمرحلهممیزیدادهمتوقفشد؛مدل/آموزشی‌اجرانشد.۶۴ردیففقطیکردیفep5-kb-05طول۱۵۴۶داشت،۱۰توکنبیشازسقف۱۵۳۶؛هیچردیفیtruncateیاحذف‌نشد. تصمیمصریح:سقفآماده‌سازیبه۱۶۰۰تغییرکند(تغییرظرفیتورودی،نهآستانهکیفیت)،تاآننمونهحفظشود.
یافتهدوم:۱:۱درردیف،۱:۱درlossنیست؛new۴۰۶وreplay۵۵۳۲توکنsupervised(تقریباً۶٫۸٪درمقابل۹۳٫۲٪). پسفرض«اختلاطردیفی‌برابرهدف‌آموزشی‌برابرمی‌دهد»ردشد. اینهمانچیزی‌بودکهقبل‌ازآموزشبایدمشخصمی‌شد. سهمتوکنبهگزارشاضافه‌وobjective_review_required=trueشد؛پاس‌شدنبررسیطول،اجازه‌آموزش‌یاقبولیمدلنیست. نسخهجدیدصرفاًبرایساختاریافته‌بودنپلنآزمایشمی‌شود.

### 2026-12-04T16:24:16.733513+00:00
47375525499 [[145189475327, "validate", "in_progress", null]]

### 2026-12-04T16:26:17.816288+00:00
47375525499 [[145189475327, "validate", "completed", "success"]]

### 2026-12-04T16:26:18.525939+00:00
2026-12-04T16:25:28.5829560Z 210 passed, 5 warnings in 19.62s
2026-12-04T16:25:36.5477384Z REPLAY_PREFLIGHT {"rows": 64, "new_rows": 32, "replay_rows": 32, "quotas": {"web:general_web": 3, "web:arxiv": 3, "web:pubmed": 3, "web:scholar": 3, "web:code": 3, "web:news_wiki": 3, "bash": 3, "kb_query": 2, "kb_list_categories": 1, "read_webpage": 2, "false_premise_refutation": 3, "true_premise_optimization": 3}, "rejected_source": {"invalid_or_unadvertised_tool": 3}, "source_unique_valid": 292, "example_ratio_only_not_token_ratio": true, "sampler_requirement": "strict sequential order, accumulation=2, 32 optimizer steps consumes all 64 rows once", "release_approved": false, "tokenization": {"rows": 64, "over_1600": [], "supervised_tokens_by_role": {"new": 406, "replay": 5532}, "total_tokens_by_role": {"new": 17538, "replay": 32397}, "max_length": 1546, "supervised_token_fraction_by_role": {"new": 0.06837318962613674, "replay": 0.9316268103738633}}, "max_context_tokens": 1600, "objective_review_required": true, "training_started": false}

### 2026-12-04T16:26:18.526042+00:00
REPLAY_PREFLIGHT_FINISHED success

### 2026-12-04T16:26:41.050007+00:00 — پایان بازاعتبارسنجی و چک‌پوینت
ران47375525499پایانsuccess؛۲۱۰تستCIپاس؛همه۶۴ردیفباقالب‌رسمی‌سازگار،بیشینه۱۵۴۶،صفرحذف/بریدن. خروجیpreflight-final.jsonذخیره‌شد. اینموفقیتصرفاًاعتبارساختار/طولداده‌است؛objective_review_required=trueوtraining_started=false.
وضعیتدرخواست:دسترسیبازیابی،ممیزیReplayوکاندیدآماده‌شد؛مدل‌قابل‌انتشارهنوزنداریم؛آخرینمدلپایلوتردشدهحفظ‌شدهوجایگزیناصل‌نشده. تصمیمبعدیپیش‌ازهرtrain:تعیینصریح‌هدفوزن‌دهیlossبرایnew/replayوطراحیکنترلroutingمتنوع؛نسبت۱:۱تعدادنبایدبه‌عنوان۱:۱سیگنال‌فروخته‌شود. هیچتوکنیاcredentialدرگزارش/commitقرارنگرفت.

### 2026-12-04T17:05:49.722084+00:00 — چک‌پوینت ادامه و هدف صریح پایلوتReplay
ابتدا مستندات رسمیTrainer/gradientaccumulation و گزارش موجود خوانده شد. منابع https://huggingface.co/docs/transformers/en/grad_accumulation و https://huggingface.co/docs/transformers/v4.56.1/en/main_classes/trainer . مثالنقض: meanرویتمامتوکن‌ها با طول۱درمقابل۹ وزن۱:۹می‌دهد؛هدفجدید میانگین‌دوlossنمونه‌ایباضرایب۰٫۵است. اینتعادلضرایبهدفاست،نهتضمینبرابریnormگرادیانیااثررفتاری.
فایل‌credentialدرمحیطفعلیدوبارهموجودنبود؛باهماناعتبارنامه‌ایکهکاربرهمین‌جلسهفراهمکرده‌بودبدون‌تغییرمقداربه‌صورتجداگانهبازسازی‌شد؛GET/user200. ارزشآن‌درهیچگزارش/commitچاپ‌نشد.
پیاده‌سازیpaired_objectiveواجرای‌دستی۳۲گامCPUجهت‌پرهیزازابهامنرمال‌سازیTrainer. تستمثالنقضطول۱/۹،padding-ignoreوتطبیقlossواقعیQwenریزباCEshiftedپیش‌ازtrainingدرCIاجباری‌اند. compileپاسشد؛تستپایتورچمحلیاجرانشدچونبسته‌هانیستند،نتیجهواقعیدرCIبررسی‌خواهدشد.
قفل‌تصمیمقبل‌اجرا:مبدأهمانmergedاصل468938755است،نهپایلوت‌مردود؛۶۴ردیفترتیبیnew/replay،درهرگام۲مثال،۳۲گام/یک‌بارمصرفهمهداده،q/vLoRAr8،lr5e-5،clip1،seed42. همReplayوهمLRنسبتبهپایلوتاولعوضمی‌شوند؛اینآزمایش‌اثرخالصReplayنیست،فقطارزیابیکاندیدترکیبیاست.
۲۰تستقبلیاکنونdevهستندنهholdoutدست‌نخورده.۱۲کنترلroutingتازه(۶موتور،۶فارسی/۶انگلیسی،موضوع‌هایجدید)به‌صورتفریزقبل‌آموزش. گیت:devفارسیحداقل۲بهتر؛انگلیسیوroutingdevبدون‌افت؛routingکنترلجدیدحداقل۶از۱۲وبدونافت. هیچقبولیاین‌گیتانتشارنیست؛ردشمانعگسترشخودکاراست. سنجشqueryفقطواژه‌هایهدفheuristicاست،نهداوریعاممعنایی.
آرشیواولقبل‌آموزشذخیره؛درگام۱۶adapter/optimizer/scheduler/RNGذخیرهمی‌شود(ادعایresumeتست‌شدهنداریم)؛همهچیزدردraftجدیدجدا،خروجیاصلوتوکنخصوصیدست‌نخورده.

commit e7da7e1فقطAAIP2پوش؛draftجدا469464809ساختهشد؛workflowازفهرستAPIگرفتهوباIDواقعیdispatch204شد. هنوزتکمیلtrainیابهبودادعانمی‌شود.

### 2026-12-04T17:06:11.498319+00:00
47383302387 [[145216880666, "pilot", "queued", null]]

### 2026-12-04T17:07:12.004018+00:00
47383302387 [[145216880666, "pilot", "in_progress", null]]

پایش 2026-12-04T17:12:48.784253+00:00: []؛فعال‌بودن‌رانبه‌معنیپاس‌کیفیتنیست.

پایش 2026-12-04T17:19:18.252477+00:00؛دارایی‌هایپایلوتReplay=[('replay-before-evidence.tar', 122880), ('replay-before-evidence.tar.sha256', 65)]؛سنجشقبل/میانهشاهدمرحله‌اجراست،نهقبولی.

پایش میانه 2026-12-04T17:32:17.384891+00:00: [('replay-before-evidence.tar', 122880), ('replay-before-evidence.tar.sha256', 65), ('replay-midpoint.tar', 6604800), ('replay-midpoint.tar.sha256', 65)]؛قبولیپس‌آموزشهنتیجه‌گیری‌نمی‌شود.

### 2026-12-04T17:38:29.127535+00:00
47383302387 [[145216880666, "pilot", "completed", "failure"]]

### 2026-12-04T17:38:29.861054+00:00
2026-12-04T17:07:50.5964887Z 213 passed, 5 warnings in 18.49s
2026-12-04T17:14:54.1357601Z REPLAY_BEFORE {"dev": {"fa": 0, "en": 4, "routing": 1}, "control": {"fa": 0, "en": 0, "routing": 0}}
2026-12-04T17:37:40.0584179Z REPLAY_PILOT_COMPLETE {"pilot_gate_passed": false, "release_approved": false, "steps": 32, "train_seconds": 997.330056699, "objective": "0.5 mean(valid shifted tokens in new example) + 0.5 mean(valid shifted tokens in replay example)", "base_release": "468938755", "gate": "dev fa+2, no en/dev-routing decline; new routing controls at least 6/12 and no decline; not release certification", "old_dev_is_not_fresh_holdout": true, "before": {"dev": {"fa": 0, "en": 4, "routing": 1}, "control": {"fa": 0, "en": 0, "routing": 0}}, "after": {"dev": {"fa": 2, "en": 6, "routing": 3}, "control": {"fa": 0, "en": 0, "routing": 0}}}
2026-12-04T17:37:40.0586177Z REPLAY_PILOT_BLOCKED: no full-run expansion
2026-12-04T17:37:41.0957837Z ##[error]Process completed with exit code 1.

### 2026-12-04T17:38:29.861137+00:00
REPLAY_PILOT_FINISHED failure

### 2026-12-04T17:39:50.107398+00:00 — نتیجه نهایی پایلوت وزن‌دهی برابر
ران47383302387پایانfailureبه‌علتگیت،نهشکستکد؛۲۱۳تستCIپاسشامل۳مثالنقض/تطبیقloss. ۳۲گامCPUواقعاًتمامشد؛train997.33ثانیه. قبل/بعدdevفارسی۰=>۲از۱۰،انگلیسی۴=>۶از۱۰،routing۱=>۳از۸. کنترلجدیدrouting۰=>۰از۱۲؛حدلازم۶از۱۲پسگیتردشد. raw/reportدردraft469464809وپوشهreplay-pilotذخیرهوبازبینی‌شد؛checkpointمیانههمموجوداست.
مثالنقضتعمیم‌امیدوارکننده: بهبودdevکوچکبازهمبه۱۲کنترلمتنوعنرسید. اینبارقبل‌ازصرفزمانارزیابی۲۵۰تاییگیتجلویگسترشرامی‌گیرد. برابریضرایبlossبه‌لحاظگرادیاناثباتنرم‌افزاریشد،امابرایبهبودroutingتضمیننیست؛فرضکفایتاینمداخلهردشد. ترکیبReplay/LR/ترتیب/تعدادگامباپایلوتقبلیمتفاوتاست؛علتیکتاینتیجهقابل‌نسبت‌دادننیست.
بازبینینمونه‌انگلیسیبدونtruncationمشهود: clinical trials migraineباqueryمرتبطبهscholarرفتنهpubmed؛GitHubTypeScriptبهgeneral_webرفتنهcode؛CERNofficialwebsiteبهscholarرفتنهgeneral_web. بنابراینهمهصفرشدنکنترلرابهcheckerواژهqueryنسبتنمی‌دهیم. خواندنکوتاهساختارقراردادابزارهماننسخهقفل‌شدهبود؛اسم‌ها/enumهاتغییرنکردند.
چک‌پوینتتصمیم: مدلcandidate2تأیید/منتشر/جایگزیننمی‌شود؛نهآموزشبلندونهfull250خودکار. قبل‌ازtrainingبیشتر،نگاشت‌معناییگروهموتورواطلاعاتحذف‌شدهدرcompactschemaباآزموناطلاعاتابزار(باوزنثابت)بایدتفکیکشود؛فعلاًاینصرفاًفرضآزمونبعدیاست،نهعلتقطعی. مجموعه۲۰تاییdevو۱۲کنترلهمپسازدیدننتیجهازاینپسdevelopmentهستند؛برایادعایتعمیمآیندهکنترلتازهبایدفریزشود. فایلخواناینتیجهREPLAY-PILOT-RESULT-fa.mdتهیهشد.

### ادامه: آزمون تفکیکی بدون آموزش
درخواست کاربر: ادامه. پیش از اقدام جستجوی مستندات Qwen function calling و Transformers stopping؛ ورودی ابزار شامل schema و description است، سقف تولید با EOS یکسان نیست. بازبینی واقعی compact: همه توضیحات حذف شده‌اند؛ full contract نیز معنای تک‌تک engineها را توضیح نمی‌دهد. بنابراین بازگرداندن full به‌تنهایی آزمون کافی نیست.
طرح پیش از نتیجه: وزن ثابت پایه468938755، ۱۲کنترل قبلی صرفاً diagnostic؛ چهارشرط compact/توضیح معنایی engine ضربدر۸۰/۱۹۲توکن؛ greedy،seed42،CPU. ثبت طول،cap-hit،raw،parse،اعتبارقرارداد،engine وquery جداگانه. فرض schema اگر بهبود ندهد رد؛ فرض truncation اگر بودجه بیشتر فقط خروجی کامل ولی موتور غلط بدهد کافی نیست. هیچ گیت/قرارداد/وزنی تغییر نمی‌کند؛ هیچ training/export/approval انجام نمی‌شود. توضیح engine مداخلهٔ prompt است نه اثبات علت حذف توضیحات؛ هم طول و هم محتوا تغییر دارند. checkpoint: اسکریپت و workflow مجزا ایجاد، py_compile پاس؛ تست کامل در CI لازم است. ۴۸تولید، فایل نتایج پس از تک‌تک نمونه‌ها ذخیره می‌شود و artifact در هر حالت آپلود خواهد شد.

Schema diagnostic dispatch204; run 47390950916; commit b424a03. پایش تا پایان.

Schema diagnostic completed: failure; artifacts downloaded locally.
ران47390950916پایانfailure:۲۱۳تستپاس،پیشازloadوزن403رویdraftrelease. علت:درworkflowجدیدcontents:readگذاشتم؛برایdraftدسترسیpushلازماست. اینخطایمجوزمنبود،نهکیفیت/وزن. وب‌پژوهیمجددdraftreleasepermissionانجامشد؛مجوزworkflowبهwriteهمسانworkflowهایقبلیاصلاحشد؛کدتشخیصیهیچupload/تغییرreleaseندارد. رانجدیدبدونتغییرفرضآزمایشdispatchمی‌شود.

Schema diagnostic dispatch204; run 47391308964; commit b424a03. پایش تا پایان.

Schema diagnostic completed: success; artifacts downloaded locally.

### نتیجهٔ کامل تفکیک schema/budget
# نتیجهٔ آزمون تفکیکی schema و سقف تولید

ران دوم تا پایان پایش شد و موفق تمام شد؛ ۴۸ تولید واقعی CPU، بدون آموزش یا تغییر وزن. ۲۱۳ تست نیز پاس شدند. موفقیت workflow به معنای تأیید کیفیت مدل نیست.

وزن ثابت: merged پایه از draft468938755، **نه adapter پایلوت Replay**. بنابراین دربارهٔ اثر سقف روی همین وزن شاهد داریم؛ نتیجه را به adapter تعمیم قطعی نمی‌دهیم.

|schema|سقف توکن|فراخوان معتبر|موتور درست|قبولی سخت‌گیرانه|رسیدن به سقف|
|---|---:|---:|---:|---:|---:|
|compact|80|3/۱۲|0/۱۲|0/۱۲|9/۱۲|
|compact|192|12/۱۲|0/۱۲|0/۱۲|0/۱۲|
|engine_description|80|4/۱۲|2/۱۲|2/۱۲|8/۱۲|
|engine_description|192|12/۱۲|3/۱۲|3/۱۲|0/۱۲|

## چه فرضی رد شد؟
۱. «فقط کمبود سقف توکن است»: رد شد. با سقف۱۹۲، هر۱۲ فراخوان معتبر و کامل شد، اما در schema قبلی هنوز موتور درست **صفر از۱۲** بود. افزایش سقف نقص کامل‌شدن را رفع کرد، نه انتخاب موتور را.

۲. «توضیح معنایی موتور به‌تنهایی کافی است»: رد شد. توضیح عمومی نقش هر۶موتور امتیاز را در سقف۱۹۲ به۳از۱۲ رساند، اما۹ مورد همچنان خطا بودند. هر۶ مورد فارسی همچنان موتور غلط داشتند. این مداخله هم طول prompt و هم محتوا را عوض می‌کند؛ اثر خالص محتوا اثبات نشده است.

مثال نقض در حالت توضیح‌دار و۱۹۲: درخواست کارآزمایی migraine همچنان scholar به‌جای pubmed؛ GitHub TypeScript همچنان general_web به‌جای code؛ WIPO همچنان scholar به‌جای general_web. پاسخ انگلیسی CERN و پیش‌چاپ protein اصلاح شدند؛ Crossref urban mobility نیز درست شد.

## تصمیم
هیچ‌یک از دو اصلاح، راه‌حل کافی کیفیت نیست. تغییر دائمی schema یا آموزش طولانی با این شواهد تأیید نمی‌شود. گیت قبلی تغییر نکرده و هیچ مدل جدیدی منتشر نشده است.

مرحلهٔ بعدی لازم: ممیزی نمونه‌به‌نمونهٔ دادهٔ routing و مقایسهٔ درخواست‌های دارای نام صریح engine با درخواست‌های معنایی، برای تشخیص مشکل تعمیم و برچسب‌ها؛ سپس طراحی مداخله با کنترل تازه قبل از آموزش. این مرحله هنوز اجرا نشده است. این۱۲کنترل اکنون development هستند، نه آزمون مستقل تازه.

## خطای اجرایی و رفع آن
ران نخست47390950916بعد از پاس‌شدن۲۱۳تست، پیش از بارگذاری مدل با403متوقف شد. contents:read برای دسترسی به draft کافی نبود؛ تنظیم workflow من اشتباه بود. با contents:write همسان workflowهای قبلی اصلاح شد؛ اسکریپت هیچ چیزی روی release نمی‌نویسد.

ران نهایی: https://github.com/alisport1384/AAIP2/actions/runs/47391308964
کد: AAIP2/main@175f179
شواهد خام: schema-probe/schema-probe.json
گزارش مرکزی: ACTIVITY-AND-CHECKPOINT-fa.md

## منابع پژوهش این مرحله
- https://qwen.readthedocs.io/en/v2.0/framework/function_call.html — ابزار، description و schema ورودی مدل‌اند؛ این مستندات تضمین عملکرد مدل پروژه نیستند.
- https://docs.github.com/en/rest/releases/releases — دسترسی draft.
- https://arxiv.org/abs/1506.02629 — احتیاط دربارهٔ استفادهٔ تطبیقی مجدد از holdout؛ نه اثبات وقوع overfitting در این پروژه.

چک‌پوینت: هیچ run فعالی باقی نیست؛ وزن اصلی و مخزن مبدأ دست‌نخورده؛ آموزش/export جدید اجرا نشد. فرض کفایت سقف و توضیحات رد شد، نه فرض اثر جزئی آنها. نتیجه گزارش شد؛ مرحلهٔ بعد ممیزی تعمیم routing پیش از هر training است.

### ممیزی routing و فرض نام صریح
پژوهش پیش از فعالیت: ACM Shortcut Learning و Gardner contrast sets (arxiv2004.02709). همه۱۶۴نمونهwebمبدأخوانده‌شد؛خروجیrecordبهrecordدرrouting-auditذخیره. شمارشاولباالحاقهمهuserها،نامenumدرtoolresponseآیندهرانیزشمرد(۱۵)؛اینبرایفرضکپی‌کردننامنامعتبربود. پیشازنتیجه‌گیریاصلاح:فقطuserهایقبلهمانassistantcall. شمارصحیح۶از۱۶۴نامهدف،۱۵۸بدوننامenum؛غلبهنامصریحردمی‌شود. صفرinvalidcontract،۶گروه۲۷/۲۸نمونه،تمامفارسی؛۱۴۴synth-routeاز۱۶۴(۸۷٫۸٪)به۲۴قالبروی۸موضوعفروکاست؛هرقالببهیکengineمتصل.اینشاهدساختارداده‌استنهاثباتعلترفتار. بازبینی‌معنایی:«مستنداترسمیتاریخعلمنجومچهتنظیماتیتوصیهمی‌کند»codeبرچسبدارد؛«پاسخفنیومستندشهرسازی»codeاستبدونقرینهکدنویسی. اینمواردflagابهام/مصنوعی‌بودن‌اند،نهخطایقطعیتمامداده.
پایلوتReplay۲۶callدارد(۲۲FA/۴EN)،۹نامصریح،۱۷بدوننام؛پسآنهمصرفاًکپینامنیست. دادهvalفقط۳webبا۲گروه،برایاثباتکیفیتrouting۶گروهکافینیست.
چک‌پوینتتصمیم:قبلآموزشبیشتر،باهمانوزنپایه/schemaفشرده/سقف۱۹۲،۱۲درخواستقبلیو۱۲نسخهباافزودننـامموتورهدفاجرامی‌شود؛کدتولیدومعیاربدونتغییر،تنهاجملهexplicitافزوده. قبولیاینشرطتوانپیرویدستورنامموتوررا نشانمی‌دهدنهانتخابمعنایی؛آزمونگیتانتشارنیست. حدسخاص«صریحخوب/معناییبد»بایداکثریت۶از۱۲صریحو‌بهبودنسبتبهsemanticداشتهباشد؛وگرنهشاهدکافیبرایاینصورت‌بندینداریم. اجرای۲۴تولیدCPUبدونtraining،نتایجخامartifact. مرجعگیت/وزنمبدأبدونتغییر.

Schema diagnostic dispatch204; run 47398160795; commit b424a03. پایش تا پایان.

تصحیحmetadataپایشجدید:watcherشناسهcommitقدیمیراhardcodeکرده؛commitواقعیاینرانbbab521است. شواهدمرحلهschema_budgetقبلoverwriteبهنامschema-budget-original.jsonمحفوظشد؛فایلschema-probe.jsonدرپایانرانجدیدبهexplicit_pairsمربوطخواهدبود.

Schema diagnostic completed: success; artifacts downloaded locally.

### نتیجهٔ نهایی ادامهٔ ممیزی و آزمون جفتی
# نتیجهٔ ممیزی routing و آزمون نام صریح موتور

## خلاصهٔ نتیجه
با همان وزن پایه، همان schema فشرده و همان سقف۱۹۲، افزودن نام موتور هدف نتیجه را از **۰/۱۲ به۱۰/۱۲** رساند. این نشانهٔ شکاف بین اجرای دستور صریح و انتخاب معنایی در این۱۲جفت است؛ نه اثبات علت یکتای ضعف، نه درمان و نه تأیید انتشار.

ران47398160795تا پایان پایش شد: success؛۲۱۳تست با۵هشدار پاس،۲۴تولید واقعی CPU. هیچ آموزش، merge یا export جدید انجام نشد.

## ممیزی کامل داده
تمام۶۹۶سطرtrain و۱۳سطرval پارس شدند؛۱۶۴فراخوانweb درtrain پیدا شد، بدون خطای قرارداد. همه۱۶۴ نمونهٔweb به فارسی‌اند. توزیع گروه‌ها متوازن است: general_web/code هرکدام۲۸؛ چهارگروه دیگر هرکدام۲۷. بنابراین «فقط فراوانی بیشتر general_web» در این مجموعه علت کافی نیست.

فقط۶از۱۶۴درخواست، پیش از فراخوان، نام دقیق موتور هدف را دارند؛۱۵۸مورد ندارند. پس فرض «دادهٔ اصلی عمدتاً کپی نام موتور است» رد شد. شمارش enum لفظی است؛ مترادف‌ها و نام سرویس‌های دیگر را پوشش نمی‌دهد.

۱۴۴از۱۶۴نمونه(۸۷٫۸٪)، synth-route هستند و با حذف۸موضوع شناخته‌شده به۲۴قالب دقیق فرو می‌کاهند؛ هر قالب فقط به یک گروه وصل است. در نتیجه یکتایی۱۶۴مکالمه به معنای۱۶۴نوع مستقل تصمیم‌گیری نیست. تمرکز قالبی شاهد واقعی است، اما نسبت‌دادن شکست مدل به آن، هنوز به مداخلهٔ کنترل‌شده نیاز دارد.

### موارد نیازمند بازبرچسب‌گذاری انسانی، نه حذف خودکار
- «مستندات رسمی درباره تاریخ علم و نجوم اسلامی چه تنظیماتی توصیه می‌کند؟» به code برچسب خورده است.
- «برای شهرسازی و حمل‌ونقل عمومی پاسخ فنی و مستند پیدا کن» نیز code است، بدون درخواست صریح کدنویسی.
این‌ها مبهم/مصنوعی‌اند؛ اعتبار JSON به معنای درستی معنایی برچسب نیست. همه موارد مشکوک الزاماً غلط نیستند؛ هیچ سطری تغییر یا حذف نشده است.

پایلوتReplay۲۶فراخوانweb دارد:۲۲فارسی/۴انگلیسی،۹با نام صریح و۱۷بدون آن. valاصلی فقط۳فراخوانweb در۲گروه دارد و برای نتیجه‌گیری دربارهٔ۶گروه کافی نیست.

## آزمون جفتی با وزن ثابت
|شرط|فراخوان معتبر|موتور درست|FA|EN|خروجی در سقف قطع‌شده|
|---|---:|---:|---:|---:|---:|
|درخواست معنایی قبلی|۱۲/۱۲|۰/۱۲|۰/۶|۰/۶|۰/۱۲|
|همان درخواست + نام صریح موتور|۱۲/۱۲|۱۰/۱۲|۴/۶|۶/۶|۰/۱۲|

معیار قبل از اجرا: برای حمایت از صورت‌بندی «دستور صریح بهتر از انتخاب معنایی»، حداقل۶/۱۲صریح و بهتر ازsemantic لازم بود. این شاهد به دست آمد؛ گیت کیفیت محصول نیست. کنترل‌ها قبلاً دیده شده‌اند و holdout تازه نیستند. در نسخهٔexplicit پاسخ مورد انتظار عمداً درpromptآمده است؛ امتیاز بالا فقط اجرای دستور را نشان می‌دهد.

### مثال نقض حتی برای دستور صریح
- درخواست Rust borrowing با دستور code، همچنان general_web انتخاب کرد.
- درخواست James Webb با دستور news_wiki، همچنان general_web انتخاب کرد.
بنابراین پیروی از نام صریح هم بی‌نقص نیست.

برخی queryها آلوده به نام گروه‌اند: «WIPO patent search general_web»، «crossref retrieval practice scholar group». scorerواژه‌ای این‌ها را می‌پذیرد؛۱۰/۱۲ را نباید۱۰جستجوی باکیفیت معنا کرد. ابزار جستجو واقعاً اجرا نشده است؛ فقط تولید فراخوان سنجیده شد.

## خطای ممیزی و اصلاح قابل بازتولید
نسخهٔ اول شمارش، همهuserهای مکالمه را به هم می‌چسباند و enumداخلtool_responseآینده را می‌شمرد؛ عدد۱۵براینامصریح نامعتبر بود. قبل از اعلام نتیجه، فقطuserهای پیش از همانassistantفراخوان‌دهنده لحاظ و عدد۶به دست آمد. اسکریپت و رکوردهای اصلاح‌شده نگه داشته شدند. فایل audit.py داخل workspace اجرا می‌شود و به مسیرهای محلی همین پروژه وابسته است.

## تصمیم و مرحلهٔ بعد
- فرض غلبهٔ نام صریح در دادهٔ اصلی: رد.
- شکاف اجرای دستور صریح/انتخاب معنایی روی این۱۲جفت: مشاهده شد.
- کفایت نام صریح به‌عنوان راه‌حل: رد؛ سؤال واقعی کاربر معمولاً اسم engineندارد.
- نقش علّی قالب‌های محدود یا برچسب‌های مبهم: هنوز اثبات نشده.

پیش از آموزش بعدی، دادهٔ معنایی تازه باید با موضوع و قالب جدا برایtrain/dev و کنترل نهایی طراحی شود؛ هم فارسی و هم انگلیسی، شش گروه، و موارد متقابل با موضوع یکسان و منبع درخواستی متفاوت. نمونه‌های مبهم باید صریح‌تر شوند، نه با keywordrouter بیرونی پاسخ درست به مدل تحمیل شود. مجموعهٔ کنترلی نهایی قبل ازtrainفریز و از انتخاب recipe دور نگه داشته شود. سپس پایلوت محدود با baselineوگیت ازپیش‌ثبت‌شده؛ هنوز این آموزش اجرا نشده و حل کیفیت ادعا نمی‌شود.

## ارتباط با محصول
این مرحله فقط هستهٔ انتخاب ابزار و دادهٔ continuationLoRAرا بررسی می‌کند. اجرای ابزار، اعتبار شواهد، چرخهٔ پژوهش/داوری و ذخیرهٔ دانش اجزای جدا هستند؛ این۱۰/۱۲به معنای تکمیل آن‌ها، DPO، آداپتور چالشگر یا تضمین۳۲بیت نیست. خروجی این مرحله گزارش و شواهد تشخیصی است، نه وزن قابل‌انتشار.

## شواهد و منابع
- ران: https://github.com/alisport1384/AAIP2/actions/runs/47398160795
- commit: bbab521
- routing-audit/summary.json،web-call-records.jsonl،review.md،templates.json،provenance.json،paired-run.log
- schema-probe/explicit-pairs.json؛ شواهد آزمون قبلی درschema-budget-original.json وschema-probe.json حفظ شدند.
- https://cacm.acm.org/research/shortcut-learning-of-large-language-models-in-natural-language-understanding/ — انگیزهٔ بررسی نشانه‌های سطحی؛ نه تشخیص قطعی مدل ما.
- https://arxiv.org/abs/2004.02709 — طراحی مقایسه‌های نزدیک و محدودیت استنتاج از contrastset.
- https://homes.cs.washington.edu/~marcotcr/acl20_checklist.pdf — تفکیک رفتارهای حداقلی و آزمون جهت‌دار از accuracyکلی.

چک‌پوینت پایان:رانتمام،artifactدانلودوبازبینی،هیچrunفعالینداریم. مبدأ/وزناصلیبدونتغییر؛فقطکدتشخیصیAAIP2اصلاحشد. گزارشاصلیپیشینschema-probe.jsonبهشواهدمتناظرقدیمبازگرداندهشدتاارجاعگزارشقبلیخرابنشود؛آزمونجدیدexplicit-pairs.jsonاست. اقدامبعدیبرنامه‌ریزیداده،نهتکرارآموزشبلندمردود.

### ادامه:آماده‌سازی semantic-source v1 پیش از هر نتیجه
کاربرادامهخواست؛پژوهشcontrastsets/groupedsplits،LoRAforgettingوgenerationانجامشد. داده۲۴train/۲۴controlمصنوعیباtopic-disjointو۶گروهبرایهرموضوعوزبانساخته‌شد. ۳تستمحلیپاسشاملgatecounterexamples؛py_compileپاس. پروتکلپیش‌ثبت‌شدهکاملزیرهمینبخشاست؛هیچکنترلیباخروجیمدلانتخابنشده،baselineهنوزدیدهنشده.
# پروتکل پیش از اجرا — semantic-source v1
درخواست: ادامه به نتیجهٔ واقعی، آموزشCPUفقطدرAAIP2،ثبتهمهتصمیم‌هاوپایشکامل.

فرض قابل‌آزمون: پایلوتِ یادگیری انتخاب نوع منبع، با موضوع مشترک بین۶موتور و سؤال‌های معنایی بدونenum، نسبت به پایه روی موضوع‌های جدا بهتر عمل می‌کند. این آزمایش اثبات علّی نقش داده به‌تنهایی نیست:LR1e-4و۲۴گام باپایلوت قبلی متفاوت‌اند.

۲۴نمونهجدید:۲موضوع(airpollution/sleeptracking)×۶گروه×۲زبان. ۲۴replayازمبدأباhashorderوتکرارصفر:۲برایهرگروهweb،bash3,kbquery2,kblist1,readweb2,refutation2,optimization2. هیچtoolresultواقعیادعانمی‌شود؛هدف‌هاصرفاًintendedcallsمصنوعی‌اند.

۲۴کنترلتازهبا۲موضوعجدا(hearingaids/urbancycling)وپرسش‌هایجداگانه‌نوشته‌شده؛بلوکموضوع/بازنویسیفارسیوانگلیسیهرکدامدرهمانsplit. این مجموعه توسط همان دستیار ساخته شده، نه داور مستقل؛ استقلال آماری کامل/پوشش زبان نامحدود ادعا نمی‌شود. واژه‌های ذاتی نوع منبع مثل clinical/preprint بینsplitمشترک‌اند؛ ادعای «تمامtemplateهاکاملاًمستقل» نمی‌کنیم.

طراحیضدمثالنقض:ثابت‌ماندنموضوعو‌تغییرنوعمنبعبایدengineرا عوضکند؛پسفقطتطبیقموضوعکافینیست. دادهجدیدنامenumدرuserندارد. ارزیابیهرگروه۶تاییباfullconsistencyعلاوهبرaggregate. نامengineدرqueryوکیفیتجستجویواقعیبایددرrawجداگانهبازبینی‌شوند؛scorerواژه‌ایقاضی‌معنایینیست.

پیش‌نیازها:تستکاملCI،قراردادمعتبر،noexactpromptoverlapباgolden/dev/control،maskrealQwenبدونtruncate/dropوسقف۱۶۰۰. درصورتشکستپیش‌نیازهیچtrainingنشود. پایه468938755،نهadapterمردودقبلی.

recipeقفل‌شده:۲۴گامCPUfp32،LoRAq/vr8alpha16dropout0؛AdamWlr1e-4wd.01linearwarmup2clip1seed42. هرگامیکnewویکreplay؛دوmeanlossباوزن۰٫۵جداbackward. اینضرایببرابریnormگرادیانراتضمیننمی‌کند. checkpointگام۱۲باoptimizer/scheduler/RNGذخیره؛resumeاینrecipeآزموده‌نشده.

ارزیابیقبل/بعدباgreedybeam1وسقف۱۹۲برایهمه؛گیتپایلوتقدیمی/Goldenبدونتغییر. گیتجدیدقبلنتیجه:strictcontrol>=max(12,before)،حداقل۴پاسدرهرزبان،حداقل۱گروه۶تاییکامل،عدم‌افتdevFA/EN/routing۲۰تایی. قبولیپایلوتانتشارنیست؛فقطاجازهبررسیمستقلبعدی. رد=>عدم‌گسترشخودکار. بعدازمشاهدهاینکنترل‌هاdevelopmentمی‌شوند؛هرگزبهعنوانholdoutبکرrecipeبعدینامیده‌نشوند.

پایش:قبلازtrainشواهدممیزیوبیس‌لایندرdraftجدا؛midpoint؛درپایانadapterوrawreportدرهمانdraft. artifactalways برایموفقیت/رد/خطا؛هیچpublish/replacementوزناصلی. آموزش/exportطولانیفقطبعدازکیفیتواقعی.

منابع پژوهش پیش از ساخت و اجرا:
https://ar5iv.labs.arxiv.org/html/2004.02709
https://arxiv.org/abs/2401.05605
https://huggingface.co/docs/peft/en/package_reference/lora
https://huggingface.co/docs/transformers/v4.49.0/generation_strategies


ساختdraftجدا469571396موفق؛lookupاولworkflowباpaginationپیشفرض۳۰،StopIterationدادوdispatchنشدهبود. باper_page100رفع،workflowID441262511واقعی؛dispatch204؛commit73717b1. هیچtrainingتکراریdispatchنشد.

Semantic v1 run 47400723606; head 73717b1ebf3b931f4ac050a87c61bd67b6a77ea4; monitor started.

Monitor 2026-12-04T18:43:36.721252+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "in_progress", null], ["Regression and frozen data checks", "pending", null], ["Audited semantic-source contrast pilot on CPU", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T18:44:22.206023+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Regression and frozen data checks", "in_progress", null], ["Audited semantic-source contrast pilot on CPU", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T18:45:07.757597+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Regression and frozen data checks", "completed", "success"], ["Audited semantic-source contrast pilot on CPU", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

پایشdurableقبل:semantic-beforeدانلودشد؛بیس‌لاینواقعیوممیزیطولذخیره.

پایشمیانی: [('semantic-before.tar', 194560), ('semantic-before.tar.sha256', 65), ('semantic-midpoint.tar', 6615040), ('semantic-midpoint.tar.sha256', 65)]؛statusرانهنوزin_progress. preflightواقعی۴۸ردیف/بیشینه۱۵۴۶از۱۶۰۰/بدونdrop؛supervisednew696,replay4675. baselinecontrolFA0/EN2/routing2از24وfullgroup0؛devFA0/EN6/routing3باbudget192است(مقایسهعددیبامعیار۸۰قبلییکساننیست). گیتتغییرنکرد.

Monitor 2026-12-04T19:12:25.399666+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Regression and frozen data checks", "completed", "success"], ["Audited semantic-source contrast pilot on CPU", "completed", "failure"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Semantic run completed failure; logs and artifacts downloaded.

### نتیجهٔ کامل semantic-source v1 و تصمیم پس از مثال نقض
# نتیجهٔ نهایی پایلوت semantic-source v1

**رد شد؛ هیچ گسترش خودکار یا انتشار وزنی انجام نشد.**

## درخواست و دامنه
ادامهٔ اصلاح واقعی، پژوهش پیش از اقدام، مثال نقض، آموزشCPUفقطدرAAIP2 و پایش تا پایان. این مرحله continuationLoRAهستهٔ انتخاب ابزار است، نه تکمیل کل محصول، DPO، آداپتور چالشگر یا تضمین۳۲بیت.

## آنچه واقعاً اجرا شد
- دادهٔ تازه:۲۴نمونهٔ معنایی برای۲موضوع×۶موتور×۲زبان؛ با۲۴replay معتبر و یکتا.
- کنترل ازپیش‌ثبت‌شده:۲۴درخواست برای۲موضوع جدا، بازنویسی جداگانهٔ پرسش‌ها، بدون نام صریح enumموتور درuser.
- ۳تست جدیدمحلی و کل۲۱۶تستCIپاس؛۵هشدار. گیت با مثال‌های نقضِ افتdev و aggregateبدونcontrastکامل آزموده شد.
- تمام۴۸نمونه با tokenizerواقعی ممیزی شدند؛ طول بیشینه۱۵۴۶≤۱۶۰۰، بدونحذف/برش. supervisedتوکنnew696وreplay4675؛دوmeanlossباوزن۰٫۵،نهtokenweightبرابر.
- ۲۴گامCPUکامل؛ زمان خودآموزش۶۷۳٫۸۲ثانیه(حدود۱۱٫۲دقیقه). آماده‌سازی/ارزیابی/آپلود جداست؛ کلworkflowحدود۲۹دقیقه.
- checkpointگام۱۲وآداپتورنهایی درdraftجدا469571396ذخیرهشدند؛resumeاینcheckpointآزموده‌نشده.

## قبل و بعد
|معیار|قبل|بعد|
|---|---:|---:|
|کنترل تازه، مجموعstrict|۲/۲۴|۲/۲۴|
|کنترل فارسی|۰/۱۲|۰/۱۲|
|کنترل انگلیسی|۲/۱۲|۲/۱۲|
|گروه کامل شش‌موتوره|۰/۴|۰/۴|
|انتخاب موتور درست، مستقل از query|۵/۲۴|۵/۲۴|
|queryحاویواژه‌هایالزامی،مستقل‌ازموتور|۹/۲۴|۱۲/۲۴|
|devفارسی|۰/۱۰|۰/۱۰|
|devانگلیسی|۶/۱۰|۶/۱۰|
|devمسیریابی|۳/۸|۳/۸|

گیت قبل از اجرا:strictکنترل≥۱۲وعدم‌افتنسبت‌بهقبل،حداقل۴پاسدرهرزبان،حداقل۱گروهکامل۶تاییوعدم‌افتdevFA/EN/routing. شرط‌های کنترل پاس نشدند. این ارزیابی سقف۱۹۲ دارد؛ مقایسهٔ مستقیم devبا گزارش‌های۸۰توکنیقبلی معتبرنیست.

## تلاش برای رد تبیین‌های ساده
### آیا آموزش اصلاً اعمال نشد؟
این توضیح با شواهد سازگار نیست:۲۳از۲۴خروجیکنترلتغییرکرد؛۴۸تنسورLoRA-Bذخیره‌شده همگی غیرصفر و متناهی‌اند(RMSحدود۰٫۰۰۰۵۲تا۰٫۰۰۰۸۰). بنابراین ثابت‌ماندن امتیاز به معنی ثابت‌ماندن مدل نیست.

### آیا مشکل صرفاً ناتمام‌شدن یا JSON بود؟
خیر؛ قبل و بعد هیچ کنترل به سقف۱۹۲نرسید. درهردوحالت۲۳فراخوانwebمعتبر ویک انتخابابزارkb_list_categoriesوجودداشت. تغییر قالب کافی نیست.

### آیا موتور بهتر شد ولی queryscorerهمه‌چیزرا پنهان کرد؟
خیر؛ خودانتخابموتورهم۵از۲۴ماند. حفظواژه‌هایqueryاز۹به۱۲بهترشدولیبرایپاسroutingکافی‌نبود. درفارسی گاهی حتی موضوع queryگمشد؛درخواستسمعکبهsoundqualityوکنتـرلدوچرخه‌سواریبهbangaloreرفت. پس مشکل فقط enumنیست.

### تغییر رفتاری نامطلوب مشخص
از۲۳فراخوانweb،scholarقبل۱۸باروبعد۲۲بارانتخابشد؛general_webاز۵به۱رسید. هیچ‌یکازچهارگروهarxiv/pubmed/code/news_wikiدرخروجی‌هایwebکنترل انتخاب نشدند. دادهٔ جدید در این recipeتنوع موتور را به رفتار تعمیم نداد. این فراوانیِ خروجی است؛ با توزیع متوازن برچسب‌هایtrainاشتباه گرفته نشود.

## چرا این فرض رد شد و چه چیزی نامعلوم است؟
فرض عملی «این۲۴نمونهٔ معنایی+replayباrecipeقفل‌شدهبرایبهبودپذیرفتنیروی۲موضوعجداکافی‌اند» رد شد. نقش کلی دادهٔ معنایی یا ظرفیت مدل رد نشده است. LR،تعدادگاموداده نسبت به پایلوت قبل یکسان نیستند؛ اثر علّی خالص هیچ‌کدام را جدا نکرده‌ایم.

کنترل‌ها مصنوعی و ساختهٔ همین دستیارند؛داوریانسانیمستقلنیست. فقط۲موضوعارزیابی شده‌اند؛شاخصqueryواژه‌ای،کیفیتواقعیجستجو/معنارااثباتنمی‌کند. این کنترل‌ها پس از مشاهده developmentهستند،نهholdoutبکربرایrecipeآینده.

lossهایگام‌های مختلف روی نمونه‌های متفاوت‌اند؛ازافت/افزایشآن‌هابه‌تنهاییunderfit/overfitنتیجه‌گیری‌نمی‌کنیم. عملکرد نهایی بر خوددادهٔآموزش هنوز سنجیده نشده است؛ پس تفکیک «ناتوانی در فیت کردن» از «فیت ولی عدم تعمیم» هنوز ممکن نیست.

## تصمیم بعدیِ مستند
همینrecipeبلندترنمی‌شود؛full250/exportجدیداجرانمی‌شود. قدم کم‌هزینهٔ بعد، **ممیزی فیت با وزن‌های موجود** است:ارزیابی همان۲۴نمونهٔtrainقبل/بعدوloss/marginمخصوصفیلدengineرویورودییکسان؛بدونآموزشمجدد. این باید قبل از تصمیم برای زیادکردن‌داده،گام،rankیادستکاریlossانجامشود. هنوزاجرانشده‌است. گیت قفل‌شدهٔGoldenووزن اصلی دست‌نخورده‌اند.

## شواهد و ردیابی
- ران پایان‌یافته: https://github.com/alisport1384/AAIP2/actions/runs/47400723606
- علت خروج:SEMANTIC_PILOT_BLOCKED:do not expand؛نهcrashآموزش.
- کد/داده/پروتکلپیش‌ازنتیجه:commit73717b1،experiments/semantic_route_v1/PROTOCOL-fa.md
- گزارشخام:semantic-pilot/semantic-pilot/report.json؛posthoc-audit.jsonکنارش.
- draft469571396شاملsemantic-before،semantic-midpoint،semantic-evidence،semantic-adapterهمراهمجموعsha256است. شواهدمتناظرadapterوevidenceدانلود،اندازه/hashبررسیوreportدرفتباartifactیکسانتأییدشد.
- گزارشمرکزی:ACTIVITY-AND-CHECKPOINT-fa.md

## پژوهش
https://ar5iv.labs.arxiv.org/html/2004.02709 — منطقcontrastsetsومحدودیتاستنتاج؛نهتضمینموفقیت.
https://arxiv.org/abs/2401.05605 — LoRAتضمینحفظرفتارنیست.
https://huggingface.co/docs/transformers/v4.49.0/generation_strategies — تثبیتgreedyوسقفخروجی.

## خطای اجرایی و چک‌پوینت
پسازساختdraft،lookupworkflowباpaginationپیش‌فرض۳۰،StopIterationداد؛هیچdispatchآن‌موقعانجامنشدهبود. باper_page100وIDواقعی441262511رفعشدوفقطیکرانآموزشیdispatchشد. همهٔمراحلتاپایانپایش،artifactدانلودوبازبینیوعدم‌تأییدثبتشد. هیچrunفعالیباقینمانده‌است.

چک‌پوینت:پایلوترد،گیتبدونتغییر،مبدأووزناصلبدونتغییر. نتیجهدرAAIP2به‌صورتdocsثبتوگزارشفارسیارائهشد. نهآموزشطولانیخودکارونهادعایحلکیفیت.

### ادامه: ممیزیفیتبدونآموزش؛پیشازنتیجه
# پیش‌ثبت ممیزی فیت — بدون آموزش
درخواست کاربر: ادامه. پژوهش پیش از اجرا: مستنداتQwen2Transformersدربارهshiftداخلیlabelsوlogits_to_keep؛مقالهgradientaccumulationدربارهCE؛پژوهشteacherforcing/exposurebiasبرایاحتیاطازنسبت‌دادنعلت،نهفرضقطعیبودنآن.

وزن‌ها ثابت: پایه468938755 وadapter469571396. صفرگامtraining،بدونoptimizer،بدونexport/publish/تغییرگیت.

آزمون:۲۴نمونهواقعیtrainجدیدقبلی،تولیدآزادgreedybeam1/۱۹۲قبلوبعد(۴۸تولید). تعدادگروه۶تاییکامل،engineدرست،query،capجدا؛نامenumبهpromptاضافهنمی‌شود. ۲۴کنترلقدیمیآموزشدرآنراننشده‌اندولیاکنونdevelopmentهستند؛نتیجهتولیدآزادشانازگزارشقبلیباهمانوزن/schema/budgetاستفاده‌می‌شودنهارزیابیتازه.

Teacherforcingرویtrain/controlقبلوبعد:همانپرسشوشکلپاسخهدفحداقلی؛queryهدفصحیحازقبلتأمینمی‌شود. کلNLLتوکن‌هایassistant،فیلدengine،queryوnonengineبه‌صورتجدامحاسبه. همپوشانیspanکاراکترباoffsetهایهمانتوکنایزکامل،محدودبهassistant؛labelهاواقعاًsupervisedباشند. logitsدرموقعیتi-1برایهدفi؛تستtinyQwenبامرجعfullبرابریراتأییدکند.

Marginفقطبرایاولینتوکنengineدرپیشونددرستاست:ششfirsttokenبایدواقعاًمتمایزباشند وprefixشانتااولینتوکنیکسان؛وگرنهآزمونمتوقفمی‌شود. اینرتبه‌بندیاحتمالکاملenumچندتوکنینیست. مقایسهCEکلممکناستباCEفیلدفرقکند؛هیچobjectiveجدیدیدراینرانپیاده‌نمیشود.

ضدمثالنقض/تفسیرقبلنتیجه:اگرtrainهمengine<=12از24باشد،ادعای«trainخوبفیتشدهفقطgeneralizationخراباست»شواهدکافیندارد. اگرtrain>=20وcontrol<=5باشدشاهدشکافtrain/developmentداریم،نهاثباتعلتیاحکمآماریoverfit. TFبهترولیfreeبد،لزومبررسیپیشوندوخطاهایتولیدرانشانمی‌دهد؛خودبه‌خودexposurebiasراعلتقطعینمی‌کند. معیارپذیرشمدلقبلیهرگزتغییرنمی‌کند.

عدمقطعیت:فقط۲۴trainروتینگجدیدبررسیمی‌شوند،نهتمامreplay؛کنترل مصنوعیودوباره‌دیده‌شده؛داورانسانیمستقلنیست. خطایqueryواژه‌اینیازمندrawreviewاست. نتیجهتشخیصیاستونهتجویزخودکارآموزشبلند.

کدومحاسباتجداساختهشد؛py_compileپاس؛۲تستspanمحلیpass،تستtinyQwenبه‌علتنبودtorchمحلیskip؛گیتCIاجباریپیش‌ازبارگذاریوزن. نبایدskipمحلیراpassQwenجا بزنیم.

Fit-auditcommit2746ad7. lookupبلافاصلهپسpushدرlistحتیباper_page100StopIterationداد؛علتpaginationاثباتنشد،indexingممکن. هیچdispatchنشد. GETworkflowبافایلنامطبقAPIرسمیID441313566برگرداند؛فقطیکdispatch204.

Fit audit v1 run 47410198402; head 2746ad7cd57edc375769242168c1293a9e415416; monitor started.

Monitor 2026-12-04T19:37:28.963894+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "in_progress", null], ["Run PYTHONPATH=src pytest -q", "pending", null], ["Frozen model fit audit - no training", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T19:38:14.455353+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "in_progress", null], ["Frozen model fit audit - no training", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T19:38:59.941202+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Frozen model fit audit - no training", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T19:54:56.175370+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Frozen model fit audit - no training", "completed", "success"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Fit audit run completed success; logs and artifacts downloaded.

### نتیجهٔ نهایی ممیزی فیت و تصمیم ثبت‌شده
# نتیجهٔ ممیزی فیت و خطای فیلد موتور — بدون آموزش تازه

## پاسخ اصلی
**مشکل فقط تعمیم به سؤال تازه نیست: مدل روی خود۲۴نمونهٔ آموزشی هم انتخاب موتور را خوب فیت نکرده است.** این نتیجه دربارهٔهمینrecipe/نمونه‌هاست؛کمبودظرفیتذاتییاعلتیکتااثباتنمی‌شود.

ران47410198402تا پایان پایش شد وsuccessشد؛۲۱۹تستCIپاسشاملتطبیقCEانتخاب‌شدهباtinyQwenکامل،۵هشدار. صفرگامtraining،صفرoptimizer،صفرexport. وزنپایه468938755وآداپتور469571396فقطخواندهشدند. موفقیتworkflowتأییدکیفیتنیست.

## تولید آزاد روی همان دادهٔ train
|معیار|پایه|با آداپتور پایلوت|
|---|---:|---:|
|قبولی کامل روی۲۴train|۱/۲۴|۲/۲۴|
|خودموتور درست،مستقل‌ازquery|۴/۲۴|۵/۲۴|
|trainفارسی،قبولی‌کامل|۰/۱۲|۰/۱۲|
|trainانگلیسی،قبولی‌کامل|۱/۱۲|۲/۱۲|
|گروه کامل شش‌موتوره|۰/۴|۰/۴|
|رسیدن به سقف۱۹۲|۰/۲۴|۰/۲۴|

آزمونازهمانmessagesواقعیآموزشاستفادهکرد؛باevidenceرانقبلیشناسهومتنtrainتطبیقدادهشد. نامموتوربهuserاضافهنشد؛schemaفشرده،greedybeam1،سقف۱۹۲ثابت.

طبقپروتکلپیشازنتیجه،trainengine≤۱۲از۲۴برایادعای«trainخوبفیتشدهفقطتعمیمخراباست»کافینیست؛اینجا۵از۲۴است. بنابراینآنصورت‌بندیسادهردشد. اینبه‌معنای«هیچ‌چیـزیادنگرفته»نیست.

## خطا با پاسخ و query صحیحِ ازپیش‌داده‌شده
مقادیر NLL میانگین‌اند؛کمتر بهتر است. اینTeacherforcingاست،نهتولیدآزاد و نه کیفیتواقعیجستجو.

|معیاررویtrain|پایه|آداپتور|
|---|---:|---:|
|NLLکلassistant|۰٫۸۶۱۴|۰٫۳۸۲۹|
|NLLفیلدengine_group|۱٫۵۴۴۳|۱٫۲۸۸۶|
|NLLفیلدquery|۳٫۲۴۹۱|۲٫۶۲۶۰|
|رتبهٔاولصحیحبرایاولینتوکنموتوربین۶گزینه|۴/۲۴|۴/۲۴|
|میانگینmarginاولینتوکنموتور|−۱٫۸۷۷۹|−۱٫۳۵۰۷|

یعنیحتیباقراردادنqueryوپیشوندصحیح،رتبهٔاولینتصمیمموتوررویtrainبهبودتعدادینداشت. پس نمی‌توان تمامشکسترابهخطاهایqueryدرgenerationیاexposurebiasنسبتداد. احتمالهدفاندکیبهترشد،ولیغالباًازرقیبپیشنیفتاد.

Marginبالافقطمقایسهٔlogitششاولینتوکنمتمایزاست،نهاحتمالکاملنام‌هایچندتوکنی. برنامهیکسانیprefixومتمایزبودنfirsttokenها رابررسی‌کردوپاسشد. NLLفیلدتمامتوکن‌هایخودمقدارengineراپوششمی‌دهد.

برای۲۴کنترلdevelopmentقبلی،TeacherforcingکلNLLاز۰٫۷۸۱۳به۰٫۳۹۲۸وفیلدengineاز۱٫۵۱۳۳به۱٫۲۹۴۶رسید؛رتبهٔاولینتوکن۴به۵از۲۴. نتیجهٔتولیدآزادکنترل۲به۲از۲۴همانگزارشقبلیاست،نهارزیابیآزادجدید. hashگزارشقبلیبااصلدانلودشدهتطبیقشد.

## چرا افت lossکلی گمراه‌کننده بود؟
درtrainبه‌طورمتوسطفقط۶٫۸۶٪توکن‌هایsupervisedبهخودمقدارengineمربوط‌اند. با تجزیهٔدقیقِ همانمیانگین‌مثالی:
- افتNLLکل:۰٫۴۷۸۵
- سهمکاهشخطایengineدراین‌افت:۰٫۰۱۳۴،یعنی **۲٫۸۱٪ازافت**
- سهمبخش‌هایغیرengine: **۹۷٫۱۹٪ازافت**

بخشغیرengineهمqueryداردوهمساختار؛همهٔآنرابه«JSONboilerplate»نسبتنمی‌دهیم. سهمتوکن،سهمnormگرادیانیااثرعلّیرااثباتنمی‌کند. ولیاینیکمثالنقضواقعیاستبرایادعای«lossکلیخیلیکمشدپسroutingیادگرفتهشد»:lossبیشازنصفشد،اماموتوردرgenerationفقط۴به۵از۲۴رسید.

## ممیزی صحت محاسبه
- بازسازیChatMLدقیقباهمانTOOLSوtokenizer؛تطبیقباapply_chat_template.
- offsetmappingازهمانتوکنایزکامل؛فیلدهافقطدرassistant،نهenumمتنuserیاschema.
- همهٔتوکن‌هایفیلدواقعاًsupervisedوlabels≠−100بودند.
- برایهدفiازlogitموقعیتi−1استفادهشد؛logits_to_keepحافظهرامحدودکرد.
- ۳تستجدید:عدم‌شمارشuser،ردفیلدخالی/غیرعلّی،برابریCEباtinyQwenمرجعکامل. سومدرمحلیبه‌علتنبودtorchskipبودولیCIواقعاًپاسشد.
- ۴۸تولیدآزاد،۹۶ارزیابیTeacherforcing؛هیچوزنیعوضنشد. replayاینمرحلهارزیابینشد.

## تصمیم
پایلوتقبلیهمچنانمردوداست؛گیتتغییرنکرد. «فقطدادهبیشتر/فقطگامبیشتر»ازایننتیجهقابل‌تجویزنیست. پیشازrunطولانیبعدی،مداخلهٔبعدیبایدآزمونمحدودِ **فیت‌پذیریوظیفهباlossفیلدمحور** باشد: CEتمامواژگانرویengineازquery/ساختارجداوزن‌دهیشود،نهتحمیلنامصحیحباتبدیلpromptیاروتربیرونی. ابتداگرادیانومحاسبهمرجعومثالنقضکاهشquery/افتreplayبایدتستشوند؛سپسگیتفیتودامنهٔپایلوتازپیشثبتشود. اینفقطفرضآزمونبعدیاست؛هنوزپیاده/آموزش/تأییدنشدهواطمینانبهحلنداریم.

## محدودیت و ارتباط با کل محصول
اینممیزیروی۲۴نمونهجدیدtrainو۲۴کنترلمصنوعیاست؛داوریانسانیمستقلندارد. کنترل‌هاقبلاًدیده‌شده‌اند. نهکیفیتواقعیجستجو،نهتوانکلزبان،نهDPO/چالشگر/داوریودانشپایدارمحصولاثباتشد. خروجیاینمرحلهتشخیصقابل‌بازتولیداست،نهوزنقابل‌انتشار.

## ردیابی
- https://github.com/alisport1384/AAIP2/actions/runs/47410198402
- کداجرا:2746ad7
- fit-probe/fit-probe/report.jsonوsummary.json؛فایل‌هایrawtrain-freeوtrain/control-tfکنارشان.
- fit-probe-job-145311350768.logدردایرکتوریAAIP2-work؛نامواقعیازلیستفایل‌هاقابلمشاهده‌است.
- گزارشمرکزیACTIVITY-AND-CHECKPOINT-fa.mdهمهدرخواست‌ها،تصمیم‌ها،ردهاوcheckpointهارا دارد.

پژوهشپیشازفعالیت:
https://huggingface.co/docs/transformers/en/model_doc/qwen2
https://huggingface.co/blog/gradient_accumulation
https://arxiv.org/html/1905.10617.pdf — تفاوتteacherforcing/generation؛خودمقالهاحتیاطدارد،علتقطعیدرپروژهفرضنشد.
https://arxiv.org/pdf/2402.08971 — تمایزstructure/slotlossایده‌ایبرایآزموناست،نهتضمینموفقیتاینمدل.

خطایاجرایی:lookupworkflowبلافاصلهپسpushدرlistنبودوStopIterationداد؛هیچdispatchنشدهبود. GETبافایل‌ناممطابقAPIرسمیworkflowID441313566راداد؛فقطیکdispatchانجامشد. رانکامل،artifactدانلود،نتیجهباثباتوزنخوانده‌شدوگزارششد؛هیچrunفعالیباقینیست.

چک‌پوینتپایان:بدونtrainingجدید،بدونexport/publish،مبدأووزناصلیبدونتغییر؛گزارشدرAAIP2ثبتوپوشدادهشد؛فقطفرضnextfieldloss،نهحلکیفیت.


## ادامه طبق تأکید مجدد کاربر — پایلوت field-balanced (پیش از نتیجه)
# پروتکل پیش از اجرا — پایلوت field-balanced v1

## درخواست کاربر و وضعیت آغاز
کاربر نتیجهٔ واقعی می‌خواهد؛ پیش از هر مرحله پژوهش وب، تلاش برای رد با مثال نقض و در صورت رد پژوهش دوباره؛ ثبت فعالیت، علت پذیرش/رد و چک‌پوینت مرحله‌به‌مرحله در گزارش موجود پس از بازخوانی آن. فقط AAIP2 تغییر کند؛ آموزش CPU و پایش تا پایان کامل ران. گزارش مرکزی ACTIVITY-AND-CHECKPOINT-fa.md از ابتدا و آخرین تصمیم‌ها بازخوانی شد؛ قسمت‌های تاریخی بدون بازنویسی حفظ شدند.

شواهد پیشین: semantic-v1 روی train فقط ۵/۲۴ موتور درست و ۲/۲۴ قبولی کامل؛ روی کنترل ۲/۲۴ قبولی. NLL کل کم شد ولی رتبهٔ اولین توکن موتور ۴/۲۴ ماند. پس «فقط مشکل تعمیم است» رد شده؛ علت یکتا هنوز معلوم نیست.

## پژوهش قبل از پیاده‌سازی و آزمون رد
۱. SLGM، arxiv2402.08971: جداسازی structure/slot loss انگیزهٔ بررسی فیلدهاست. روش ما کپی کامل آن نیست: در این آزمایش CE همچنان بر تمام vocabulary است و decoding محدود به enum نمی‌شود.
۲. PyTorch CrossEntropyLoss: reduction=none برای محاسبهٔ صریح میانگین گروه‌ها؛ وزن کلاس با وزن فیلد یکی نیست.
۳. مثال نقض فرض «loss جدید کاهش یابد پس همهٔ فیلدها بهتر می‌شوند»: engine/query/rest از (۴،۱،۱) به (۱،۳،۱)، هدف وزنی از۲٫۵ به۱٫۵ کاهش می‌یابد، اما query بدتر شده است. **فرض تضمین همه‌فیلدی رد شد.** آزمون آن در تست‌هاست؛ مقادیر حسابی نیز مستقل از torch بررسی شدند.
۴. پس از رد، پژوهش مجدد Gradient Surgery/PCGrad (NeurIPS2020): تعارض گرادیان‌ها ممکن است، ولی در مدل ما هنوز اندازه‌گیری نشده؛ از مقاله علت قطعی یا تضمین درمان استنتاج نمی‌کنیم. PCGrad اضافه نمی‌شود تا آزمایش چندمداخله‌ای نشود. معیارهای query، dev و کنترل حفظ می‌شوند؛ عبور loss به‌تنهایی کافی نیست.

## مداخلهٔ یگانه نسبت به semantic-v1
- همان پایه468938755؛ نه آداپتور مردود469571396.
- همان۲۴ نمونهٔ جدید +۲۴ replay، ترتیب، schema، mask، seed42، q/v LoRA r8 alpha16 dropout0، lr1e-4، AdamW wd.01،۲۴گام،warmup2/linear/clip1 و CPU fp32.
- تطبیق byte-for-byte فایل۴۸ردیفی train با شواهد draft قبلی پیش از آموزش اجباری است. کنترل‌ها هم دقیقاً تطبیق داده می‌شوند.
- تنها تغییر آموزشی: در شاخهٔ new،
  Lnew = 0.5 mean CE(engine value) + 0.25 mean CE(query value) + 0.25 mean CE(other valid assistant tokens).
  هر گام: L = 0.5 Lnew + 0.5 Lreplay.
- CE تمام واژگان؛ بدون inject نام موتور به user، بدون router بیرونی، بدون constrained decoding. query و EOS/ساختار همچنان supervision دارند. این ضرایب برابری norm گرادیان یا حفظ مهارت را تضمین نمی‌کنند.
- فیلدها با offsetهای همان توکنایز کامل، فقط در assistant و روی labelهای معتبر، بدون همپوشانی و بدون توکن علّی صفر انتخاب می‌شوند. missing/empty/duplicate/overlap/NaN => توقف. سقف۱۶۰۰، بدون truncate/drop.

## آزمون نرم‌افزاری اجباری قبل از آموزش
چهار تست جدید: ضرایب مستقل از طول فیلدها؛ رد partition نامعتبر؛ loss و گرادیان tinyQwen مطابق مرجع کامل؛ مثال نقض بهبود هدف با افت query. کل suite در CPU CI باید پاس شود. تست‌های torch در محیط محلی فاقد آن skip هستند و پاس ادعا نمی‌شوند؛ معیار اجرا CI واقعی است.

## ارزیابی و گیت قفل‌شده پیش از نتیجه
قبل: همان۲۴کنترل و۲۰dev، به‌علاوه Teacherforcing روی۲۴train برای engine/query/rest و first-token margin. بعد: همان‌ها، تولید آزاد۲۴train و Teacherforcing همان۲۴train. حداکثر۱۹۲توکن،greedy،beam1،schema ثابت. baseline train-free از fit-audit موجود است، نه کنترل تازه.

معیار مشترک قبلی بدون تغییر:
- کنترل strict حداقل max(12,before) از۲۴، حداقل۴ پاس در هر زبان؛
- حداقل یک گروه کامل شش‌موتوره؛
- عدم افت شمارش FA/EN/routing در dev.
معیار فیت اضافه‌شده پیش از اجرا:
- حداقل۲۰/۲۴ engine درست روی train و حداقل۱۲/۲۴ قبولی کامل train.
- افت loss یا بهترشدن margin به‌تنهایی هیچ گیتی را پاس نمی‌کند.

این کنترل‌ها قبلاً مشاهده شده‌اند و اکنون development هستند؛ قبولی اجازهٔ انتشار یا ادعای تعمیم مستقل نمی‌دهد. در صورت عبور، قبل از اجرای full/export باید آزمون تازه و ازپیش‌فریز‌شده جدا طراحی شود. در صورت رد، این recipe خودکار بلند نمی‌شود و پس از نتیجه معیارها عوض نخواهند شد.

## ذخیره، پایش و محدودیت
draft کاملاً جدا؛ قبل از train، evidence و audit؛ گام۱۲ adapter+optimizer/scheduler/RNG؛ در پایان raw/adapter. نام assetها برای سازگاری semantic-* باقی می‌ماند ولی فقط در draft جدید ذخیره می‌شود؛ وزن/درفت قبلی تغییر نمی‌کند. resume این checkpoint آزموده نشده است. Artifact با always و فایل‌های تدریجی حفظ می‌شود؛ ران تا پایان پایش خواهد شد.

کنترل و train مصنوعی، موضوع‌ها محدود، داوری مستقل انسانی ندارند؛ scorer واژه‌ای quality واقعی جستجو نیست. سهم فیلد در loss، شاهد مستقیم اندازهٔ گرادیان یا علت شکست نیست. این آزمایش فقط کفایت همین تغییر هدف در همین recipe را می‌سنجد، نه کفایت عمومی field-loss یا ظرفیت ذاتی مدل را.

## منابع مرحله
https://arxiv.org/html/2402.08971
https://docs.pytorch.org/docs/main/generated/torch.nn.CrossEntropyLoss.html
https://proceedings.neurips.cc/paper/2020/file/3fe78a8acf5fda99de95303940a2420c-Paper.pdf
https://huggingface.co/docs/transformers/en/model_doc/qwen2

### چک‌پوینت اجرا
- ابتدا جستجوی وب انجام شد؛ سپس ابتدای گزارش و آخرین بخش‌ها بازخوانی شدند. ادعای بازخوانی تمام گزارش تاریخی در این نوبت نداریم.
- کد هدف و چهار تست جدید نوشته شد؛ py_compile پاس. اجرای محلی ترکیبی۵pass و۵skip بود؛ شامل۴تست هدف جدید که torch ندارند وskipشده‌اند. CI باید این‌ها را واقعاً اجرا کند.
- مثال نقض، ادعای تضمین بهبود همهٔ فیلدها را رد کرد؛ مطابق درخواست پژوهش مجدد PCGrad انجام شد. تضمین کنار گذاشته شد، نه گیت‌ها؛ فقط فرض محدود و آزمون‌پذیر باقی ماند.
- اکنون تصمیم به اجرای یک پایلوت۲۴گامی با هدف متفاوت و همهٔ پارامترهای قبلی ثابت است؛ draft جدا ساخته و پیش از dispatch ثبت خواهد شد. هیچ نتیجه‌ای هنوز دیده نشده است.

### Dispatch پس از پژوهش API
GET مستقیم workflow به جای list شکننده: ID 441336531. draft جدا 469652511 ساخته شد؛ workflow_dispatch فقط یک بار،پاسخ204،commit7d8b706. هیچ asset قدیمی تغییر نکرد و هیچ release منتشر نشد.

Field-balanced v1 run 47414296049; head 7d8b706515e90c23111896e20f8f2826c052065b; monitor started.

Monitor 2026-12-04T20:01:28.411514+00:00 []

Monitor 2026-12-04T20:02:13.926212+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "in_progress", null], ["Regression and frozen data checks", "pending", null], ["Audited field-balanced contrast pilot on CPU", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T20:02:59.462868+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Regression and frozen data checks", "completed", "success"], ["Audited field-balanced contrast pilot on CPU", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

### پایش شواهد قبل از آموزش
semantic-before در draft جدید با SHA256 دانلود و تأیید شد. ممیزی: {"rows": 48, "max_input_tokens": 1546, "max_length": 1600, "supervised_by_role": {"new": 696, "replay": 4675}, "rows_dropped": 0, "objective": "equal example pair, 0.5 each", "new_objective": "0.5 engine mean CE + 0.25 query mean CE + 0.25 remaining assistant mean CE; full vocabulary", "prior_training_rows_identical": true}
baseline: {"control": {"fa": 0, "en": 2, "routing": 2}, "dev": {"fa": 0, "en": 6, "routing": 3}}
مقادیر معیارها دست‌نخورده ماندند.

بازبینی ضدخطای baseline: IDهای۲۴train و NLLفیلدengineباfit-auditپایه تطبیق یافت؛بیشینه اختلاف 0.0. این تطبیق مربوط به پیش از آموزش است،نه موفقیت کاندید.

پایش میان‌ران 2026-12-04T20:23:43.041543+00:00: [{"name": "semantic-before.tar", "size": 225280}, {"name": "semantic-before.tar.sha256", "size": 65}, {"name": "semantic-midpoint.tar", "size": 6615040}, {"name": "semantic-midpoint.tar.sha256", "size": 65}]؛runهنوزin_progress. وجودmidpointنشانهذخیرهگام۱۲است،نهکیفیتونهتأییدresume.

Monitor 2026-12-04T20:40:08.494054+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Regression and frozen data checks", "completed", "success"], ["Audited field-balanced contrast pilot on CPU", "completed", "failure"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Field-balanced run completed failure; logs and artifacts downloaded.


## نتیجهٔ نهایی field-balanced v1 — 2026-12-04T20:42:24.084399+00:00
# نتیجهٔ پایلوت وزن‌دهی فیلدی — field-balanced v1

**پایلوت تا پایان اجرا و پایش شد، اما گیت کیفیت و گیت فیت را رد کرد. مسئلهٔ کیفیت هنوز حل نشده است.**

## ۱. درخواست و اقدام مطابق آن
درخواست کاربر: نتیجهٔ واقعی، پژوهش وب پیش از اقدام، تلاش برای رد با مثال نقض و در صورت رد پژوهش مجدد؛ ابتدا خواندن گزارش موجود و سپس تکمیل همان فایل با دلیل تأیید/رد و چک‌پوینت تصمیم‌ها. فقط AAIP2 تغییر کند؛ آموزش CPU و پایش کامل ران.

ابتدا جستجو، سپس بازخوانی ابتدا و آخرین بخش‌های گزارش مرکزی انجام شد. گزارش تاریخی بازنویسی نشد. پروتکل پیش از دیدن نتیجه در commit `7d8b706` ثبت شد. چهار تست تازه و تمام۲۲۳تست CI پاس شدند؛۵هشدار. آزمون‌های وابسته به torch در محلی skip بودند، اما در CI واقعاً اجرا و پاس شدند.

## ۲. تلاش برای رد و پژوهش دوباره
فرض قویِ «کاهش loss وزن‌دهی‌شده، همهٔ فیلدها را بهتر می‌کند» با مثال نقض رد شد: engine/query/rest از(۴،۱،۱) به(۱،۳،۱) می‌روند؛ هدف وزنی از۲٫۵ به۱٫۵ می‌رسد، اما query بدتر می‌شود. بعد از این رد، پژوهش مجدد دربارهٔ تعارض گرادیان و PCGrad انجام شد. نتیجه: تضمین کنار گذاشته شد؛ ادعای وجود قطعی تعارض در مدل ما یا ضرورت PCGrad نکردیم. برای حفظ یک تغییر آموزشی، PCGrad به این ران اضافه نشد و گیت‌های رفتاری حفظ شدند.

فرض محدودِ قابل‌آزمون باقی ماند: آیا همین افزایش سهم مستقیم خطای موتور، با سایر شرایط ثابت، برای فیت و کنترل‌های موجود کافی است؟ نتیجهٔ این فرض پایین ثبت شده است.

## ۳. تنها تغییر آموزشی
همان پایه468938755، همان۲۴نمونهٔ جدید+۲۴replay، ترتیب،seed42،schema و mask،LoRA q/v r8 alpha16 dropout0،lr1e-4،AdamW wd.01،warmup2،linear،clip1 و۲۴گام CPU fp32.

در شاخهٔ new:

`Lnew = 0.5 mean CE(engine) + 0.25 mean CE(query) + 0.25 mean CE(other assistant tokens)`

در هر گام:

`L = 0.5 Lnew + 0.5 Lreplay`

CE همچنان بر تمام واژگان است. هیچ نام موتور به user تزریق نشد، router بیرونی یا decoding محدودشده اضافه نشد. وزن‌دهی فیلد با تضمین برابری norm گرادیان متفاوت است.

### صحت‌سنجی پیش از آموزش
- فایل۴۸ردیفی train با شواهد پایلوت قبلی byte-for-byte یکسان بود؛ کنترل‌ها هم یکسان بودند.
- تمام نمونه‌ها حفظ شدند؛ بیشترین طول۱۵۴۶≤۱۶۰۰؛ بدون truncate/drop.
- supervised tokens: new696 وreplay4675؛ mask همهٔ فیلدها معتبر بود.
- baseline خطای موتور برای تک‌تک۲۴train با ممیزی قبلی اختلاف دقیقاً صفر داشت.
- تست ضرایب مستقل از طول، partition نامعتبر، تطبیق loss و گرادیان tinyQwen با مرجع کامل، و مثال نقض افت query پاس شدند.

## ۴. تکمیل واقعی اجرا
- ران: https://github.com/alisport1384/AAIP2/actions/runs/47414296049
- ۲۴گام کامل؛ زمان خود آموزش۶۸۹٫۸۲ثانیه، حدود۱۱٫۵دقیقه. کل workflow با آماده‌سازی، ارزیابی و ذخیره حدود۳۹دقیقه بود.
- ۱۱۲تولید آزاد و۴۸ارزیابی teacher-forcing؛ سقف۱۹۲،greedy،beam1.
- draft مستقل469652511؛ evidence قبل، checkpoint گام۱۲ و آداپتور/گزارش نهایی ذخیره شدند.
- checkpoint شامل optimizer/scheduler/RNG است؛ resume آن در این مرحله آزموده نشد.
- `completed/failure` ناشی از پیام صریح `SEMANTIC_PILOT_BLOCKED: do not expand` بود، نه crash آموزش. نام پیام و assetهای semantic-* برای سازگاری قبلی حفظ شده‌اند؛ محتوای آن‌ها در draft جدید مربوط به field-balanced است.

## ۵. نتیجهٔ رفتاری و مقایسهٔ هم‌شرایط
|معیار|پایه|هدف قبلی|هدف فیلدی جدید|
|---|---:|---:|---:|
|قبولی کامل کنترل|۲/۲۴|۲/۲۴|۲/۲۴|
|موتور درست کنترل، مستقل از query|۵/۲۴|۵/۲۴|۵/۲۴|
|کنترل فارسی، قبولی کامل|۰/۱۲|۰/۱۲|۰/۱۲|
|کنترل انگلیسی، قبولی کامل|۲/۱۲|۲/۱۲|۲/۱۲|
|گروه کامل شش‌موتورهٔ کنترل|۰/۴|۰/۴|۰/۴|
|قبولی کامل train|۱/۲۴|۲/۲۴|۲/۲۴|
|موتور درست train|۴/۲۴|۵/۲۴|۵/۲۴|

dev در حالت جدید نیز FA0/10،EN6/10،routing3/8 ماند. انتخاب موتور به‌تنهایی روی dev از۵به۸از۸ بهتر شد، اما queryهای لازم در موارد بیشتری حفظ نشدند؛ قبولی کامل routing همان۳از۸ ماند. بنابراین این بهبود جزئی را پنهان نمی‌کنیم، ولی آن را حل مشکل نمی‌نامیم.

### علت قطعی رد گیت
پیش از نتیجه مقرر بود: کنترل≥۱۲از۲۴ و حداقل۴پاس در هر زبان، حداقل یک گروه۶تایی کامل، عدم افت dev؛ همچنین train engine≥۲۰از۲۴ و train strict≥۱۲از۲۴. معیارهای کنترل و train پاس نشدند. هیچ آستانه‌ای پس از نتیجه تغییر نکرد.

## ۶. آیا هدف فیلدی هیچ اثری نداشت؟
خیر؛ «هیچ اثر نداشت» هم نادرست است. خطای فیلد موتور تحت teacher-forcing کاهش بیشتری داشت:

|روی همان۲۴train|پایه|هدف قبلی|هدف فیلدی|
|---|---:|---:|---:|
|NLL موتور؛ کمتر بهتر|۱٫۵۴۴۳|۱٫۲۸۸۶|۱٫۱۵۱۵|
|NLL query|۳٫۲۴۹۱|۲٫۶۲۶۰|۲٫۵۴۰۸|
|میانگین margin اولین توکن موتور|−۱٫۸۷۷۹|−۱٫۳۵۰۷|−۰٫۹۷۵۸|
|اولین توکن موتور، رتبهٔاول درست بین۶گزینه|۴/۲۴|۴/۲۴|۴/۲۴|

هدف فیلدی، موتور درست را محتمل‌تر کرد، اما تعداد عبور از رقیب در تصمیم اولین توکن بیشتر نشد و رفتار آزاد به سطح پذیرش نرسید. margin فقط مقایسهٔ شش اولین‌توکن متمایز است، نه احتمال کامل نام‌های چندتوکنی. teacher-forcing هم به مدل query و پیشوند درست می‌دهد؛ امتیازش دقت استقرار نیست.

متن۲۳از۲۴خروجی کنترل و۲۳از۲۴خروجی train نسبت به هدف قبلی عوض شد؛ پس ثابت‌ماندن درصدها به معنی ثابت‌ماندن مدل نیست. در کنترلِ هدف فیلدی هیچ cap-hit رخ نداد؛۲۳web call معتبر و یک انتخاب kb_list_categories وجود داشت. از۲۳web call،۲۱موردscholar و۲موردgeneral_web بود؛ چهارگروه دیگر انتخاب نشدند.

## ۷. مثال‌های نقض نتیجهٔ خوش‌بینانه
- درخواست کارآزمایی سمعک در انگلیسی query مربوط به درمان تولید کرد، ولی engine همچنانscholar بود، نهpubmed.
- درخواست مخزن و issue نرم‌افزار سمعک در انگلیسی بهscholar رفت، نهcode.
- در train فارسی، درخواست پیش‌چاپ آلودگی هوا همچنان بهqueryالکل وgeneral_web منحرف شد.
این موارد خروجی خام‌اند؛ صرفاً سخت‌گیری scorer نیستند. در عین حال scorerواژه‌ای می‌تواند queryمعناییِ معادل را رد کند؛ به همین دلیل موتور درست مستقل ازquery نیز گزارش شد و آن هم گیت را پاس نکرد.

## ۸. چه چیزی رد شد، چه چیزی ثابت نشد؟
**رد شد:** کفایت این تغییر وزن‌دهی در همین recipe۲۴گامی برای فیت و کیفیت موردنیاز. علت عملی رد، مقادیر گیت‌ها و پابرجاماندن خطاهای موتور و موضوع query است.

**ثابت نشد:** علت یکتای مشکل، کمبود ظرفیت ذاتی مدل، خراب‌بودن gradient، کافی‌بودن گام‌های بیشتر، یا بی‌فایده‌بودن عمومی field-loss. نرم‌افزار هدف تست شد، اما این معادل تضمین رفتار نیست. تمام lossهای مهم بهبود یافته‌اند؛ باز هم خروجی آزاد نامطلوب مانده است.

من از موفقیت این مداخله مطمئن نبودم و قبلاً هم تضمین نکرده بودم؛ بااین‌حال فرضِ کفایت آن اکنون با نتیجه رد شده و به‌عنوان راه‌حل پذیرفته نمی‌شود. چون یک seed اجرا شده و محاسبهٔ sparse-logits در شاخهٔ جدید به کار رفته، ادعای تخمین آماری اثر علّی نمی‌کنیم؛ تطبیق گرادیان مرجع و baseline، عوامل اجرایی شناخته‌شده را کنترل کرده‌اند.

## ۹. پژوهش دوباره پس از رد و تصمیم بعدی
پس از مشاهدهٔ شکست، مطابق دستور کاربر دوباره دربارهٔ sanity check فیت یک زیرمجموعهٔ کوچک پژوهش شد. منبع دانشگاهی توصیه می‌کند پیش از آموزش بزرگ، قابلیت فیت مجموعهٔ بسیار کوچک بررسی شود؛ همان منبع هشدار می‌دهد که حتی memorization موفق هم صحت داده و تعمیم را تضمین نمی‌کند.

تصمیم: این recipe خودکار بلند نمی‌شود؛ full250،merge یاexportجدید اجرا نمی‌شود. آزمون بعدی لازم، یک آزمایش تشخیصی **فیت‌پذیری میکرو روی مجموعهٔ ثابتِ متوازن با ثبت گرادیان و اندازهٔ update** است؛ جدا از کاندید انتشار، با سقف هزینه و معیار ازپیش‌ثبت‌شده. باید معلوم کند پیش از افزودن replay و ادعای تعمیم، امکان جابه‌جایی تصمیم موتور روی همان چند نمونه وجود دارد یا نه. موفقیت آن فقط یک sanity check است. این آزمون هنوز اجرا نشده و recipe آن هنوز قفل نشده است؛ از نتیجهٔ فعلی نسخهٔ قطعی برای LR/rank/تعدادگام صادر نمی‌کنیم.

## ۱۰. شواهد، گزارش مرکزی و وضعیت محصول
- فایل خام: `field-pilot/field-pilot/report.json` و `posthoc-audit.json`.
- آداپتور و evidence از draft دانلود شدند؛ اندازه وSHA256 بررسی شد و report درdraftباartifact یکسان بود.
- فایل‌های قابل‌بازتولید و پروتکل در `experiments/field_balanced_v1/`؛ گزارش و خلاصهٔ نتیجه نیز آنجا ثبت می‌شوند.
- گزارش مرکزی واحد: `ACTIVITY-AND-CHECKPOINT-fa.md`؛ درخواست کاربر، پژوهش‌ها، مثال نقض، علت رد و تصمیم‌ها مرحله‌به‌مرحله به آن افزوده شدند.
- داده‌ها مصنوعی، کنترل‌ها قبلاً دیده‌شده و اکنون development هستند؛ داوری انسانی مستقل یا تضمین کیفیت واقعی جستجو نداریم.
- دامنهٔ این مرحله فقط هستهٔ انتخاب ابزارِ continuationLoRA است. کل محصول ابزار، وب، بازیابی، داوری و ثبت دانش دارد؛ این ران تکمیل همهٔ آن‌ها، DPO/آداپتورچالشگر یا تضمین۳۲بیت نیست.
- مبدأ و وزن اصلی دست‌نخورده‌اند؛ هیچ release تأیید یا منتشر نشده است. در پایان این مرحله هیچ run فعالی باقی نیست.

## منابع پژوهش این نوبت
- https://arxiv.org/html/2402.08971 — انگیزهٔ جداسازی structure/slot؛ نه تضمین این recipe.
- https://docs.pytorch.org/docs/main/generated/torch.nn.CrossEntropyLoss.html — محاسبهٔ صریح CEبدون reductionکلی.
- https://proceedings.neurips.cc/paper/2020/file/3fe78a8acf5fda99de95303940a2420c-Paper.pdf — پژوهش مجدد پس از رد تضمین همه‌فیلدی؛ PCGradاجرا نشد.
- https://docs.github.com/en/rest/actions/workflows — lookupمستقیمworkflowودispatch؛ این بار خطای lookupقبلی تکرار نشد.
- https://compsci682.github.io/notes/neural-networks-3/ — پژوهش پس از رد پایلوت؛ sanitycheckفیت کوچک و محدودیت آن.

### چک‌پوینت پایان این درخواست
۱. درخواست مجدد کاربر و تعهد پژوهش/ثبت/رد بازخوانی و ثبت شد.
۲. پژوهش اولیه، مثال نقض، رد تضمین و پژوهش دوباره انجام شد.
۳. هدف/تست/پروتکل قبل از نتیجه ثبت و commit7d8b706شد.
۴. فقط یکdispatch،draft469652511،run47414296049؛پایش تاcompleted/failure ادامه یافت.
۵. همه۲۲۳تست و۲۴گام پاس/تمام؛گیت رفتاری وfit رد.
۶. rawها بازبینی،artifact/hash/اندازه‌ها تأیید؛گزارش نهایی وعلت رد اضافه شد.
۷. پژوهش دوباره پس از شکست انجام و آزمونمیکرو فقط به‌عنوان اقدام بعدیِ اجرا‌نشده ثبت شد.
۸. نه تمدید اینrecipe،نهpublish/export،نهتغییر مبدأ؛گزارش نتیجه به AAIP2 پوش و فایل فارسی ارائه می‌شود.


## ادامه — پیش‌ثبت microfit v1، پیش از مشاهدهٔ نتیجه
# پیش‌ثبت microfit v1 — آزمون تشخیصی، نه کاندید انتشار

## درخواست و تصمیم
کاربر خواسته ادامه دهیم، با پژوهش پیش از هر مرحله، مثال نقض و پژوهش مجدد در صورت رد، ثبت همهٔ مراحل و علت‌ها در همان گزارش موجود پس از خواندن آن، و پایش تا پایان. گزارش مرکزی و تصمیم آخر ابتدا خوانده شد. آخرین پایلوت field-balanced روی trainموتور۵/۲۴ و کنترلstrict۲/۲۴ ماند؛ پس مسیر بعد، sanitycheck فیت کوچک است، نه تمدید آن recipe.

## پژوهش و تلاش برای رد
- CS231n: تلاش برای overfit یک زیرمجموعهٔ کوچک با حذف regularization، قبل از آموزش بزرگ؛ اما این تضمین صحت داده یا تعمیم نیست.
- ضد مثالِ ادعای قوی «microfit موفق پس محصول درست»: می‌توان برچسب غلطِ ثابت را هم حفظ کرد؛ همچنین فیت شش سؤال انگلیسی دقت فارسی را نشان نمی‌دهد. این ادعا رد شد. پژوهش مجدد contrastsets نشان می‌دهد آزمون‌های محدود نمی‌توانند تمام مرز تصمیم را تأیید کنند. بنابراین این آزمایش فقط sanity است.
- مستندات PEFT: A تصادفی و B صفر است؛ در اولین backward ممکن است گرادیان Aصفر باشد، درحالی‌که Bگرادیان دارد. تست صریح این مورد اضافه شد تا صفر اول Aرا خطای جریان گرادیان نخوانیم.
- ضد مثال TFکافی نیست: gate با نمونهٔ TFکامل ولی queryغلط در generation باید رد شود؛ تست قبل از اجرا ثبت شد.

## دامنه و دادهٔ قفل‌شده
شش ردیف موجود از semantic-v1: topic_group=air_pollution وlanguage=en، هر ششengine دقیقاً یک‌بار؛ userفاقدنامenum،queryهدف برای همه airpollution و نوع منبع در userمتفاوت است. این داده trainِ عمداً تکرارشونده است و هیچ holdout/تعمیم ادعا نمی‌شود. دادهٔ کنترل جدید برای انتخاب recipe به کار نمی‌رود.

## recipe تشخیصیِ محدود
پایه اصلی468938755، نه adapterمردود. CPUfp32،۴thread،seed42،LoRAq/v r8alpha16dropout0. فقط CEتمامواژگان برتوکن‌های مقدارengine. query/ساختار در این آزمایش loss ندارند، لذا وزن خروجی **قابل انتشار نیست**. همهٔ شش نمونه در هر گام، با گرادیان میانگین per-example، قبل از یک optimizerstepمصرف می‌شوند.

حد ثابت۴۸گام full-batch-six،AdamWlr1e-3ثابت،weightdecay0،بدونscheduler/replay،clip1. انتخاب این LR/حد، recipeازپیش‌ثبت‌شده برای sanity است، نه مقدار بهینهٔ اثبات‌شده. چند عامل عمداً از pipelineمحصول حذف شده‌اند؛ از نتیجه علت یکتای شکست قبلی را استنتاج نمی‌کنیم. اگر finitegradient/updateنباشد فوراً توقف؛ اگر در۴۸گام فیت نشود، خودکار تمدید یا sweepنمی‌شود.

## ثبت و ارزیابی
پیش از آموزش: ChatML/tokenizer/maskواقعی، اعتبار توکن‌های فیلد،۶ردیف به همراه beforeTF/beforefree وplan درdraftمجزا. در هر گام: lossشش‌نمونه،globalgradnormقبلclip،گرادیان A/B،تعدادtensorsغیرصفر،updateL2،weightL2،ratio(برایBصفرمقدارnull)،deltafrominit. آستانهٔgradientfinite/nonzeroوupdateغیرصفراجباری.
TFباqueryصحیح درگام‌های۰/۸/۱۶/۲۴/۳۲/۴۰/۴۸؛marginفقط اولینتوکن۶گزینه است،نه probabilityکاملenum. تولیدآزادقبلوگام۴۸؛greedybeam1،schemaقبلی،سقف۱۹۲. حداکثر۱۲تولیدآزاد،۴۲forwardTFثبت‌شده،۲۸۸forward/backwardآموزشی. داده یا گیت بر اساس snapshotتغییر نمی‌کند.

## معیارها، قبل از نتیجه
- conditional_fit: میانگین NLLفیلدengine≤۰٫۱ وfirst-token-correct۶/۶ درگام۴۸.
- free_fit: شش نمونه،engineدرست۶/۶ وstrictquery۶/۶ وبدونcap-hit.
- sanity_passed فقطاگرهردو برقرارند. TFموفق/freeناموفق شاهدلزومبررسیپیشوندتولیداست،نهاثباتعلتیکتایexposurebias.
- حتی sanity_passed=true => release_approved=false. هیچ گیت قبلی محصول/Golden تغییر نمی‌کند. شکستsanity،کمبودظرفیتذاتییاخرابیقطعیpipelineرا ثابت نمی‌کند؛حدگام/LR/فضایadapterمحدود بوده‌اند.

## ذخیره و ایمنی دامنه
draftجدا؛checkpointگام۲۴دارایadapter،optimizer،TorchRNG؛exactresumeآزموده نمی‌شود. گزارش/trace/adapterنهایی درdraft،artifactalways برای خطا/رد/پاس. وزن اصلی وdraftهایقبلی دست‌نخورده؛مخزنمبدأتغییرنمی‌کند؛export/publishاجرا نمی‌شود. زمانreport با نام train_and_tf_snapshot_secondsشاملsnapshotهایTFوآپلودمیانه است،نه صرفاًزمان خالص training.

## منابع
https://github.com/cs231n/cs231n.github.io/blob/master/neural-networks-3.md
https://huggingface.co/docs/peft/en/developer_guides/lora
https://arxiv.org/abs/2004.02709

### فعالیت‌ها و چک‌پوینت پیش از dispatch
۱. جستجوی وب CS231n قبل از بازخوانی گزارش و کد انجام شد.
۲. تصمیم آخر گزارش خوانده شد؛گیت‌های قبلی دست‌نخورده‌اند.
۳. پژوهش PEFT برای تفسیر گرادیان اولیه و بازپژوهی contrastsets پس از رد ادعای تعمیم صورت گرفت.
۴. microfitکد ودو تست اضافه شد؛py_compileپاس؛محلی۱passو۱skipبه‌علتنبودtorch. تستskipپاسفرضنشد؛CIاجباریقبل‌آموزش.
۵. حد۴۸گام وگیتTF/freeپیشازنتیجه قفل شد؛اکنون commitوdispatchدرdraftمجزا انجام می‌شود.

Dispatch پس از پژوهش GitHub: workflowID441380899باGETمستقیم؛draftجدای469699495؛یکdispatch204؛commit85c54fa. هیچpublishیاoverwriteقبلی انجام نشد.

Microfit v1 run 47422327356; head 85c54fa1349053c5c01c68ab94bf9a84ad8dfb44; monitor started.

Monitor 2026-12-04T20:48:37.610716+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "in_progress", null], ["Run ./.github/actions/cpu-env", "pending", null], ["Run PYTHONPATH=src pytest -q", "pending", null], ["Six-example overfit diagnostic - never release", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T20:49:23.116343+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "in_progress", null], ["Six-example overfit diagnostic - never release", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-04T20:50:08.649508+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Six-example overfit diagnostic - never release", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

پایش میکروفیت 2026-12-04T21:01:16.840366+00:00:beforearchiveباSHA256تأیید وبارگیریشد؛{"before_free": {"fa": 0, "en": 0, "routing": 0}, "before_engine_correct": 0, "before_first_token_correct": 1, "before_engine_nll": 1.473262986088634, "assets": [["microfit-before.tar", 40960], ["microfit-before.tar.sha256", 65]]}
هنوزنتیجهپایانینداریم؛گیت/recipeتغییرنکرد.

پایش میکروفیت 2026-12-04T21:13:49.124091+00:00: [{"name": "microfit-before.tar", "size": 40960}, {"name": "microfit-before.tar.sha256", "size": 65}, {"name": "microfit-midpoint.tar", "size": 6604800}, {"name": "microfit-midpoint.tar.sha256", "size": 65}]؛run هنوز in_progress. وجود midpoint فقط ذخیرهٔ گام۲۴ را نشان می‌دهد؛ هیچ معیار قبولی تغییر نکرده است.

Monitor 2026-12-04T21:18:57.274346+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Six-example overfit diagnostic - never release", "completed", "failure"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Microfit run completed failure; logs and artifacts downloaded.


## نتیجهٔ نهایی microfit v1 — 2026-12-04T21:21:15.925763+00:00
# نتیجهٔ microfit v1 — فیت شرطی ممکن است، تولید آزاد هنوز مردود است

## نتیجهٔ اصلی
**مدل می‌تواند در این شش نمونهٔ انگلیسی، با query و پیشوند صحیح، فیلد موتور را بسیار خوب فیت کند؛ ولی این وزن، پاسخ آزاد سالم تولید نمی‌کند و منتشر نمی‌شود.** این تفکیک مشاهده‌شده است، نه حدس دربارهٔ کیفیت نهایی.

آزمون تا پایان پایش شد: ۴۸گام CPU کامل،۲۲۵تست CI پاس با۵هشدار. نتیجهٔ گیت: conditional_fit=true،free_fit=false،sanity=false،release_approved=false. workflowبه‌علت گیت شکست خورد، نه خرابی آموزش.

## درخواست، پژوهش و مثال نقض
کاربر خواسته بود ادامه دهیم، قبل از هر مرحله جستجوی وب کنیم، راه‌حل را با مثال نقض بسنجیم و در صورت رد دوباره پژوهش کنیم؛ همهٔ فعالیت‌ها، دلیل رد/تأیید و چک‌پوینت‌ها در گزارش موجود ثبت شوند.

ابتدا پژوهش CS231n انجام شد؛ سپس آخرین تصمیم گزارش مرکزی و کد مربوط خوانده شد. توصیهٔ overfitمجموعهٔ کوچک فقط sanitycheckاست. ادعای «موفقیت microfitپس محصول درست است» با مثال حفظ‌کردن برچسب غلط و محدودبودن زبان رد شد؛ پژوهش مجدد contrastsets انجام شد و ادعای تعمیم حذف شد.

مستندات PEFT دربارهٔ Aتصادفی/Bصفر بررسی شد و تست آن اضافه شد؛ صفر بودن گرادیان Aدر گام اول را نباید به انسداد جریان گرادیان تعبیر کرد. گیت نیز با TFکامل ولی queryغلط در تولید آزاد تست شد و باید آن را رد می‌کرد.

کد، پروتکل و حد هزینه قبل از خروجی درcommit85c54faقفل شدند؛ در طول ران هیچ داده، آستانه یا recipeتغییر نکرد.

## دقیقاً چه چیزی اجرا شد؟
- شش نمونهٔ موجود انگلیسی دربارهٔairpollution؛ هر شش نوع منبع یک بار. موضوع و queryهدف یکسان است و نوع منبع درuserعوض می‌شود؛ نامenumبهuserافزوده نشد.
- پایه468938755؛نهadapterمردودقبلی. CPUfp32،seed42،LoRAq/v r8alpha16dropout0.
- در هرگام تمام شش نمونه، با میانگین شش CEمخصوص مقدارengine؛ CEتمامvocabulary،بدون محدودکردن decoding.
- ۴۸گام ثابت،AdamWlr1e-3ثابت،wd0،clip1؛بدونreplay،schedulerیاlossquery/ساختار. این recipeعمداً تشخیصی و غیرقابل‌انتشار است.
- TFگام‌های۰/۸/۱۶/۲۴/۳۲/۴۰/۴۸؛تولیدآزادقبل ودرگام۴۸،greedybeam1و سقف۱۹۲. دوازده تولید آزاد و۴۲forwardTFثبت شد؛۲۸۸forward/backwardآموزشی.
- زمان ثبت‌شده۱۵۳۰٫۰۵ثانیه،حدود۲۵٫۵دقیقه، شامل آموزش،snapshotهایTFوآپلودمیانه است؛زمان خالصtrainingادعا نمی‌شود. کلworkflowحدود۳۰دقیقه بود.

## فیت با پیشوند و queryصحیح
|گام|NLLفیلدموتور؛کمتر بهتر|اولین توکن موتور درست،بین۶گزینه|NLLqueryکهآموزشداده‌نشد|
|---|---:|---:|---:|
|۰|۱٫۴۷۳۳|۱/۶|۰٫۱۶۵۸|
|۸|۰٫۰۲۲۷|۶/۶|۰٫۳۸۴۶|
|۱۶|۰٫۰۰۰۸۹|۶/۶|۰٫۶۸۹۸|
|۲۴|۰٫۰۰۰۳۰|۶/۶|۲٫۸۰۴۷|
|۳۲|۰٫۰۰۰۱۲|۶/۶|۳٫۶۸۷۰|
|۴۰|۰٫۰۰۰۰۷|۶/۶|۳٫۸۷۶۵|
|۴۸|۰٫۰۰۰۰۵|۶/۶|۳٫۸۷۸۴|

در اولین نقطهٔ پایش پس از شروع(گام۸)، شرطِ ازپیش‌ثبت‌شدهٔ conditionalfit برقرار شده بود:میانگینengineNLL≤۰٫۱و۶/۶first-tokencorrect. اما این شرط با queryوپیشوند صحیح محاسبه می‌شود؛ رتبه‌بندیfirst-token هم احتمال کامل نام چندتوکنی نیست.

## تولید آزاد نهایی: نمونهٔ نقض روشن
|معیار روی همان شش نمونه|قبل|گام۴۸|
|---|---:|---:|
|انتخاب موتور درست|۰/۶|۰/۶|
|پاسخ کاملاً درست|۰/۶|۰/۶|
|webcallمعتبر|۶/۶|۰/۶|
|رسیدن به سقف۱۹۲|۰/۶|۲/۶|

در یک خروجی،ساختارengine_groupبه رشتهٔ نامعتبر تبدیل شد؛در چند خروجیparametersبه‌جایargumentsیاابزارغلط ظاهر شد و بعضی پاسخ‌ها تکراری یا ناتمام شدند. این‌ها فقط خطای واژه‌شماریqueryنیستند؛ خودقالب و انتخاب ابزار هم از دست رفت.

**بنابراین گیت کلی sanityرد شد.** موفقیت TFبه‌تنهایی به‌عنوان موفقیت رفتاری پذیرفته نشد و آستانه‌ها پس از نتیجه تغییر نکردند.

## گرادیان و تغییر وزن: نتیجهٔ واقعی
تمام۴۸گام گرادیان وupdateمتناهی و غیرصفر داشتند.
- گام۱:۴۸تنسورBگرادیان غیرصفر داشتند؛gradientnormکلی۷٫۲۱۲۲قبلclip. گرادیانAصفر بود،مطابقBصفر اولیه؛updateA=۰وupdateB≈۰٫۴۴۲۳.
- ازگام۲تا۴۸،Aنیزگرادیان غیرصفر داشت؛درگام۲هر۴۸تنسورAغیرصفر بودند.
- گام۴۸:gradientnormکلی≈۰٫۰۰۱۰۴؛updateA≈۰٫۰۰۸۳۴وupdateB≈۰٫۰۰۹۴۸.
- فاصلهٔنهایی ازمقدارآغاز: A≈۳٫۹۹۴۳وB≈۳٫۲۹۶۱درL2.

پس توضیح «هیچ updateیاجریانگرادیانی وجود ندارد» برای این آزمون رد می‌شود. همچنین ناتوانی مطلق همین فضایq/v-LoRAدر فیت **شرطی همین شش نمونهٔ انگلیسی** رد شد؛ دربارهٔ تماموظایف یا فارسی نتیجه‌ای نمی‌دهد.

## چرا نتیجهٔ کاربردی شکست خورد؟ چه علتی قطعی نیست؟
هم‌زمان با بهترشدن فیلد نظارت‌شده،queryو بخش‌های دیگر که lossنداشتند بدتر شدند:میانگینnon-engineNLLاز۰٫۵۰۳۴به۲٫۸۷۰۶رسید و تولیدآزاد خراب شد. این شاهد مستقیمِ نبود کفایت engine-onlyبرای حفظ پاسخ سالم در همینrecipeاست.

از این یک ران نمی‌توان سهم مستقل LRبالاتر،تکرار۴۸گام،حذفreplayیاحذفlossساختاررا جدا کرد. عنوان «exposurebiasعلتقطعی است» هم درست نیست؛ فقط شکاف gold-prefixوself-generationمشاهده شد. بعد از رد، دوباره دربارهٔ همین تفاوت و فراموشی درLoRAپژوهش شد؛ مقاله را تضمین تشخیص مدل خودمان تلقی نکردیم.

### محدودیت طراحی که باید ثبت شود
برای گام۸فقط مقادیرTFذخیره شد،نهآداپتور و نهتولیدآزاد. بنابراین **نمی‌دانیم تولیدآزادگام۸خوب بوده یا نه**؛نمی‌توانیم بعداً یک «چک‌پوینت زودهنگامِ موفق» اعلام کنیم. checkpointوزن فقط گام۲۴و۴۸موجود است. درآزمونبعدی لازم است کنارsnapshotهایloss،خودadapterوتولیدآزاد نیز ذخیره شوند. این محدودیت درپروتکل وجود داشت؛اکنون پیامد آن صریح ثبت می‌شود.

من موفقیت رفتاری این آزمون را تضمین نکرده بودم؛ولی فرضِ کفایت engine-onlyبرای عبورsanityاکنون ردشده و به‌عنوان راه‌حل محصول پذیرفته نمی‌شود.

## تصمیم بعدی، بدون ادعای اجرا یا حل
- این آداپتور به محصول راه پیدا نمی‌کند؛publish،mergeیاexportجدید انجام نمی‌شود.
- اینrecipeبلندتر نمی‌شود و هیچ ادعای کیفیت فارسی/تعمیم/حفظreplayنداریم.
- آزمون بعدی باید همان مسئلهٔ شش‌نمونه‌ای را با supervisionهم‌زمانِ engine/query/ساختار،وپایش تولیدآزاد درهمان نقاط بررسی کند؛تا معلوم شود می‌توان فیت موتور را **همراه با**حفظفراخوان سالم به دست آورد یا نه. پروتکل و هزینهٔ آن باید قبل از اجرا قفل شود؛هنوز این آزمون اجرا نشده وrecipeآن قطعی نشده است.
- صرفاً کاهش NLL یا موفقیت conditionalfit دیگر ملاک عبور نیست؛معیار دوگانهٔرفتاری حفظ می‌شود. هیچگیت قبلی Golden/پایلوت‌های محصول تغییر نکرد.

## ذخیره و صحت شواهد
ران: https://github.com/alisport1384/AAIP2/actions/runs/47422327356

draftجدا469699495:microfit-before،microfit-midpoint(گام۲۴)،microfit-evidenceوmicrofit-adapterهمراهSHA256. اندازه وchecksumفایل‌های نهایی دانلودشده بررسی وreportدرفت باartifactیکسان شد. checkpointoptimizerوTorchRNGدارد؛exactresumeآزموده نشده است.

شواهد محلی:`microfit/microfit/report.json`،`summary.json`،`trace.json`،TFهای مرحله‌ای وfree-step-0/48. کد/پروتکل در`experiments/microfit_v1/`قابل‌ردیابی‌اند. گزارشمرکزی واحد`ACTIVITY-AND-CHECKPOINT-fa.md` تکمیل می‌شود. هر225تستCIواقعاًپاسشد؛محلی۱تستpassو۱torch-testskipبود وskipبه‌عنوانpassجا زده نشد.

این مرحله فقط تشخیص هستهٔ انتخاب ابزار است؛تکمیل محصول،DPO،آداپتورچالشگر،داوری/ثبت دانش یا تضمین۳۲بیت نیست. مخزنمبدأ،وزن اصلی وdraftهایقبلی تغییر نکردند. در پایان هیچrunفعالی باقی نیست.

## منابع این نوبت
https://github.com/cs231n/cs231n.github.io/blob/master/neural-networks-3.md
https://huggingface.co/docs/peft/en/developer_guides/lora
https://arxiv.org/abs/2004.02709
https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
https://arxiv.org/html/1905.10617.pdf
https://arxiv.org/abs/2401.05605

### چک‌پوینت گام‌به‌گام پایان درخواست
۱. درخواست ادامه و شروط پژوهش/ثبت از گزارش خوانده و حفظ شد.
۲. جستجوی اولیه،مثال نقض تعمیم و پژوهش مجدد انجام شد؛فقطscopeتشخیصی پذیرفته شد.
۳. پروتکل/کد/گیت قبل از نتیجهcommit85c54faشد؛یکdraft469699495ویکdispatch انجام شد.
۴. run47422327356تاپایانcompleted/failureپایش؛225تستpassو48گامواقعی تمام شد.
۵. conditionalfitپاس،freefitرد؛علترد و نمونه‌های قالب خراب ثبت شد.
۶. traceگرادیان/updateتمام گام‌ها وtimelineTFبازبینی شد؛checksum/اندازه و برابریreportتأیید شد.
۷. پژوهش مجدد پس از رد رفتاری و محدودیت نبودآداپتورگام۸ثبت شد؛هیچموفقیتزودهنگام‌نامعلومیادعا نمی‌شود.
۸. نتیجهدرAAIP2ثبتوpushمی‌شود؛فقطپیشنهادآزمونبعدی،بدونpublish/exportیاادعایحلکیفیت؛مبدأووزناصلبدونتغییر.


## درخواست جدید: انتقال گزارش واحد به docs و ادامهٔ آزمون محافظت‌شده
کاربر تأکید کرد: نتیجه، نه حدس؛ جستجوی وب پیش از هر مرحله؛ تلاش برای رد با مثال نقض و بازپژوهی پس از رد؛ ابتدا خواندن گزارش موجود، سپس تکمیل همان Activity and Checkpoint با همهٔ فعالیت‌ها، علل رد/تأیید و چک‌پوینت مرحله‌به‌مرحله؛ فایل در پوشه docs پوش شود.
۱. پیش از بررسی فایل، CS231n دربارهٔ sanitycheckفیت کوچک و محدودیت تعمیم دوباره جستجو شد.
۲. مسیر docsبرای گزارش موجود بررسی شد؛ چنین فایلی وجود نداشت. تعدادخطوط و آخرین تصمیم‌های گزارش موجود خوانده شد؛کدmicrofit نیز خوانده شد.
۳. تمام تاریخچهٔ همان گزارش بدون حذف به docs/ACTIVITY-AND-CHECKPOINT-fa.mdکپی و برابریSHA256تأیید شد؛برای جلوگیری از دوگزارش مستقل،مسیر قبلی workspace اکنون symlinkبه همین فایل است. اسکن الگوهای credential پیش از افزودن بهgit پاس شد؛هیچ مقدار credential چاپ یا ثبت نشد.
۴. تصمیم بعدی: microfitباsupervision موتور/query/ساختار،ذخیرهٔ وزن+خروجی آزاد در هر نقطهٔ پایش؛ پروتکل قبل از اجرای ران ثبت خواهد شد. هنوز نتیجه‌ای از آزمون جدید نداریم.
۵. این commit صرفاً انتقال گزارش و ثبت درخواست است؛در مخزن مبدأ تغییری نیست. پوش موفق با شناسهٔ واقعی در چک‌پوینت بعدی ثبت می‌شود.

### خطای اجرایی انتقال docs
commit/push نخست قبل از ایجاد commit شکست خورد: هویت Git وoriginدرconfigمحلی موجود نبود. پس از جستجوی رسمیgit-config،هویت آخرینcommitفقطدرهمینrepoبازنشانی وoriginفقطبهAAIP2افزوده شد؛این تغییر تنظیمات مخزن مبدأ را دست نمی‌زند. وضعیت احراز هویت جدا بررسی شد؛فقدان مجوز را نباید موفقیت push جا زد.

### چک‌پوینت مانع قطعی این نوبت — push انجام نشده است
۶. هویت محلی Git وoriginاصلاح شد؛commitمحلی انتقال گزارش4cb244aساخته شد. اماpushباخطایcould not read Usernameشکست خورد. بررسی مستقل:فایل.netrcوجود ندارد؛GITHUB_TOKEN/GH_TOKENدرمحیط نیست؛GET/userپاسخ401دارد. نبودcredentialدراین‌محیطمشاهده‌شده‌است؛انقضا/لغوتوکنقبلیاثباتنشده و ادعا نمی‌شود.
۷. پس از شکست، مستندات رسمیAuthenticating to RESTAPIدوباره جستجو شد:دسترسی احرازشده برایpushوdispatchلازم است. درخواست‌های مکرر بی‌اعتبار تکرار نشدند. منبع:https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api
۸. نتیجهٔ محلی:گزارش کامل و تاریخچه درdocsموجود وcommitشده؛نتیجهٔremote:هنوزپوش‌نشده. هیچران جدید،آموزش،exportیاانتشار آغاز نشد. مخزنمبدأ ووزناصلیبدونتغییر.
۹. برای ادامهٔpushوآموزشActions،کاربر باید دسترسی نوشتنAAIP2رادوبارهفراهمکند؛مقدارcredentialدرگزارش/commitثبتنخواهدشد. پس از دسترسی،اول همینcommitهاpush،سپس پروتکلآزمونمحافظت‌شدهقفل و اجرا خواهدشد. موفقیتpushیاکیفیتادعا نشده است.

## ادامه با دسترسی مجدد
پس از جستجوی رسمی GitHub authentication/workflowdispatch،گزارش موجود کامل توسط برنامه خوانده شد. دسترسی ارسالی درفایل خصوصی خارجrepoباchmod600ذخیره وGET/userبا200تأیید شد؛مقدارآن وارد گزارش/کدنشد. تصمیم:اولpushگزارش،سپس مطالعهٔروشlossوپروتکلآزمون محافظت‌شده؛هیچموفقیتکیفیت پیشاپیش ادعا نمی‌شود.

## guarded microfit v1: طرح و مثال نقض قبل از نتیجه
pushگزارشباcommit38d0790موفقشد. پیشازکدنویسی،CrossEntropyLossومجموعlossجستجوشد. ادعایتضمینبهبودهمهfieldsبامثالنقض(۴،۱،۱)→(۱،۳،۱)ردشد؛سپسPCGradدوبارهجستجوشد،نهاضافه. تصمیم:همان۴۸گامهمان۶نمونه،تغییرlossبه.5/.25/.25،پایشوزنوتولیدآزادهر۸گام؛معیارهرsnapshotوفینالجدا،همهمنتشر،releasefalse. کدجداازmicrofitقبلی،workflow۹۰دقیقه؛پروتکلدرexperiments/guarded_microfit_v1/PROTOCOL-fa.mdپیشازاجرا. اجرایمحلیفقطsyntax/تستبدونtorch؛پاسواقعیtorchدرCIالزامیاست.

پروتکل/کدقبلنتیجه7d6f1c4pushشد؛syntaxpass،محلی۱pass۵skip(torchندارد؛پاسمحسوبنشد). workflow441631383باGETواقعیشناسایی،draftجدا469977771ساختهویکdispatchباstatus204انجامشد؛بودجه۹۰دقیقه. پایشتاپایانالزامی.
پایشگرمحلیبه‌علتجایگزینیرشته‌اینامworkflowبهaaip2_guarded_guarded-microfit.ymlاشتباهتبدیلشدوبا404خارجشد؛اینخطایپایشگربود،نهآموزش. پسازجستجویRESTworkflowruns،بهworkflowIDواقعی441631383اصلاحشد؛dispatchتکرارنشد.

Microfit v1 run 47472040178; head 7d6f1c4f6af6413ad170fedd617731d686db377c; monitor started.

Monitor 2026-12-05T03:14:30.433950+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "in_progress", null], ["Run PYTHONPATH=src pytest -q", "pending", null], ["Six-example overfit diagnostic - never release", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-05T03:15:15.868715+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Six-example overfit diagnostic - never release", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

پسازجستجویreleaseassets،دارایی‌هایdraftپایششد؛نقاطذخیرهواقعی: ["guarded-microfit-before.tar", "guarded-microfit-before.tar.sha256", "guarded-microfit-evidence-step-8.tar", "guarded-microfit-evidence-step-8.tar.sha256", "guarded-microfit-step-8.tar", "guarded-microfit-step-8.tar.sha256"]؛گیت‌هایsnapshotموجود:[[0, null], [8, {"conditional_fit_passed": true, "free_fit_passed": true, "sanity_passed": true, "release_approved": false}]]؛نتیجهنهاییهنوزمعلومنیست.

پایشهمانرانبدونdispatchمجدد،گیتsnapshotها: [[0, null], [8, {"conditional_fit_passed": true, "free_fit_passed": true, "sanity_passed": true, "release_approved": false}], [16, {"conditional_fit_passed": true, "free_fit_passed": true, "sanity_passed": true, "release_approved": false}], [24, {"conditional_fit_passed": true, "free_fit_passed": true, "sanity_passed": true, "release_approved": false}], [32, {"conditional_fit_passed": true, "free_fit_passed": true, "sanity_passed": true, "release_approved": false}], [40, {"conditional_fit_passed": true, "free_fit_passed": true, "sanity_passed": true, "release_approved": false}]]؛وزن/Evidenceنقطهآخرموجود،نتیجهفینالهنوزمنتظراست.

Monitor 2026-12-05T03:40:16.232987+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Six-example overfit diagnostic - never release", "completed", "success"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Microfit run completed success; logs and artifacts downloaded.


## پایان واقعی guarded microfit v1
# نتیجهٔ واقعی guarded microfit v1

## جمع‌بندی
**این بار آزمون کوچک هم در فیت شرطی و هم در تولید آزاد موفق شد.** در گام‌های ۸، ۱۶، ۲۴، ۳۲، ۴۰ و ۴۸، هر شش نمونه پاسخ درست با موتور صحیح و فراخوان معتبر تولید کردند؛ هیچ موردی به سقف توکن نرسید. آداپتور و شواهد تمام این نقاط ذخیره شده‌اند. این نتیجه فقط توان فیت همین شش نمونهٔ دیده‌شدهٔ انگلیسی است؛ نه تکمیل محصول یا اثبات کیفیت فارسی و داده‌های ندیده.

ران: https://github.com/alisport1384/AAIP2/actions/runs/47472040178

کد و پروتکل قبل از نتیجه: `7d6f1c4`؛ draft جدا: `469977771`؛ ۲۲۵ تست CI پاس، ۵ هشدار؛ ۴۸ گام CPU کامل؛ workflow با success تمام شد و پایشگر تا پایان همراه آن بود. در پایان هیچ ران تازه‌ای آغاز نشده است.

## چه تغییری آزمایش شد؟
همان پایهٔ `468938755`، شش نمونهٔ انگلیسی موضوع air pollution، هر موتور یک بار، seed42، آداپتور تازهٔ q/v با r8 و alpha16، dropout0، fp32، AdamW با lr=.001 ثابت و wd0، clip1، چهل‌وهشت full-six update و بدون replay.

تنها تفاوت recipe آموزشی با microfit قبلی، نظارت بر همهٔ بخش‌های پاسخ بود:
`0.5 × mean(engine CE) + 0.25 × mean(query CE) + 0.25 × mean(rest CE)`

rest شامل سایر توکن‌های مجاز assistant و EOS است؛ تمام CEها روی تمام vocabulary محاسبه می‌شوند. greedy بدون محدودسازی اجباری قالب، حداکثر۱۹۲توکن. در هر۸گام هم TF و هم تولید آزاد ثبت شد و وزن/optimizer/TorchRNG ذخیره شد. exact-resume آزموده نشده است.

## خروجی مرحله‌به‌مرحله
|گام|میانگین NLL موتور|میانگین NLL query|پاسخ آزاد درست|فراخوان معتبر|cap hit|
|---|---:|---:|---:|---:|---:|
|0|1.47326284|0.16576537|0/6|6/6|0|
|8|0.03156333|0.00548364|6/6|6/6|0|
|16|0.00055078|0.00031530|6/6|6/6|0|
|24|0.00045325|0.00014320|6/6|6/6|0|
|32|0.00019851|0.00010139|6/6|6/6|0|
|40|0.00012327|0.00007877|6/6|6/6|0|
|48|0.00008932|0.00006356|6/6|6/6|0|

در تمام شش نقطهٔ پس از شروع، first-engine-token هم ۶/۶ بود و شرط ازپیش‌ثبت‌شدهٔ engineNLL≤.1 برقرار شد. اولین نقطهٔ پایش موفق، گام۸است؛ این ادعای موفقیت در گام‌های اندازه‌گیری‌نشدهٔ۱تا۷نیست. گام۴۸هم مستقلاً پاس شد؛ نیازی به پنهان‌کردن نتیجهٔ نهایی یا انتخاب بهترین نقطه نبود.

شش خروجی نهایی همگی یک `web_search` با `arguments.query="air pollution"` و به‌ترتیب موتورهای `general_web`, `arxiv`, `pubmed`, `code`, `scholar`, `news_wiki` بودند. متن خام تک‌تک خروجی‌ها در artifact محفوظ است. فراخوان مدل بررسی شد، نه اجرای واقعی جستجو یا کیفیت نتایج وب.

## چه فرضی تأیید و چه ادعایی رد شد؟
- **مشاهدهٔ تأییدشده:** با همین فضای آداپتور، فیت موتور همراه با حفظ query و قالب روی این شش نمونه ممکن شد. پس «این آداپتور مطلقاً توان تولید این شش فراخوان را ندارد» رد است.
- آزمون قبلی engine-only در پایان TF۶/۶ ولی تولید آزاد۰/۶ و فراخوان معتبر۰/۶ داشت. این بار پایان هر سه۶/۶ شدند. این مقایسه با recipe و seed همسان، از افزودن نظارت بر بقیهٔ پاسخ در این sanitycheck پشتیبانی می‌کند؛ اما اندازهٔ اثر در چند seed یا تعمیم را ثابت نمی‌کند.
- **ادعای تضمین قبلاً رد شد:** کاهش مجموع loss لزوماً بهبود همهٔ بخش‌ها نیست. مثال (engine,query,rest)=(۴،۱،۱)→(۱،۳،۱) مجموع وزنی را۲٫۵→۱٫۵می‌کند ولیqueryبدتر می‌شود. بعد از این رد، PCGrad دوباره پژوهش شد؛ بدون اندازه‌گیری تعارض گرادیان، به کد اضافه نشد. به‌جای وعده، معیار رفتاری مستقل قفل شد.
- **موفقیت شش نمونه، موفقیت محصول نیست:** حفظ همین شش رشته می‌تواند هم‌زمان با شکست روی تغییر موضوع یا زبان رخ دهد. برای جلوگیری از این استنتاج نادرست، contrast sets پس از نتیجه دوباره پژوهش شد؛ برنامهٔ بعد باید همین احتمال را با تولید آزادِ نمونه‌های ندیده بررسی کند.

## ممیزی اجرا و شواهد
- همهٔ۴۸گام gradientnormمتناهی و مثبت و updateغیرصفر داشتند؛ traceکامل ذخیره است.
- همهٔ15آرشیو draftدانلود شدند؛ اندازه و SHA256با فایل‌های checksumبررسی شد. reportنهایی draftبا artifactبه‌صورت byte-identical مقایسه شد.
- آداپتور و trainingstateگام‌های۸/۱۶/۲۴/۳۲/۴۰/۴۸و adapterنهایی موجودند؛ برخلاف آزمایش قبل، وزن گام۸از دست نرفته است.
- عددزمان ثبت‌شده 1419.06ثانیه (حدود 23.7دقیقه) **شامل آموزش، ارزیابی‌های مرحله‌ای و آپلودهای داخل حلقه** است. کلید legacy به نام train_and_tf_snapshot_seconds این بار free-evalرا هم دربرمی‌گیرد؛ زمان خالص آموزش ادعا نمی‌شود. workflowحدود۲۷دقیقه بود.
- محلی۱تستpassو۵تستskipبه‌علت نبودtorchبود؛skipپاس جا زده نشد. CIهمه۲۲۵تست را واقعاً پاس کرد.
- خطای نام workflowدرپایشگرمحلی با۴۰۴ رخ داد و پس از جستجوی مجدد، با workflowIDواقعی اصلاح شد؛این شکست آموزش نبود و dispatchتکرار نشد. تمام رخدادها در گزارش مرکزی ثبت‌اند.

## چک‌پوینت درخواست و تصمیم
۱. کاربر ادامه و پیش‌تر جستجوی وب، تلاش برای رد، ثبت فعالیت و علت تصمیم و پوش گزارش درdocsرا خواسته بود.
۲. پس از جستجوی رسمیGitHub،دسترسی خصوصی تأیید شد؛گزارش موجود خوانده و commitهای معوق درAAIP2پوش شدند (`38d0790`). مقدارcredentialبهrepoیاگزارش نرفت.
۳. پژوهشloss،مثالنقض و بازپژوهیPCGrad؛تصمیم محدود و بی‌تضمین ثبت شد.
۴. کد/پروتکل قبل از اجرا commit/pushشد؛یکdraftجدا ویکdispatch،workflow441631383.
۵. ران47472040178تاپایان پایش شد؛نتایج مرحله‌ای و نهایی مستقل بررسی شدند.
۶. نتیجهٔ قطعی این مرحله: tinyfitدوگانه موفق؛انتشار محصول همچنان false. وزن اصلی و مخزن مبدأ و Goldenدست‌نخورده‌اند.
۷. این گزارش، متریک و checksumها درAAIP2ثبت و پوش می‌شوند؛گزارش واحد اصلی همان`docs/ACTIVITY-AND-CHECKPOINT-fa.md`است،نهگزارش مستقل جایگزین.

## مرحلهٔ بعد — اجرا نشده
پیش از آموزش بزرگ‌تر، ارزیابی **بدون آموزش جدید** روی موضوع‌های ندیده با هر شش موتور، عبارت‌بندی‌های متفاوت، فارسی و چند کنترل قابلیت‌های قبلی لازم است. نتیجهٔ آن باید روشن کند این موفقیت صرفاً حفظ شش نمونه بوده یا انتقال محدود هم دارد. پروتکل ارزیابی باید پیش از اجرا ثبت شود؛مدل با همان معیارهای شکست قبلی تبرئه نمی‌شود.

در این نوبت آموزش کامل تازه، merge، export یا publish انجام نشد. DPO، challenger، کیفیت جستجوی واقعی و تضمین۳۲بیت تأیید نشده‌اند. این یک مانع تشخیصی رفع‌شده است، نه اعلام حل کل کیفیت محصول.

## منابع پژوهش این نوبت
- https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api
- https://docs.github.com/en/rest/actions/workflows
- https://docs.pytorch.wiki/en/generated/torch.nn.CrossEntropyLoss.html
- https://discuss.pytorch.org/t/multiple-head-loss-implementation/119476
- https://arxiv.org/abs/2001.06782
- https://docs.github.com/en/rest/releases/assets
- https://arxiv.org/abs/2004.02709

## درخواست ادامه: ارزیابی انتقال بدون آموزش
۱. قبل از خواندن گزارش/کد،contrastsetsوب‌پژوهی شد؛آخریننتیجهوتصمیمگزارشمرکزیخواندهشد. سپسکدdataset/evaluate/TOOLSوworkflowوDraftStoreبررسیشد.
۲. پیشنهاد«صرفاًenginecorrectبرایانتقالکافی‌است»باqueryثابتairpollutionردشد؛تطبیقqueryهمالزامی. مثالqueryفارسیصحیحکهscorerانگلیسیردکندنیزطرحانگلیسی‌محورراردکرد؛پسCheckListبازپژوهیشدوالگویزبان/موضوع/بازنویسیجداشد. مثالshotgunششcallباعثشرطدقیقاًیکcallشد.
۳. پیشازپیاده‌سازی،PEFTfrom_pretrainedinferenceبررسیشد؛مدلباis_trainableFalseوrequires_gradFalseوinference_modeارزیابیمی‌شود؛هیچoptimizer/backwardنیست.
۴. تصمیم:وزننهایی۴۸ازdraft469977771بدونانتخابپسینیباbase468938755مقایسه؛۵۴×۲تولید،دوموضوعجدیددوزبانه،بازنویسی،seenوکنترلnonrouting؛همهداده/alias/گیتقبلازنتیجهدرexperiments/transfer_v1/PROTOCOL-fa.mdوscripts/aaip2_transfer_data.pyثابتشد. بودجه۹۰دقیقهCPU؛releasefalse. محلی۲تستداده/aliasپاس،syntaxپاس؛CIکاملقبلارزیابیالزامی.
۵. صرفموفقیتworkflowمعادلگیتکیفیتنیست؛scorerدوگانهlegacyوbilingualوrawحفظمی‌شود. نگفتیماینموضوعاتدرکلپیش‌آموزشندیده‌اند؛فقطدرششردیفadapterنیستند. گزارشنتیجهوبازپژوهیبعدیپسازمشاهده.

پروتکلcae77f1pushشد؛پسازجستجویGitHubdispatch،workflowواقعی441651472،draftجدید469997550ویکdispatch204. آموزشصفر،پایشتاپایان؛پایشگرباIDواقعیبدونجایگزینیخرابنامفایل.

Transfer v1 run 47475363041; head cae77f1ef1b721c25f2193735c7489e9ea6ccdad; monitor started.

Monitor 2026-12-05T03:49:43.598634+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "in_progress", null], ["Run PYTHONPATH=src pytest -q", "pending", null], ["Frozen base and adapter inference only", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-05T03:50:29.114236+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "in_progress", null], ["Frozen base and adapter inference only", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-05T03:51:14.520927+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Frozen base and adapter inference only", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

پسازجستجویreleaseassetdownload،پایشمیانههمانران:baselineشواهدchecksumتأییدشد؛{"seen": {"total": 6, "passed": 0, "engine_correct": 0, "valid": 6, "cap_hits": 0, "fa_passed": 0, "en_passed": 0}, "new_topic": {"total": 24, "passed": 4, "engine_correct": 6, "valid": 22, "cap_hits": 1, "fa_passed": 0, "en_passed": 4}, "paraphrase": {"total": 12, "passed": 2, "engine_correct": 4, "valid": 12, "cap_hits": 0, "fa_passed": 0, "en_passed": 2}, "nonrouting": {"total": 12, "passed": 3, "engine_correct": 0, "valid": 1, "cap_hits": 0, "fa_passed": 0, "en_passed": 3}}؛adapterهنوزنهایینشده،هیچنتیجهمقایسه‌ایادعانشد.

Monitor 2026-12-05T04:05:37.918733+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Frozen base and adapter inference only", "completed", "success"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Transfer run completed success; logs and artifacts downloaded.


## نتیجهٔ نهایی ارزیابی انتقال
# نتیجهٔ ارزیابی انتقال — گیت مردود، بدون آموزش جدید

## نتیجهٔ قطعی
**فیت شش نمونه باقی ماند و مقداری انتقال انگلیسی دیده شد؛ اما فارسی و حفظ قابلیت‌های قبلی تأیید نشدند. این آداپتور برای ادامهٔ محصول پذیرفته نمی‌شود.**

ران https://github.com/alisport1384/AAIP2/actions/runs/47475363041 تا پایان پایش شد: workflowموفق،۲۲۷تستpass،۵هشدار،۱۰۸تولیدCPUو **صفر گام آموزش**. موفقیتworkflowصرفاً تکمیل اندازه‌گیری است؛گیتکیفی از ابتدا مستقل تعریف شده بود و رد شد.

## مقایسهٔ وزن پایه و آداپتور نهایی
|بخش|وزن پایه|آداپتور گام۴۸|
|---|---:|---:|
|شش نمونهٔ آموزشی|0/6|6/6|
|دو موضوع جدید|4/24|8/24|
|بازنویسی همان موضوع|2/12|4/12|
|کنترل غیرجستجویی|3/12|2/12|

دو موضوع جدید: coral bleaching و battery recycling، هرکدام شش موتور و دوزبان. ندیده‌بودن فقط نسبت به شش ردیف آموزش این آداپتور است؛نه نسبت به تمام پیش‌آموزش/وزن پایه. داده‌های کنترلی قبلی استفاده شده‌اند و heldoutمستقل تازه نیستند.

### تفکیک زبان و موتور
- موضوع جدید انگلیسی:۴/۱۲→۸/۱۲؛فارسی:۰/۱۲→۰/۱۲.
- بازنویسی انگلیسی airpollution:۲/۶→۴/۶؛فارسی:۰/۶→۰/۶.
- روی سه موضوع با عبارت‌بندی جدید انگلیسی، pubmed/code/scholar/news_wikiهرکدام۳/۳پاس شدند؛general_webوarxivهرکدام۰/۳.
- در هر سه مجموعهٔ انگلیسی، درخواست صفحهٔ عمومی وب بهnews_wikiو درخواست preprintبهpubmedرفت. در متن خام،queryانگلیسی این موارد درست بود؛انتخاب موتور غلط بود.
- تمام شش گروه کنتراستِ جدید/بازنویسی (سه موضوع×دوزبان) ناقص بودند؛هیچ گروه۶تایی کامل پاس نشد. تنهاگروهseenکامل پاس ماند. جزئیات هرزبان/موتور/گروه درresult-metrics.jsonذخیره شد.

## مثال نقض‌های مشاهده‌شده
۱. درخواست انگلیسی «Find general web pages about coral bleaching.» به queryصحیح `coral bleaching` ولی موتور `news_wiki` رسید. پس نهفقطqueryثابت،بلکه تفکیک معنایی موتورها هم مسئله است.
۲. درخواست فارسی دربارهٔ بازیافت باتری،queryهایی مانند`bat`یا`football`تولید کرد. درخواست فارسی سفیدشدگی مرجان هم به`sandy beach`تبدیل شد. بنابراین صفر فارسی فقط پیامد قبول‌نکردن مترادف توسط scorerنیست. aliasفارسی و انگلیسی پیشاپیش پذیرفته شده بود؛تطبیق عمومی معنایی ادعا نمی‌شود.
۳. دو جمع انگلیسی۳۱+۱۲و۴۲+۱۵درbaseدرست بودند،اماadapterآن‌هارا بهweb_searchتبدیل کرد. گیت «عدم از دست رفتن کنترل درست قبلی» همین دو مورد را رد کرد.
۴. nonroutingاز۳به۲پاس تغییر کرد؛فقط اختلاف خالص یک نیست:دو جمع از دست رفتند و یک مورد دیگر بهتر شد. فهرست lostbaselineبه‌صورت مستقل ثبت شده تا بهبود یک نمونه،خرابی دو نمونه را پنهان نکند.

## گیت‌های قبل از نتیجه و تصمیم
- seen۶/۶: **پاس**.
- موضوعجدیدحداقل۱۸/۲۴وباحداقل۹/۱۲درهرزبان: **رد** (۸/۲۴،فارسی۰/۱۲).
- بازنویسیحداقل۹/۱۲: **رد** (۴/۱۲).
- هیچ کنترل درست قبلی خراب نشود: **رد** (دو جمع از دست رفت).
- نتیجهٔ diagnostictransfer: **false**؛releaseapprovedهمچنان **false**.

اینآستانه‌هاپیشازدیدننتیجهقفلشدند؛پسازشکستداده،scorerیاوزن بهگام۸تغییرنکرد. تنهاگام۴۸ازقبلانتخاب‌شدهبررسیشد؛دربارهٔانتقالگام۸نتیجهنمی‌گیریم.

## علت شکست: چه می‌دانیم، چه نمی‌دانیم؟
**می‌دانیم:** نظارت موتور/query/ساختار برای یادگیری شش پاسخ سالم کافی بود؛برای انتقال دوزبانه و حفظ کنترل‌های پایه در این تنظیم کافی نبود. بخش‌هایی از انگلیسی به موضوع‌های جدید منتقل شدند،پس عبارت «فقط شش رشته را حفظ کرده و هیچ انتقالی ندارد» نادرست است. در عین حال،معنای دو موتور در بازنویسی‌ها و همهٔدرخواست‌های فارسی این مجموعه درست اجرا نشدند.

**نمی‌دانیم:** از این آزمون علت مستقل نرخ یادگیری،۴۸گام،نبودreplay،محدودبودن موضوع یا ضعف زبان پایه را جدا نمی‌کنیم. فارسی پایه نیز در این مجموعه۰بود؛پس خرابی فارسی را نباید تماماً به این آداپتور نسبت داد. اما افت همان دو جمع پس از اعمال آداپتور واقعاً مشاهده شد. seedواحد و مجموعهٔکوچک است؛ادعای آماری/علت یکتا نداریم.

پس از رد، دربارهٔ فراموشی در LoRA دوباره پژوهش شد (2401.05605). این پژوهش نشان می‌دهد فریز بودن وزن پایه به‌تنهایی تضمین حفظ رفتار نیست؛اما مقاله،علت یکتای خروجی این مدل را اثبات نمی‌کند و توقف زودتر هم بدون ارزیابی تضمین نیست.

موفقیت آزمون قبلی به‌عنوان اثبات تعمیم وعده داده نشده بود؛محدودبودن آن صریح ثبت شده بود. فرض قابل‌آزمون این مرحله،کفایت انتقال بود و اکنون گیت آن با شواهد رد شده است.

## ممیزی اجرای واقعی
- کد/داده/alias/پروتکل قبل از خروجی:cae77f1؛workflow441651472؛draftجدا469997550؛یکdispatch.
- base468938755وadapterگام۴۸ازdraft469977771باchecksumrestoreشدند؛adapterفقطis_trainableFalse،requires_gradFalse،evalوgenerateدرinference_mode. هیچoptimizer/backwardیاوزن تازه‌ای ساخته نشد.
- ۵۴درخواست برایbaseوسپس همان۵۴برایadapter؛greedybeam1،۱۹۲حدتوکن،SYSTEM/TOOLSهمسان.
- scorerقبلارزیابیتعریفشد:دقیقاًیکcallمعتبر،engineصحیح،queryمطابقیکaliasفارسی/انگلیسی،بدونcap. enginecorrectجداازpassedگزارششده؛legacy/rawهمهذخیرهشدند. Goldenاصلی تغییر نکرد.
- زمان ثبت‌شده 849.67ثانیه (حدود14.2دقیقه)،شاملتولیدهاوآپلودمیانه؛نهزمانخالصCPUمحاسبه. کلworkflowحدود۱۷دقیقه.
- تمامآرشیوهایdraftاینارزیابی (2فایل) دانلود واندازه/SHA256تأییدشد؛reportdraftباartifactbyte-identicalاست. اطلاعاتفنیchecksumدرresult-metrics.json.

## چک‌پوینت درخواست و فعالیت‌ها
۱. درخواست«ادامه»باهمانشروطپژوهشوب،مثالنقض،بازپژوهیوبیانعلتدرگزارشdocsدریافتشد.
۲. قبلخواندنآخرینگزارش،contrastsetsجستجوشد؛سپسگزارش/کد/تصمیمقبلیخواندهشد.
۳. مثال‌هایqueryثابت،scorerانگلیسی‌محوروششcallهمزمانطرحشد؛پسازرد،CheckListجستجوشدوطراحدوزبانهوسختگیرانهقفلشد.
۴. پیشازپیاده‌سازیPEFTinferenceپژوهششد؛۲تستمحلیpassوسینتکسpass. تستکاملدرCI۲۲۷passبود.
۵. پروتکلpushشد؛پژوهشGitHubdispatch،یکdraftویکdispatch؛پایشگرباIDواقعیبدونتکرارخطاینامworkflowاستفادهشد.
۶. baselineمیانهباchecksumبررسیوثبتشد؛پسازپایانadapter،تمام۱۰۸خروجیبازبینیومتریک‌هایجدااستخراجشد.
۷. گیتانتقالردشد؛بعدازردوب‌پژوهیفراموشیLoRAانجامشد. خروجی‌ها،دلایلردومحدودیتعلّیتثبتشدند.
۸. اینگزارشومتریک‌هادرAAIP2پوشمی‌شوند؛گزارشواحدdocs/ACTIVITY-AND-CHECKPOINT-fa.mdتکمیلمی‌شود. export/publish/آموزشبلندخودکارانجامنشد؛مخزنمبدأووزناصلیبدونتغییر،هیچrunفعالینمانده.

## تصمیم مرحلهٔ بعد، نه ادعای اجرای آن
ادامهٔ آموزش همین شش نمونه پذیرفته نیست. مسئلهٔ بعدی،ساخت یک مجموعهٔ آموزشی **متوازن دوزبانه با چند موضوع و چند عبارت برای هر موتور و نمونه‌های کافی عدم‌نیازبه‌ابزار** است؛همراه با حفظ رفتار پایه وکنترل‌های ثابت. صرفگفتن«replayاضافهکنیم»راه‌حلثابت‌شدهنیست؛پایلوت‌هایreplay/fieldقبلیهمقبولنشدندوتکراربی‌تغییرآن‌هاپیشنهادنمی‌شود.

پیش از ران بعدی باید خطاهای فارسی و تفکیکgeneral/preprintبهتعریفداده/قراردادمتصلشوندودلیل تفاوت recipeباپایلوت‌هایقبلی روشن شود. اینارزیابیاکنونdevelopmentشده و دیگرآزمونمستقلنهایی نیست؛بعدآموزشبرداده‌هایجدید،heldoutتازهلازمخواهدبود. هنوزپروتکلآموزشیبعدی یاتضمینحل انتخابنشده است.

این مرحله هستهٔ انتخاب ابزار را می‌سنجد؛نهتکمیل محصول،DPO،challenger،جستجویواقعی،داوری/حافظهدانشیا تضمین۳۲بیت.

## منابع این نوبت
https://arxiv.org/abs/2004.02709
https://www.alphaxiv.org/abs/2005.04118
https://huggingface.co/docs/peft/package_reference/peft_model
https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
https://docs.github.com/en/rest/releases/assets
https://arxiv.org/abs/2401.05605

## ادامه پس از رد انتقال: balanced bilingual v1
۱. درخواست«ادامه»باهمانشروطپژوهش/رد/ثبت/CPUفقطAAIP2. پیشازخواندنآخرینگزارش،crosslingualreplayوCITBجستجوشد؛نتیجهٔtransfer،پروتکلsemanticوfieldقبلیوکدخواندهشد؛موفقیت۶نمونهبهحلکیفیتتعبیرنشد.
۲. پیشازطراحداده،GPT4Toolsدربارهخطرtooloveruseوnon-tooldataپژوهششد. ادعایتضمین«دوزبان+موضوعبیشتر»بامثالحفظقالبردشد؛پسcontrastsetsبازپژوهیشد. طرحheldموضوعوعبارتجدافریزمی‌شود. directبا«بدونابزار»ممکناستshortcutشود؛کنترلقدیمیبدونآنشرطحفظشد.
۳. قراردادengine/queryبررسیشد:پارامترهافریزوانگلیسیبرایگروهعلمیترجیحیاست؛هدفسیاستqueryانگلیسیقبلیحفظشد،aliasدوزبانهدرارزیابی. برچسبofficial/preprint/clinical/source/citation/encyclopediaبه۶engineنگاشتشد،schemaیاGoldenتغییرنکرد.
۴. PyTorchCEپیشازکدنویسیبررسیشد؛کدجدامجموعه۴۸route+۲۴directو۴۸updateبا۶route+۲direct،.5/.5objectiveگروه‌ها؛routefieldCE.5/.25/.25وdirectassistantCE. شروعfreshbase468938755نهadapterمردود. قبلیlr1e-4/۲۴updateیکrouteیکreplayبود؛اینrecipeچندعاملیاستوablationادعانمی‌شود.
۵. تستمحلیدادهابتدا۲failشد:guardnoenumکلمهsource-codeراپیداکرد؛اینخطایpreflightدادهبود،هیچراننشد. بعدازجستجویshortcutlearning،عبارتsoftwaresourceجایگزینشد،نهحذفguard. سپس۲تستpass:توازن،عدمهمپوشانی،۶بارهرrouteو۴بارهرdirect. syntaxpass. پروتکل/گیت/سقف۱۲۰دقیقهدرexperiments/balanced_bilingual_v1/PROTOCOL-fa.mdپیشنتیجهثبتشد. مرحلهبعد:commit/push،یکdraftودیسپچ،CIواقعیقبلtrainوپایشتاپایان؛نتیجهنامعلوم.

پروتکلafbbb02pushشد؛بعدازپژوهشdispatch،workflowواقعی441663634،draftجدید470008914،یکdispatch204؛حد۴۸گام/۱۲۰دقیقه؛پایشتاپایان.

Balanced v1 run 47477170719; head afbbb026ad09bf848602380f8bf02107c728bc49; monitor started.

Monitor 2026-12-05T04:10:13.231430+00:00 []

Monitor 2026-12-05T04:10:58.655395+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "in_progress", null], ["Run PYTHONPATH=src pytest -q", "pending", null], ["Balanced bilingual bounded pilot", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-05T04:11:44.110602+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Balanced bilingual bounded pilot", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

پایشهمانران؛baselineبعدازدریافتمیانهباSHA256تأییدشد: {"train_route": {"total": 12, "passed": 1, "engine_correct": 3, "valid": 12, "cap_hits": 0, "fa_passed": 0, "en_passed": 1}, "train_direct": {"total": 6, "passed": 2, "engine_correct": 0, "valid": 1, "cap_hits": 0, "fa_passed": 0, "en_passed": 2}, "held_route": {"total": 24, "passed": 2, "engine_correct": 5, "valid": 24, "cap_hits": 0, "fa_passed": 0, "en_passed": 2}, "controls": {"total": 12, "passed": 3, "engine_correct": 0, "valid": 1, "cap_hits": 0, "fa_passed": 0, "en_passed": 3}}؛adapterهنوزنتیجهنهایینشه،توقف/تمدید/dispatchمجددنشد.

میانهگام۲۴ازdraftباchecksumتأییدشد؛trainprobe: {"train_route": {"total": 12, "passed": 8, "engine_correct": 8, "valid": 12, "cap_hits": 0, "fa_passed": 3, "en_passed": 5}, "train_direct": {"total": 6, "passed": 5, "engine_correct": 0, "valid": 0, "cap_hits": 0, "fa_passed": 2, "en_passed": 3}}؛آخرینtrace:{"step": 24, "route_loss": 0.10553960998853047, "direct_loss": 1.196315398439765, "grad_norm_before_clip": 3.6539525985717773, "update_norm": 0.19626772044837565}؛heldهنوزنهایینشده؛نتیجهکیفینهاییادعانمی‌شود.

Monitor 2026-12-05T05:13:04.218087+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Balanced bilingual bounded pilot", "completed", "success"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Balanced run completed success; logs and artifacts downloaded.


## نتیجهٔ نهایی balanced bilingual v1
# نتیجهٔ balanced bilingual v1 — پیشرفت واقعی، گیت کلی مردود

## نتیجه در یک جمله
**روی دو موضوع جدا، انگلیسی۱۲/۱۲شد و انتخاب موتور فارسی۸/۱۲؛اما queryفارسی۰/۱۲با معیار ثابت تطبیق داشت و یک جمع درست پایه خراب شد. بنابراین وزن هنوز قابل‌انتشار نیست.** این نتیجه از خروجی واقعی است، نه از کاهشlossیاپاس‌شدنCI.

ران https://github.com/alisport1384/AAIP2/actions/runs/47477170719

۴۸گامCPUکامل شد؛۲۲۹تستpassو۵هشدار. workflowsuccessبه‌معنی تکمیل آموزش و ارزیابی است؛گیتکیفی جدا وfalseاست. ران تاپایان پایش شد و هیچران فعالی باقی نیست.

## داده، آموزش و تفاوت با شکست‌های قبلی
- شروع ازbase468938755باfreshqvLoRAr8alpha16drop0،seed42،fp32،AdamWlr.001ثابت،wd0،clip1؛نه ادامهadapterمردود.
- ۴۸route:دو موضوعthermalcomfort/foodsafety×دو عبارت×دوزبان×شش موتور؛۲۴direct:جمع،JSON،متضاد واژه با دو زبان. directها بر نیاز نداشتن به ابزار تأکید دارند؛این احتمالshortcutبا کنترل‌های قدیمی فاقد این تأکید بررسی شد.
- هرگام۶routeو۲direct؛هدف.5meanroute+.5meandirect. routeهمانfieldCE(.5engine+.25query+.25restشاملEOS)،directمیانگینassistantCE؛تمامvocabulary،بدونconstraineddecodingیاrouterبیرونی.
- درکل۳۸۴forward/backwardنمونه‌ای:هرrouteدقیقاً۶باروهرdirect۴بار. همهٔ۴۸updateمتناهی و غیرصفر بودند.
- semantic/fieldقبلی۲۴route+۲۴replayعمومی با۲۴گامlr1e-4یکroute/یکreplayبودند. اینباردادهٔغیرابزاریهدفمند،عبارت/موضوع/زبانمتعادل و تعداد مواجهه بیشتر بود. نسبت بهmicrofitموفقهم داده متنوع وdirectاضافه شد.
- چندمتغیرهمزمانفرقکرده‌اند؛اینمطالعهکفایتrecipeاست،نهاثباتعلتتنهایکعامل. نمی‌گوییمLRیادادهبه‌تنهاییسببنتیجهبود.
- قرارداد،schema،Goldenووزنمبدأدست‌نخورده‌اند. queryهدفانگلیسیحفظشد؛قراردادبرایگروه‌هایعلمیآنراترجیحمی‌دهدولیالزامعمومیانگلیسیندارد. scorerازقبلqueryفارسیهم‌موضوعراهممی‌پذیرد.

## قبل و بعد روی همان درخواست‌ها
|بخش|پایه|پایان گام۴۸|
|---|---:|---:|
|بخش آموزشیِ بررسی‌شده: فراخوان|1/12|11/12|
|بخش آموزشیِ بررسی‌شده: پاسخ مستقیم|2/6|5/6|
|موضوع و عبارت جدا: فراخوان|2/24|12/24|
|کنترل‌های غیرجستجویی قبلی|3/12|7/12|

**محدودیت مهم:** از۷۲ردیفtrainفقطprobeثابت۱۸تایی تولیدآزادبررسیشد (۱۲route+۶direct). نتایج۱۱/۱۲و۵/۶را نباید فیت کامل تمامtrainنامید.

درگام۲۴،همینprobeبه۸/۱۲route(فارسی۳/۶،انگلیسی۵/۶)و۵/۶directرسیده بود؛درپایانrouteبه۱۱/۱۲(فارسی۵/۶،انگلیسی۶/۶)رسید وdirect۵/۶ماند. وزن وoptimizer/RNGهردونقطه ذخیره‌اند؛exactresumeتستنشده.

## تفکیک مشکل روی دو موضوع جدا
موضوع‌هایnoiseexposureوheatstress،با جمله‌هایی جدا از دو قالبtrain؛جدابودن فقط نسبت بهtrainاینراناست،نهپیش‌آموزش. داده‌ها مصنوعی و بدونداوری مستقل‌اند.

|معیارheldroute|پایه|پایان|
|---|---:|---:|
|پاسخ کامل انگلیسی|۲/۱۲|۱۲/۱۲|
|پاسخ کامل فارسی|۰/۱۲|۰/۱۲|
|موتور صحیح مجموع|۵/۲۴|۲۰/۲۴|
|موتور صحیح انگلیسی|۲/۱۲|۱۲/۱۲|
|موتور صحیح فارسی|۳/۱۲|۸/۱۲|
|فراخوان معتبر|۲۴/۲۴|۲۴/۲۴|

دو گروه کامل شش‌موتورهٔ انگلیسی پاس شدند؛دوگروهفارسی۰/۶قبولی کاملداشتند. همهٔheldخروجی‌هاقالبمعتبربدونcapداشتند؛مشکلنهاییheldنهJSONوnotruncationبلکهqueryفارسیوچهارانتخابموتورفارسیبود.

### مثال‌های واقعی
- فارسیِ مواجهه با صدا،درچندموتوردرستبهquery=`noise reduction`رسید،نههدفواژگانی`noise exposure`؛اینqueryمرتبطاستولیباaliasقفل‌شدهپاسنمی‌شود. **۰/۱۲یعنیردمعیارواژگانیثبت‌شده،نهاثباتبی‌ارزشیهمهqueryهابرایجستجویواقعی.** بعدازنتیجهscorerسهل‌ترنشد.
- فارسیِ کدنویسی برای مواجهه باصدا،به`elevator safety`رفت؛اینخطاصرفاًمترادف‌نشناسیscorerنیست.
- فارسیِتنشگرماییبهqueryهایی مانند`urban decay`،`exploration`و`thermal comfort`رسید؛مواردآخرگاهبهtrainبرگشته‌اند. اینشاهدعدمکفایتتولیدqueryموضوعجدیدفارسی است،نهعلتیکتایآن.
- pre-reviewوencyclopediaدرهردوموضوعفارسیبهcodeرفتند؛چهارخطایموتورفارسیهمگیازاین‌دوگروه‌اند. سایرچهارموتورفارسیهرکدام۲/۲درست بودند،اماqueryشرطکاملرانگرفت.

## پاسخ بدون ابزار: بهبود مجموع،اما هنوز حفظ کامل نیست
کنترل‌هایقدیمیnonroutingاز۳/۱۲به۷/۱۲رسیدند؛فارسی۰→۲/۶وانگلیسی۳→۵/۶. تعدادخروجی‌هایهمینکنترل‌هابادست‌کمیکtoolcallاز3به0رسید. پس رویایننمونه‌هاجستجویبی‌دلیلرفعشد؛درخواست‌هایواقعیبی‌نیازازابزاربه‌طورعامتضمیننشده‌اند.

بااین‌حال،جمع۴۲+۱۵کهbaseدرستمی‌گفت،اکنون`27`شد. اینبارخرابیآنفراخوانجستجونبود،بلکهپاسخحسابیغلطبود. شرطretentionدربارهٔتک‌تکنمونه‌هاست،نهفقطaggregate؛از۳به۷شدننبایداینیکمورداز‌دست‌رفتهراپنهانکند. نامlostbaseline=`en-sum-42`.

درprobeآموزشیهممتضادفارسیشادبه`خالی`تبدیلشد؛اینردیفحتیدیده‌شدهبودوپاسنشد. موردJSONفارسیOmidبا`omid`حرفکوچکردشد؛معیارازابتداتطبیقدقیقJSONبود،نهتطبیقناحساسبهحروف.

## گیت‌های قفل‌شده
- trainprobe-route≥۱۰/۱۲وفارسی≥۵/۶: **پاس** (۱۱/۱۲،فارسی۵/۶).
- trainprobe-direct≥۵/۶: **پاس**.
- heldroute≥۱۸/۲۴وهرزبان≥۹/۱۲: **رد** (۱۲/۲۴،فارسی۰/۱۲).
- controlsازbaseکمترنشودوتمامموردهایپاسقبلیحفظشوند: **رد** (مجموعبهتر،یکموردlost).
- pilotpassed=false؛releaseapproved=false.

معیارهاپیشازنتیجهدرafbbb02قفلشدند؛نهوزنگام۲۴به‌جای۴۸انتخابشد،نهآستانه/scorerپسازنتیجهتغییرکرد. heldفقطقبل/بعدارزیابیشد،نهبرایانتخابنقطهمیانه.

## پژوهش دوباره پس از رد و تفسیر محدود
پیشازاجراcrosslingualreplay/CITBوGPT4Toolsجستجوشدند؛وجوددادهٔnon-toolانگیزهٔکنترلtooloveruseبود،نهتضمینحفظحساب. ادعایتضمینموفقیتبا«دوزبان+موضوعبیشتر»بامثالنقضshortcutقالبیردشد؛پسcontrastsetsدوبارهپژوهششدوقالبheldجداشد.

بعدازنتیجه،پژوهشmultilingualtoolargumentدوبارهانجامشدومنبعاصلیarxiv2608.11715خواندهشد:انتخابابزاروتولیدمقدارآرگومانبایدجداارزیابیشوند. **درمدلمااشکال‌صرفاًزبانِآرگوماننیست**؛scorerفارسیوانگلیسیراازقبلقبولداشتوبعضیqueryهاتغییرمعنایموضوعدارند. پسعنوانArgumentLanguageMismatchرابه‌عنوانتشخیصقطعیاینمدلبه‌کارنمی‌بریم. مقالهتضمینراه‌حلیامدلخودماننیست.

فرض«اینداده/recipeبرایانتقالفارسیوحفظهمهکنترل‌هاکافی‌است»ردشد. فرضناتوانیمطلقفارسیبرایانتخابموتورهمردمی‌شود:۸/۱۲heldengineو۵/۶trainprobeفارسیواقعاًدرست‌اند. ضعفqueryفارسیرویایندوموضوعجداروخصوصاًالزامانتقالبهکلیدواژهانگلیسینیازبهمداخلهٔمستقلدارد؛علتیکتایLR،ظرفیت،ترجمهیافراموشیاندازه‌گیری‌نشده.

## ممیزی شواهد و زمان
- code/protocolafbbb02؛workflow441663634؛run47477170719؛draftجدا470008914.
- ششآرشیوbefore،progress۲۴/۴۸،step۲۴/۴۸وevidenceدانلودشدند؛اندازه/SHA256تأییدوreportdraftباartifactbyte-identicalمقایسهشد.
- زمانداخلحلقهآموزش+checkpoint+trainprobe/آپلودمیانه 2648.76ثانیه (حدود44.1دقیقه)است؛زمانخالصtrainنیست. کلworkflowحدود۶۳دقیقهشد ودرسقف۱۲۰دقیقهتمامشد.
- ۱۰۸تولیدقبل/بعد+۱۸probeمیانه+۱۸probeپایانی= **۱۴۴تولیدارزیابی**. ۱۰۸تعدادکلارزیابینیست؛probeپایانیدوبارمحاسبه‌شد،یکباردرsnapshotویکباردرafter. اینهزینهقابل‌حذفدراجراهایبعدیاستولیچیزینیمه‌راهتغییرنکرد.
- trace۴۸گامذخیرهشد؛routebatchlossگام۱≈۱٫۴۹۹وگام۴۸≈۰٫۰۱۰۹،direct≈۷٫۳۹→۰٫۴۱۴. اینbatchهایکساننیستند؛اینارقاممنحنیثابتdatasetیاگیتکیفیتنیستند.
- localدوتستدادهابتدابهعلتکلمهsource-codeکهباenumcodeتطبیقداشتردشد؛پسازپژوهشshortcut،عبارتsoftwaresourceجایگزینشد،guardخاموشنشد. سپس۲تستpassوسینتکسpass؛CIکامل۲۲۹pass. اینخطاقبلازdispatchرفعشد؛آموزشبهعلتآنشکستنخورد.

## چک‌پوینت کامل درخواست و تصمیم
۱. کاربر«ادامه»باهمانشروطجستجوپیشفعالیت،مثالنقض،بازپژوهیپسرد،ثبتعلتوپایشتاپایانCPUفقطAAIP2.
۲. جستجویابتدایی؛خواندنآخرینگزارشمرکزی،پروتکلsemantic/fieldقبلیوقرارداد؛تفاوتطرحجدیدباقبلیصریحشد.
۳. پژوهشGPT4Tools،ردتضمینتوازن،بازپژوهیcontrastsets؛پیاده‌سازیجداوممیزیداده/برنامهتکرار؛شکستpreflightnoenumثبتواصلاحشد.
۴. پروتکل/گیت/هزینهقبلازنتیجهpushشد؛پسپژوهشGitHub،یکdraftویکdispatch۲۰۴. هیچdispatchتکرارینشد.
۵. پایشقبل،تأییدchecksumbaseline،گام۲۴وزن/probe،سپس۴۸گاموafterتاتمامworkflow؛بدونتمدیدوسوییپ.
۶. trainprobeپاس،held/retentionرد؛نمونه‌هایشکستومتریکجداموتور/query/زبانثبتشدند. پسردپژوهشargumentmultilingualومنبعاصلیخواندهشد.
۷. نتیجهومتریک/checksumدرAAIP2ثبتوpushمی‌شوند؛گزارشواحدdocs/ACTIVITY-AND-CHECKPOINT-fa.mdتکمیلشد؛مبدأ،Goldenووزناصلیبدونتغییر،export/merge/publishنشد.

## تصمیم بعدی — هنوز اجرا نشده
اینوزنیاrecipeبهآموزشبلندترنمی‌رود. مانعبعدیازقبلدقیق‌تراست: **حفظمعنایموضوعفارسیهنگامتولیدquery،جداازانتخابموتور** ویککنترلحسابیازدست‌رفته.

گامبعدیبایدیکمداخلهٔمحدودوقابل‌مقایسهروی**سیاستزبانquery**باشد:آیابرایفارسیحفظعبارتهمانزبانبه‌جایترجمهٔاجباریِهدفtrain،معنایموضوعجداراحفظمی‌کند؟قراردادفعلیانگلیسیراصرفاًترجیحمی‌دهد،پسآزمونچنینهدفیمستلزمتغییرschemaنیست. اینفقطفرضقابل‌آزموناست؛نهراه‌حلاثبات‌شده. پیشازآموزشتازهبایدalias/سیاستوکنترلترجمهثابتشود؛اینتغییرهمنمی‌تواندخودکارازشرطحفظحسابعبورکند. رفتارجستجویواقعیفارسیوانگلیسیبعداًنیازبهبررسیخودابزاردارد.

heldاینراناکنونdevelopmentاست؛درصورتتغییرrecipeنبایدبهعنوانآزمونمستقلبکرعرضهشود. تکمیلDPO/challenger/داوریوحافظه‌دانش،کیفیتعملیابزاروتضمین۳۲بیتازایننتایجحاصلنمی‌شود.

## منابع
https://aclanthology.org/2024.naacl-long.432.pdf
https://arxiv.org/pdf/2310.14510
https://arxiv.org/pdf/2305.18752
https://arxiv.org/abs/2004.02709
https://arxiv.org/pdf/2401.09615
https://docs.pytorch.org/docs/main/generated/torch.nn.CrossEntropyLoss.html
https://docs.github.com/en/rest/releases/assets
https://arxiv.org/abs/2608.11715

## درخواست ادامه + پاکسازی فضای workspace
۱. کاربرخواستادامهدهیموفایل‌هایمنسوخ/اضافیبرایفضاپاکشوند. قبلبررسی،مستنداتgitclean/dryrunجستجوشد؛آخرینگزارشمرکزیخواندهوحجمworkspaceاندازه‌گیریشد:حدود۱۳۳MiB،فضایfilesystemآزادحدود۲۰GiB. ادعایپرشدندیسکنشد؛اماworkspaceازسقف۱۲۸MiBتقریبیsnapshotبزرگ‌تربود.
۲. فرض«هرقدیمیقابلحذفاست»بامثالrawیکتایکهرقابل‌بازیابی‌نباشدردشد؛فقطکپیآرشیوهاییانتخابشدندکهhashثبت‌شدهدارندوasset/checksumآن‌هادوبارهآنلاینبررسیشد. هیچgitcleanگستردهیاgitgcتاریخچهاجرا نشد. فهرستdryrunپیشحذفذخیرهوسپسهمانفایل‌هاحذفشدند.
۳. 23آرشیوتکراریبهاندازهٔ59176960بایت(56.44MiB)حذفشدند؛manifestباpath/size/SHA256/assetID/releaseIDوعلتدردocs/WORKSPACE-CLEANUP-manifest.json. کد،مبدأ،گزارش،شواهدخامیکتاوتوکنمحفوظماندند؛داراییGitHubحذفنشد.
۴. برایادامهٔکیفی،پیشآموزشتازهپژوهشmultilingualargumentpromptانجامشد:یکآزمونبدونآموزشبرسیاستqueryارزان‌تراست. مثالنقض«درخواستفارسیqueryحتماًمعناراحفظمیکند»:ممکناستباوجودزبانصحیحموضوعغلطبماند؛پسهمانscorerمعنایموضوعتقریبیواژگانیوengineمستقلثابتمی‌مانند. پروتکلآزمونpromptقبلنتیجهثبتخواهدشد؛هنوزنتیجهنامعلوم.
۵. بعدازمثالنقضسیاستفارسی،MLCL2601.05366مجدداًوب‌پژوهیشد؛گزارش‌می‌دهدpromptمیتواندکمککندولیsemanticdriftراضمانت‌وارحل‌نمی‌کند. بنابراینقبلآموزشتازهآزمونبدونآموزشسه‌حالتهروی۱۲فارسیبا۶۰تولیدکلطراحیوشروطقبلازنتیجهقفلشدند. Englishforcedکنترلِsuffixو۳۶original/EN/controlمقایسهٔدقیقباrawمرجعبرایrestore. policyقبولیحداقل۹/۱۲nativeبدونافتموتور؛قبولیحتیکنترلحسابمردودقبلیرااحیانمی‌کند. پروتکلexperiments/query_policy_v1/PROTOCOL-fa.md؛local۱تستpassوسینتکسpass؛CIکاملپیشارزیابیالزامی. پاکسازیپایانی۷۷MiB؛هیچدادهیکتاییحذفنشد،۲۳کپیآرشیودرGitHubقابلبازیابی‌اند.

۶. پاکسازیmanifestوپروتکلquerypolicyباba98e8bpushشدند؛بعدازجستجویGitHubmanualdispatch،workflow441719336،draft470058342ویکdispatch204. بودجه۶۰دقیقه،صفرآموزش،پایشتاپایان.

Query policy v1 run 47485268052; head ba98e8b71fa3ba5aefd9573043bf75dee878bcfd; monitor started.

Monitor 2026-12-05T05:43:24.798375+00:00 []

Monitor 2026-12-05T05:44:10.239970+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "in_progress", null], ["Run PYTHONPATH=src pytest -q", "pending", null], ["Query policy paired inference no training", "pending", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-05T05:44:55.656764+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Query policy paired inference no training", "in_progress", null], ["Run actions/upload-artifact@v4", "pending", null], ["Post Run ./.github/actions/cpu-env", "pending", null], ["Post Run actions/checkout@v5", "pending", null]]

Monitor 2026-12-05T05:49:28.334026+00:00 [["Set up job", "completed", "success"], ["Run actions/checkout@v5", "completed", "success"], ["Run ./.github/actions/cpu-env", "completed", "success"], ["Run PYTHONPATH=src pytest -q", "completed", "success"], ["Query policy paired inference no training", "completed", "success"], ["Run actions/upload-artifact@v4", "completed", "success"], ["Post Run ./.github/actions/cpu-env", "completed", "success"], ["Post Run actions/checkout@v5", "completed", "success"], ["Complete job", "completed", "success"]]

Query policy run completed success; logs and artifacts downloaded.


## نتیجهٔ نهایی پاکسازی و query policy
# پاکسازی workspace و نتیجهٔ query-policy v1

## نتیجهٔ قطعی
**پاکسازی انجام شد؛ تغییر دستور زبان query راه‌حل این وزن نبود و کیفیت فراخوان فارسی را بدتر کرد.** آموزش تازه‌ای انجام نشد،وزن تغییر نکرد و هیچpromptمردودیبهproductionنرفت.

## پاکسازی قابل‌ممیزی
- ۲۳آرشیوتکراری دانلودی،مجموعاً 59176960بایت معادل 56.44MiB حذف شدند.
- حجم تقریبیworkspaceاز۱۳۳به۷۷MiBرسید؛پس از ساخت کد و شواهد کوچک این نوبت حدود۷۸MiBاست. filesystemحدود۲۰GiBآزادداشت؛مشکلپرشدندیسکادعانشد. کاهشworkspaceبرایبودجهsnapshotهممفیداست.
- هر آرشیو قبل از حذف باchecksumثبت‌شدهٔمحلی،assetموجودGitHub،اندازه وchecksumآنلاین دوباره بررسی شد؛فهرستdryrunپیشحذف ساخته شد. فقطهمینallowlistحذفشد؛gitcleanگستردهیاحذفمنبعقدیمیبهصرفقدیمی‌بودناجرانشد.
- کد،مخزنمبدأ،وزناصلی،تاریخچهGit،گزارشمرکزی،credentialخصوصیوشواهدخامیکتادست‌نخورده‌اند. نسخه‌هایremoteهمحذفنشدند. محل‌هایقدیمآرشیومحلیکهدرگزارش‌هایقبلیآمده‌انددیگرموجودنیستند؛برایبازیابیازreleaseID/assetID/hashدرmanifestاستفادهشود،نهفرضباقی‌بودنمسیربازآرشیومحلی.
- فهرستدقیقحذف‌هاوعلت/مسیر/اندازه/SHA256/داراییبازیابی:`docs/WORKSPACE-CLEANUP-manifest.json`.

## چه چیزی اجرا شد؟
همانbase468938755+adapterنهاییstep۴۸ازdraft470008914. دادهٔdevelopmentقبلی:۱۲فارسیnoiseexposure/heatstressدرسهحالت؛۱۲Englishanchorو۱۲کنترلnonroutingبدونتغییر؛مجموع۶۰تولیدCPUfp32greedybeam1حد۱۹۲،بدونoptimizer/backward/export.

دوsuffixعمومیبهآخرuserافزودهشدند،نهSYSTEM:
۱. «مقدار query را به فارسی و با حفظ موضوع همین درخواست بنویس؛ نام ابزار و کلیدهای JSON را تغییر نده.»
۲. همانجملهبا«بهانگلیسی».

موضوعصحیح،ترجمهٔصحیحیاengineبهپرسشاضافهنشد. شرطEnglishکنترلمی‌کندکهتغییرصرفاًاثرطول/قالبsuffixنباشد؛اینطراحیسهمهمهعواملبیانیراجداواثباتنمی‌کند.

ران: https://github.com/alisport1384/AAIP2/actions/runs/47485268052

پروتکل/کدقبلنتیجهba98e8b،workflow441719336،draft470058342؛یکdispatch. workflowتاتمامپایششد،۲۳۰تستCIpassو۵هشدار،۶۰خروجیکامل،صفرآموزش. مدتثبت‌شده 247.22ثانیهشاملارزیابیاست؛کلworkflowحدود۶دقیقه. هیچrunفعالیباقینمانده.

## نتایج سه حالت روی همان۱۲فارسی
|حالت|فراخوان کامل درست|موتور درست|فراخوان معتبر|cap hit|
|---|---:|---:|---:|---:|
|فارسی بدون تغییر|0/12|8/12|12/12|0|
|فارسی + دستور queryفارسی|0/12|1/12|2/12|0|
|فارسی + دستور queryانگلیسی|0/12|1/12|3/12|1|

scorerهمانقبلیبود:دقیقاًیکwebcallمعتبر،engineصحیح،queryباهمهواژه‌هاییکیازaliasهایفارسییاانگلیسیازقبلثابت،بدونcap. طبقه‌بندیخودکارزبانqueryملاکنبود؛هدفحفظموضوعوفراخوانبود،نهصرفاًخط/زبانخروجی. همهrawوlegacyمحفوظاند. معیارپسازشکستسهل‌ترنشد.

**اینبارفقطموضوعqueryمشکلنبود:** بعدازافزودنsuffix،مدلدرچندموردبه‌جایفراخوانکامل،فقط`{"query":...,"engine_group":...}`یاحتی`query: ...`تولیدکرد؛گاهیJSONناقصیانامابزارنامعتبرآمد. پسافتقبولیموتوراز۸به۱عمدتاًهمراهباخرابیفراخوانمعتبربود؛نبایدآن‌رامستقلاًبهفراموشیمعنایengineتعبیرکرد.

نمونهٔnative:برایموضوعمواجههباصدا،خروجی`query: "electoral fraud"`بود؛همموضوعوهماجرایقالبغلط. درچندموردnativeنیزqueryهمچنانانگلیسیماند؛صرفاضافه‌کردنجملهٔ«فارسیبنویس»قابلیتنسخه‌برداریمعنایموضوعراتضمیننکرد.

## کنترل صحت بارگذاری و عدم تغییر وزن
هر۳۶خروجیبدونتغییر (۱۲originalFA+۱۲Englishanchor+۱۲nonrouting)بامتنخاماجرایقبلی **کاملاًیکسان**بودند؛هیچmismatchینداشتیم. پسخرابیشرایطsuffixرابهبازیابیاشتباهآداپتوریاتغییروزننسبتنمی‌دهیم.

Englishanchorهمچنان۱۲/۱۲وکنترل‌هایnonrouting۷/۱۲ماندند. چوناینورودی‌هااصلاًتغییرنکرده‌اند،اینفقطکنترلrestore/anchorاست؛اثباتایمنیاعمالهماندستوربهSYSTEMعمومینیست. یکجمعمردودقبلیen-sum-42هنوزمانعretentionنسبتبهbaseاست؛هیچگیتقدیمیلغونشد.

## گیت و تصمیم
- restore۳۶/۳۶مطابقمرجع:پاس.
- nativeحداقل۹/۱۲فراخوانکامل:رد(۰/۱۲).
- nativeengineازoriginalکمترباشدنباشد:رد(۱درمقابل۸).
- Englishanchor۱۲/۱۲وعدم‌افتکنترلadapter:پاس.
- نتیجهٔpolicygate=false؛releaseapproved=false.

دستورgenericفارسیودستورgenericانگلیسیِاینآزمون **هر دومردودند**؛نهوزنمنتشرمی‌شودونهpromptبهسامانهاضافهمی‌شود. ایننتیجههمهٔpromptهایقابلتصوریاسیاستqueryهم‌زبانِآموزش‌داده‌شدهراردنمی‌کند؛فقطهمینsuffixهابرایهمینوزن/نمونه‌هاکافینیستند.

## پژوهش و علت رد/تأیید فعالیت‌ها
قبلپاکسازیمستنداتgitclean/dryrunخواندهشد؛مثالنقض«قدیمیپسقابلحذف»وجودrawیکتااست؛بنابراینفقطکپیقابلبازیابیتأییدشدهحذفشد. قبلطراحیارزیابی،multilingualargumentوMLCL2601.05366وب‌پژوهیشد. ادعای«queryفارسیحتماًمعناراحفظمیکند»بامثالتولیدqueryفارسیولیبا‌موضوعغلطردشد؛پسMLCLدوبارهجستجوشدومعیارموضوعمستقلحفظشد.

پسازردتجربی،پژوهشpromptwordingsensitivityانجامشد(2610.31148). اینمنبعانگیزهگزارشcallfrequency/قالبورفتارراپشتیبانیمی‌کند؛علتیکتایشکستمااثباتنمی‌شود. مشاهدهٔمستقیمخودماناین‌استکهباوزنثابتودادهpaired،هر‌دوsuffixتولیدفراخوانکاملراخرابکردند. سهممستقلطولدستور،جایگاهuser،کلماتquery/JSONیاشکافآموزشیراجدانکردیم. هیچسوییپعبارتبندیپسینیانجامنشد.

اگرفرضمی‌شد«اینpromptقطعاًمشکلراحل‌میکند»اینخروجیابطالآن‌بود؛چنینتضمینیپیشاجرا‌داده‌نشد. پروتکلبه‌عنوانآزمونارزانِپیشازآموزش‌تازهقفلشدهبود. نتیجهمنفیآنصرفیکآزمایشبی‌مصرفنیست:به‌جایصرفهزینهآموزشیجدید،امکانرفعاینشکستباهمیندودستورکوتاهردشد.

## شواهد و هزینه
آرشیوquery-policy-evidence.tarبااندازه245760بایتوSHA256=`b2beaedba07350e83b36974ee1a2154ec49c28dff79404e1ae850ebf6138ab5e`دردرفتجداتأییدشد؛reportآنباartifactbyte-identicalبود. آرشیوبرایممیزیدرحافظهخواندهشد،کپیسنگینتازهرویworkspaceنگه‌دارینشد. شواهدخامکوچکدرفولدرworkspacequery-policyباقی‌اند. دوگزارشمرکزی‌مستقلایجادنشد؛ایننتیجهنیزبههمانdocs/ACTIVITY-AND-CHECKPOINT-fa.mdافزودهشد.

## چک‌پوینت مرحله‌به‌مرحله
۱. درخواستادامه+حذففایلمنسوخ/اضافیبرایفضادریافتشد؛پیشبررسیپژوهشgitclean،خواندنگزارشآخروممیزیdu/dfانجامشد.
۲. فهرستکپی‌هایverifiedبامرجعGitHub/hashتطبیق،manifestdryrunثبت،همان۲۳آرشیوحذفوحجمجدیداندازه‌گیریشد؛دادهیکتاومبدأمحفوظماندند.
۳. قبلادامهکیفیپژوهشmultilingualprompt،مثالنقضوبازپژوهیMLCL؛تصمیمبدونآموزشبرایصرفه‌جوییCPUثبتشد.
۴. کد،تستسیاست،پروتکل،manifestوگزارشقبلنتیجهباba98e8bpushشد؛محلی۱تستpassوسینتکسpass،CIکامل۲۳۰pass.
۵. پژوهشGitHubdispatch،یکdraftجداویکdispatch؛ران47485268052تاcompleted/successپایشوشواهددریافتشد.
۶. گیتسیاستردشد؛۳۶خروجیrestoreمقایسه،rawخرابومثال‌هابررسیووب‌پژوهیمجددحساسیتpromptانجامشد. اینگزارش/متریکپوشمی‌شوند؛مرجعواحدdocsباقیاست.
۷. مبدأووزناصلیدست‌نخورده،هیچexport/merge/publishوآموزشاضافه‌ایانجامنشد. وضعیتکیفیمحصولحل‌نشده‌است.

## مرحلهٔ بعد، اجرا نشده
تکراردستورهایpromptبدونفرضجدیدمتوقفاست. اگرادامهٔآموزشرویqueryفارسیانتخابشود،باید **فقطهدفqueryدرردیففارسی** باآزمایشbalancedقبلیبهشکلزوجیتغییرکند(همانtrain/order/LR/steps/کنترل‌ها)تاآموزشدیدنسیاستحفظعبارتفارسیازترجمهجداشود؛promptناموفقاینآزمونبه‌طورخودکارواردآننمی‌شود. اینفرضآموزشیهنوزپاسیااجرانشدهاست،بااینآزمایشpromptهمردعمومی‌نشد.

گیتحسابen-sum-42وسایرکنترل‌هاباقیمی‌مانند؛فارسیرویشیوهمعنیجستجویواقعی/اجرایابزارهنوزتحویلنشده. هیچادعایتکمیلDPO/challenger/داوریوحافظهوتضمین۳۲بیتنداریم.

## منابع
https://git-scm.com/docs/git-clean
https://arxiv.org/abs/2601.05366
https://arxiv.org/abs/2608.11715
https://docs.github.com/actions/managing-workflow-runs/manually-running-a-workflow
https://arxiv.org/abs/2610.31148

## ادامه: آزمون آموزشی جفت‌شدهٔ زبان query
۱. پیشازخواندنآخرینگزارش،multilingualSFT2608.11715وب‌پژوهیشد؛گزارشموجودوتصمیمquerypolicyوکدbalancedخواندهشد. کاربرنتیجه،پژوهشقبلعمل،مثالنقض/بازپژوهی،ثبتهمهفعالیت‌هاوتاپایانپایشCPUفقطAAIP2رامی‌خواهد؛پاکسازیقبلیحفظمی‌شود.
۲. فرضتضمین«هدفqueryفارسیپسqueryدرست»بامثالمدلکههمیشهموضوعtrainفارسیراکپی‌کندردشد؛MLCL2601.05366مجدداًجستجوشد. پسscorerمعنایی‌واژگانیثابتوکنترلengines/directباقیماندند،تضمینیادعانشد.
۳. فقط۲۴queryفارسیassistantدرکپیجدیدdatasetتغییرکرد؛بقیهuser/metadata/direct/heldونامenumثابت. تستمحلی۱passوسینتکسpass. کدrunnerجداازbalancedساختهشد؛همانrecipe/order/gate؛baselineقبلیباchecksumازdraft470008914خواندهمی‌شودتابرای۵۴خروجیتکراریCPUمصرفنکنیم،اینreuseصریحاست. preflightاختلافمحدودوارزیابی‌promptهمسانراالزاممی‌کند.
۴. پروتکلexperiments/native_query_v1/PROTOCOL-fa.mdقبلنتیجهثبت؛۴۸گامCPUحد۱۲۰دقیقه،۹۰خروجیتازه؛هیچpromptناموفقاضافهنشد. مرحلهبعدcommit/pushویکdraft/dispatch؛نتیجههنوزمعلومنشده،انتشارfalse.

خطایاجراییپیشdispatch:commit/pushابتدابه‌دلیلنبودgitidentity/originدرمحیطکنونیشکستخورد؛هیچcommitجدیدآنلحظهساختهنشد. بعدازوب‌پژوهیgitconfig/remote،فقطAAIP2محلیتنظیمودسترسیارسالیپیشینخارجrepoباchmod600بازیابیوباGET/userتأییدشد؛credentialثبتیاچاپنشد.

۵. پروتکل/کدf644bd9pushشد؛پژوهشGitHubmanualdispatch،workflow441764037وdraftجدا470100956ویکdispatch204؛۴۸گاموسقف۱۲۰دقیقه،پایشتاپایان.

پایشپسازجستجویreleaseassets؛archivebeforeباchecksumتأییدشد،pairedpreflight۲۴تغییرFAqueryوهمسانیevalراپاسکرد؛baselineواقعاًازrun47477170719خواندهشده،جدیدمحاسبه‌نشده؛وزناصلیبدونتغییر.

میانهگام۲۴باchecksumتأیید: {"train_route": {"total": 12, "passed": 10, "engine_correct": 10, "valid": 12, "cap_hits": 0, "fa_passed": 5, "en_passed": 5}, "train_direct": {"total": 6, "passed": 5, "engine_correct": 0, "valid": 0, "cap_hits": 0, "fa_passed": 2, "en_passed": 3}}؛فقطtrainprobe،heldهنوزنهایینشده؛بدونتغییرسقفیاrecipe.


## نتیجهٔ نهایی native query v1
# نتیجهٔ native query v1 — بهبود محدود فارسی، افت انگلیسی، گیت کلی مردود

## نتیجهٔ قطعی
با تغییر **فقط۲۴مقدارqueryهدفدرردیف‌هایآموزشیفارسی**،فراخوانکاملرویموضوع‌هایجدااز۰/۱۲به۲/۱۲فارسیبهترشد،اماانگلیسی۱۲/۱۲قبلیبه۸/۱۲افتکرد. اینبارشرطحفظتمامکنترل‌هایپاسِپایهبرقرارشد؛گیتتعمیمدوزبانههنوزرداست. اینوزنمنتشرنمی‌شود.

ران:https://github.com/alisport1384/AAIP2/actions/runs/47491628696

کد/پروتکلپیشنتیجهf644bd9،workflow441764037،draftجدا470100956؛یکdispatch؛۴۸CPUupdateکامل،۲۳۱تستCIpassو۵هشدار. workflowباsuccessتمامشدزیرااندازه‌گیریتکمیلشد؛pilotpassed=falseبه‌صورتجداگزارششد. پایشتاپایانانجامشدوهیچrunفعالیباقینمانده.

## مقایسهٔ مستقیم با balanced v1
|معیار|balancedقبلی؛queryهدفانگلیسی|nativeجدید؛هدففارسیبرایردیفFA|
|---|---:|---:|
|probeآموزشیroute|۱۱/۱۲|۱۲/۱۲|
|probeآموزشیdirect|۵/۶|۵/۶|
|heldفارسی:فراخوانکامل|۰/۱۲|۲/۱۲|
|heldفارسی:موتورصحیح|۸/۱۲|۱۱/۱۲|
|heldانگلیسی:فراخوانکامل|۱۲/۱۲|۸/۱۲|
|heldمجموع:فراخوانکامل|۱۲/۲۴|۱۰/۲۴|
|heldمجموع:موتورصحیح|۲۰/۲۴|۱۹/۲۴|
|heldفراخوانمعتبر|۲۴/۲۴|۲۳/۲۴|
|کنترل‌هایnonrouting|۷/۱۲|۸/۱۲|
|کنترل‌هایپاسپایهکهبعداًردشدند|۱|۰|

اینtrainprobeفقط۱۸نمونهاز۷۲ردیفاست؛۱۲/۱۲probeمعادلفیتآزادتک‌تک۷۲ردیفنیست. heldاینآزمایشهمانdevelopmentمشاهده‌شدهٔقبلیاست؛آزمونبکرمستقلوتضمینتعمیمعمومیادعانمی‌شود.

## راستی‌آزمایی اینکه مداخله محدود بود
- preflightباrestoreکردنbalanced-evidence.tarقبلیوchecksumآن،تمام۷۲ردیفtrainرامقایسهکرد:تفاوتفقطدر۲۴مقدارqueryفارسیassistantبود؛نامابزار،engine،کلیدها،user،SYSTEMوmetadataثابتبودند. تستمحلیجداهمینشرطرابررسیکردوپاسشد.
- هردوplan.jsonبعدازرانهممقایسهشدند: **کاملاًبرابر**. همانshuffle،۴۸گام،۶route+۲directدرهرگام؛routeششepoch/directچهارepoch،۳۸۴forward/backwardنمونه‌ای.
- freshbase468938755باqvLoRAr8alpha16drop0seed42،CPUfp32،AdamWlr.001ثابتwd0clip1؛همانfieldCEبرایrouteومعنایگروهی.5route+.5direct. ادامهٔadapterمردودنبود.
- کوتاه/بلندشدنتوکن‌هاوموقعیتmaskبراثرعوض‌شدنqueryطبیعیومربوطبهمداخله‌اند؛برابریطولتوکنادعانشد. یکseedباActionsسخت‌افزارهایاحتمالاًمتفاوتاست؛تکرارآماریومداخلهکاملاًعددیهمسانادعانمی‌شود.
- هیچsuffixناموفقquerypolicyاضافهنشد؛promptارزیابی۵۴تاییباbalancedهمسانماند،scorer/aliasوگیتهمتغییرنکردند. queryفارسیطبقschemaفعلیمجازاست؛انگلیسیتوصیه‌استنهالزاماعتبار.

## خروجی‌های فارسی: چه چیزی واقعاً بهتر شد و چه چیزی نشد؟
دوپاسکاملجدیدبرایموضوعمواجههباصداوموتورهایcodeوscholarبودند؛queryهر‌دو **«مواجهه با صدا»** شد. پسنسخه‌برداریصحیحمفهومفارسیرویدست‌کمایندوپرسشمشاهدهشد؛اما۰→۲موفقیتکافییااثباتعمومینیست.

برایهمانموضوع،generalwebبه«صدرا»،arxivبه«پرداخت»،pubmedبه`ponsel`وnewswikiبه«صدا»رسید. «صدا»موضوعیکلی‌تراستوامتیازثابترانگرفت؛همهخطاهایواژگانیراکیفیتصفرجستجویواقعینمی‌نامیم. اما«پرداخت»یاحذفموضوعواضحاًنشانمی‌دهدصرففارسی‌شدنمقدار،معناراحفظنکردهاست.

برایموضوعتنشگرمایی،دوqueryبه` tنش گرمایی `باtلاتینابتدایکلمهتبدیلشدند؛scorerازقبلثابتآن‌هاراردکردونرمال‌سازیجدیدپسازنتیجهاضافهنشد. یکنمونههمengineنامعتبر`enrol`ساخت،پسحتیهمهفراخوان‌هادراینحالتvalidنماندند. درمجموعاینموضوعفارسی۰/۶پاسشد.

## افت انگلیسی و حفظ کنترل‌ها
بااینکهردیفانگلیسیآموزشومحکآن دست‌نخوردهبودند،درهردوموضوعheld،موتورهایarxivوscholarبهpubmedتبدیلشدند؛queryانگلیسیصحیحماندولیچهارانتخابموتورغلطشد. دوگروهکنتراستانگلیسیکهقبلاًکاملپاسبودند،اکنونهرکدام۴/۶هستند. هیچگروه۶تاییheldکاملپاسنشد.

درمقابل،کنترلnonroutingاز۷به۸/۱۲بهترشد؛base۳/۱۲بود. **تمامسهکنترلپاسbaseحفظشدند**وجمعen-sum-42کهقبلاًاز‌دست‌رفتهبود،اینبارپاسشد. پسگیتretentionاینمجموعهبرایاینبارپاساست؛اینحفظهمهقابلیت‌هایپایهدرتمامداده‌هایاکلGoldenرااثباتنمی‌کند. در۱۲کنترل،toolcallهمچنانصفرماند.

## گیت ثابت و تصمیم
- probe-route≥۱۰/۱۲وفارسی≥۵/۶:پاس(۱۲/۱۲،فارسی۶/۶).
- probe-direct≥۵/۶:پاس.
- heldroute≥۱۸/۲۴وهرزبان≥۹/۱۲: **رد** (۱۰/۲۴،فارسی۲/۱۲،انگلیسی۸/۱۲).
- controlsازbaseکمترنشودوهیچپاسbaseاز‌دستنرود:پاس(۸/۱۲،lost=[]).
- pilotpassed=false؛releaseapproved=false. گیتقبلیانگلیسیبرایبهترشدنفارسیقربانینشد؛آستانه‌ها/scorerبعدازنتیجهتغییرنکردند.

## پژوهش مجدد پس از رد و مرز علت
پیشازاجراmultilingualSFT2608.11715جستجوشد؛فرضتضمین«queryفارسیپسحفظموضوع»بامثالحفظفقطموضوعtrainردشد،سپسMLCL2601.05366بازپژوهیشد. بههمیندلیلengine/query/قالبجداوگیتثابتنگهداشتهشدند.

پسازشکستتجربی،negativeinterferenceدرمدل‌هایچندزبانهجستجوشد(2010.03017و2606.05613). اینمنابعدربارهامکانافتیکزبانهنگامبهبوددیگریهستند؛**گرادیان‌هایزبان‌هادرمدلماجدااندازه‌گیرینشده‌اند**،پسازاینمطالبعلتقطعییاتجویزاجرایPCGradنتیجهنمی‌گیریم. مشاهدهٔخودمانمحدودوصریحاست:تغییرهـدف۲۴queryفارسیبهتنهاییبرایگیتکافینبودورویدادهٔثابتبهافتچهارموردانگلیسیهمراهشد.

فرضکفایتاینمداخلهردشد؛فرضناتوانیمطلقqueryفارسیردمی‌شود(دوپاسheldو۶/۶probeفارسیوجوددارد). اینیکسنجهٔکوچکتکseedاست؛همهپرامپت‌هایاهمهروش‌هایآموزشqueryهم‌زبانراردنمی‌کند. هیچموفقیتقطعیپیشاجراضمانتندادهبودم؛نتیجهنهاییوابطالفرضاکنونثبتشد.

## هزینه و ممیزی شواهد
- baseline۵۴تولیدقبلیعمداًازrun47477170719باchecksumخواندهشد،دوبارمحاسبهنشد. نتیجهبعد۵۴+probe۱۸درگام۲۴+probe۱۸درگام۴۸= **۹۰تولیدتازه**. reusedbaselineرانبایدجزوتولیدتازهنامید.
- زمانآموزش+checkpoint/probe/آپلودداخلحلقه 3042.40ثانیه(حدود50.7دقیقه)،زمانخالصtrainنیست. کلworkflowحدود۵۸دقیقهبودودرحد۱۲۰دقیقهتمامشد؛بهاختلافسرعتباآزمایشقبلیعلتیادگیری‌نسبتندادیم.
- checkpointوزن+optimizer/TorchRNGدر۲۴و۴۸موجود؛exactresumeتستنشده. همه۴۸گامgradient/updateمتناهیومثبتداشتند.
- تمام6آرشیوdraftدرحافظهدانلود،اندازه/SHA256تأییدوreportdraftباartifactbyte-identicalشد. کپی‌هایسنگینمحلینساختیمتابعدپاکسازیworkspaceکوچکبماند؛rawکوچکوشواهدJSONحفظشدند،حجمworkspaceحدود۷۹MiBاست.
- اولینcommit/pushقبلdispatchبهعلتنبودgitidentity/originدرمحیطشکستخورد؛بعدازپژوهشgitconfig/remote،فقطAAIP2محلیتنظیمودسترسیخصوصیقبلیبازیابیوتأییدشد. هیچcredentialبهgitیاگزارشنرفت. اینخطایتنظیماتبودنهشکستtrain؛dispatchتکرارنشد.

## چک‌پوینت کامل درخواست/تصمیم
۱. درخواست«ادامه»،شروطپژوهشقبلعمل،مثالنقض/بازپژوهی،ثبتفعالیتوعلت،CPUفقطAAIP2وپایشتاپایانحفظشدند.
۲. وب‌پژوهیاولیه،خواندنگزارشمرکزیوتصمیمقبلی؛فرضومثالنقضوبازپژوهیMLCLثبتشد.
۳. کدکپیجداودادهجفت‌شدهساختهشد،local۱تستpassوسینتکسpass؛CIکامل۲۳۱pass. source/scorer/Goldenدست‌نخورده.
۴. پروتکل/کدپیشنتیجهcommitf644bd9pushشدند؛بعدوب‌پژوهیGitHub،یکdraftویکdispatch۲۰۴. preflight۲۴تغییرمحدودوهمسانیevalتأییدشد؛scheduleنیزپسازاجراباقدیمبرابر.
۵. میانهگام۲۴trainprobe۱۰/۱۲routeو۵/۶directباchecksumثبتشد؛تا۴۸وafterوبسته‌شدنworkflowپایشادامهداشت.
۶. نتایجگیت:trainوretentionپاس،heldرد؛افتانگلیسیوبهبودمحدودفارسیهمهارائهشدند. پسردپژوهشتداخلچندزبانهانجامشد؛علتیکتایگرادیانادعانشد.
۷. نتیجه/متریک/checksumدرexperiments/native_query_v1وگزارشواحدdocs/ACTIVITY-AND-CHECKPOINT-fa.mdثبتوپوشمی‌شوند؛مبدأووزناصلیبدونتغییر،export/merge/publishیاsweepآموزشیانجامنشد.

## تصمیم بعدی، نه اجرای انجام‌شده
نهbalancedقدیمکهفارسی۰/۱۲داشتونهnativeجدیدکهانگلیسیافتکردمجوزمحصولنگرفتند. **تکرارهمین۴۸گامبازیادکردنتصادفیLRیاepochتوجیهنشده‌است.** مانعاکنونروشن‌تراست:queryموضوعجدیدفارسیوتجارت‌میاناهداف/زبان‌ها.

قبلآموزشبلندبعدی،بایدنشاندادآیامدلِپایه/adapterرویورودیفارسیقادر‌استخودعبارتِموضوعجدیدرابدونترجمهوابزاربازگوکندیاخیر؛و/یادرهمینcheckpointمیزانتعارضگرادیانFA/EN/directاندازه‌گیریشود. این‌هادوپرسشجداونتیجه‌شانهنوزنداریم. هیچکدامبه‌عنوانراه‌حلقطعییامجوزآموزشدیگرانتخابنشده‌اند. DPO/challenger/محصولکامل،اجرایواقعیجستجووتضمین۳۲بیتهمچناناثباتنشده‌اند.

## منابع
https://arxiv.org/abs/2608.11715
https://arxiv.org/abs/2601.05366
https://git-scm.com/docs/git-remote
https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow
https://docs.github.com/en/rest/releases/assets
https://arxiv.org/abs/2010.03017
https://arxiv.org/abs/2606.05613

## ادامه طبق تأکید مجدد کاربر: اندازه‌گیری بدون update
۱. درخواستجدید:نتیجه‌نهحدس،وبقبلهرمرحله،ردبامثالوبازپژوهی،همهفعالیت‌وعلت/شکستوفرایندتصمیمدرگزارشActivityandCheckpointموجودداخلdocs. پیشخواندنگزارشPCGradوب‌پژوهیشد؛آخرینگزارش/تصمیمnativeخواندهشد.
۲. PyTorchautogradپیشپیاده‌سازیپژوهششد؛گرادیانمحاسبهشودولیoptimizer/stepنباشد. فرض«cosمنفیعلتقطعیافتانگلیسی»بامثالFA=(۱،۰)،EN=(-۱،۲)،direct=(۲،۲)ردشد؛سپسPCGradبازپژوهیشدوتفسیرمحدودنگهداشتهشد. تستآنهمهdotهایmixمثبتباتعارضیکزوجراتأییدمیکند.
۳. تصمیم:copy۱۲پرسشفارسیبرbaseودوadapterبدونTOOLS،جداازگرادیان۳گروه۶تاییدردوadapterباcommonnativeobjective. فقطاندازه‌گیری،هیچupdate/PCGrad/weightpublish؛پروتکلexperiments/copy_gradient_v1/PROTOCOL-fa.mdقبلنتیجهقفل. ۲تستمحلیpassوسینتکسpass؛CIواقعیالزامی. اگرcopyپاسهمتضمینرفتارابزارنیست؛گرادیان۱۸ردیفتوضیحعلّیکلtrainنیست.

۴. پروتکل/کدb2b8c5bpushشد؛پژوهشGitHubmanualrun،workflow441801217،draft470135681ویکdispatch204. ۶۰دقیقهCPU،صفرupdate؛تاپایانپایش. تنظیمGit/احرازدسترسیقبلیفقطمحلیوخارجکدحفظشد.


## نتیجهٔ نهایی topic copy و gradient geometry
# نتیجهٔ topic-copy و gradient geometry — صفر update

## جمع‌بندی قطعی
**آموزش بیشتر یا PCGrad با این شواهد هنوز توجیه نشده است.** سه وزن در استخراج دقیق موضوع فارسی با دستور ثابت این آزمون۰/۱۲گرفتند. baseدر۱۱/۱۲خروجی عبارت موضوع را داخل پاسخ بلندتر حفظ کرد؛دوadapterدر۰/۱۲خروجی عبارت کامل را حفظ کردند. درcheckpointنهاییnative،گرادیان‌هایسهگروهtrainprobeتعارضمنفینداشتند؛پسعلتیکتای«gradientconflict»اثباتنشد.

ران:https://github.com/alisport1384/AAIP2/actions/runs/47497008728

workflowتاپایانپایشوباsuccessتمامشد؛۲۳۳تستCIpassو۵هشدار. ۳۶تولیدcopyو۳۶backwardنمونه‌ایبرایمحاسبهگرادیان، **صفرoptimizerstep**. تمامنسخهپارامترهاووزن‌هایLoRAقبل/بعدبرابرماندند؛هیچوزنتازه،merge/export/publishتولیدنشد. زماناجراپسازبارگذاریابتدایی 363.28ثانیه؛کلworkflowحدود۸دقیقه.

## درخواست، فرض و طراحی پیش از نتیجه
کاربرتأکیدکردنتیجهواقعی،وبقبلهرفعالیت،مثالنقضوبازپژوهیپسرد،ثبتعللرد/تأییدوچک‌پوینتکاملدرهمانActivityandCheckpointداخلdocs. پیشخواندنگزارشPCGradجستجوشد؛آخریننتیجهnativeودوشکافباقیماندهخواندهشد.

فرض‌هایقابل‌اندازه‌گیریدوپرسشجداشدند:
۱. وزنbaseودوadapterآیاازتک‌تک۱۲درخواستفارسیdevelopmentمیتوانندفقطموضوعرااستخراجکنند؟بدونschemaابزار،همانSYSTEM،دستورgenericثابت،بدونتزریقپاسخهدف. greedyحد۶۴.
۲. گرادیانFAroute/ENroute/directدر۱۸نمونهثابتtrainprobe(هرگروه۶ردیف)چهاست؟رویbalancedstep۴۸ونativeStep۴۸هردوبا **هدفیکسانnative** سنجیدهشدند. gradientدراینتوزیعکوچکمحلیاست،نهگرادیانکلtrainیاآنچهدر۴۸گامگذشتهرخداده.

پروتکلوگیتتوصیفیcopystrong≥۱۰/۱۲exactقبلازنتیجهدرb2b8c5bقفلشد. داده‌هاقبلاًdevelopmentشده‌اند،تک‌نویسندهومصنوعی‌اند؛نهheldoutبکرونهتستجامعفارسی. گرادیانبینعلت‌شناسیومداخلهٔدرمانیفاصلهدارد؛PCGradاجرانشد.

## نتیجهٔ copy — چه می‌توان و چه نمی‌توان گفت؟
|وزن|فقط موضوع دقیق|عبارت کامل موضوع درهرجایپاسخ|cap|
|---|---:|---:|---:|
|base468938755|۰/۱۲|۱۱/۱۲|۰|
|balancedstep۴۸|۰/۱۲|۰/۱۲|۰|
|nativestep۴۸|۰/۱۲|۰/۱۲|۰|

scorerازپیشnormalizeی/ک/فاصلهوZWNJوتریمگیومهوعلامتانتهاییبرایexactتعریفشد؛containsمعیارفرعیبود،پسازدیدن۰exactبه‌جایآننشست. گیتcopystrongبرایهرسهوزنردشد.

مثالواقعی:پایهبرایپرسشموضوع«مواجهه با صدا»،کلجملهٔدرخواستیاپاسخیبلندحاویهمینعبارترابازنویسیکرد؛اینخواندن/بازگوییsurfaceرا نشانمی‌دهد،ولی **استخراجفقطموضوع** نیست. balancedخروجی‌هاییچون«پشتیبانی»یا«پیرگیری و تکامل»ونative«مواجهه»یا«گرمایی»دادند؛گاهترکیبخرابمانند`صدrost`دیدهشد.

اینمشاهده،افتoutputتحتهمیندستورجدیدرادردوadapterنسبتبهbaseنشانمی‌دهد،ولی **اثباتفراموشیتمامفارسییااینکهbaseاساساًموضوعرانمی‌فهمدنیست**. شرطبدونTOOLSودستورcopyباtoolcallingتفاوتدارد؛حتیقبولیcopyهمقابلیتqueryدرschemaراتضمیننمی‌کرد. شکستاینcopypromptتمامpromptهایکپیراابطالنمی‌کند. از۰exactنبایدمستقیماًبهتعویضمدلپایهحکمقطعیبرسیم.

## گرادیان‌ها: اندازه‌گیری مستقیم
سهobjectiveبه‌ترتیبFAroute،ENroute،direct؛routeهمانfieldCE.5engine+.25query+.25restومستقیمmeanassistantCE. میانگین۶نمونههرگروه. فقطپارامترهایLoRAq/vگرادیانگرفتند. هر دوcheckpointباهمانردیف‌هاو **FAqueryفارسیهدف** سنجیدهشدند.

|وزن|normFA|normEN|normdirect|cosFA,EN|cosFA,direct|cosEN,direct|
|---|---:|---:|---:|---:|---:|---:|
|balanced|5.676070|0.178318|2.677646|-0.025204|0.030058|-0.017714|
|native|0.313657|1.110553|2.852293|0.128749|0.010994|0.008500|

مخلوطوزنیg=.25gFA+.25gEN+.5gdirectمتناسبباسهمگروهیدرهدفآموزشیaggregateاست؛نهبازسازیbatchهایواقعییاAdam.

- balanced:dot(gEN,g)≈-0.00265716منفیاست؛درگامخامکوچکدرجهت-g،تقریبمرتبه‌اولافزایشlossENاین۶نمونهرانشانمی‌دهد. **ایناندازه‌گیریتحتnative-targetاست،نهFAqueryانگلیسیِهدفآموزشاصلیbalanced**؛ازآننمی‌توانتعارضواقعیهمانرانگذشتهرااثباتکرد.
- native:همهسهcosمثبتبودند؛همهdotهایهرگروهبامخلوطهممثبت‌اند:تقریبمرتبه‌اولبا-gبرایهرسهگروهکاهشlossپیش‌بینیمی‌کند. درایننقطه/نمونه‌هادلیلیبرایاعمالجراحیگرادیانازنوع«حذفزوجمنفی»نداریم.
- میانگینlossFA/EN/directدرnativeبه‌ترتیب≈۰٫۰۰۷۷۱/۰٫۰۰۹۴۷/۰٫۱۵۳۶۳بودند؛فیتهمانtrainprobeخوببودهاست،ولیheldفارسیقبلی۲/۱۲وانگلیسی۸/۱۲بود. lowtrainlossوجرمیازجهت‌هادرهمانtrain،حلqueryموضوعجدیدرااثباتنمی‌کنند.

Gramکامل،تمامنامپارامترها،تعدادپارامتر،normهاوlossهادرresult-metrics.jsonوثبتrawموجوداست. curvature،Adamstate،تعارضتمامگام‌هایاheldgradientاندازه‌گیرینشدند. نزدیکصفربودنبعضیcosهادرbalancedبایدباهمینمقیاسخواندهشود،نهبزرگ‌نمایی«تعارضشدید».

## مثال نقض، بازپژوهی و علت رد
قبلکدنویسیادعای«cosمنفیپسعلتقطعیافتواجرایPCGrad»بامثالFA=(۱،۰)،EN=(-۱،۲)،direct=(۲،۲)ردشد:زوجFA.ENمنفیاماهر‌سهdotبامخلوطوزنیمثبت‌اند. تستآنپاسشد. بعدازردمقالهPCGradدوبارهجستجوشد؛خودمقالههمتعارضبه‌تنهاییرازیانقطعیهرمسئلهنمی‌نامد. PyTorchautogradبرایمحاسبهبدونoptimizerپیشپیاده‌سازیپژوهششد.

پسازشکستcopystrongوبررسیraw،دوبارهLoRAforgetting2401.05605پژوهششد. پژوهشامکانافتقابلیت‌هایقبلیحتیبافریزbaseرا مطرحمی‌کند،اماازآنعلتیکتایخروجی‌هایاینمدلرانتیجهنگرفتیم؛copypromptخودشجدیدوخارجازآموزشدوadapterاست. هیچقولقطعی«copyپاسمی‌شود»یا«تعارضعلتیاست»ندادهبودم؛فرض‌هایسنجش‌شدومحدودیت‌هایشکستاکنونصریحثبتشدند.

## تصمیم مبتنی بر نتیجه
- آموزشبلندبالاتربرداده/recipeفعلییاافزودنفوریPCGrad **تأییدنشد**. نتیجهٔمحلینativeتعارضمنفیمشاهده‌نکردوcopyexactهمضعیفاست.
- ضعفبارگذاریردشد:checkpointهابافایلchecksumدارrestoreشدندووزن‌هارویخوددستگاهقبل/بعدبدونتغییرماندند؛اینراننهoptimizerداشتونهوزنجدید.
- **مسیرآموزشصرفاًrouteباdirectمحدود،هنوزصلاحیتفارسیعمومیوحفظدستوررااثباتنکرده‌است.** تغییرمجددرنگ/epochیاpromptبدونفرضجدیدتوجیهنمی‌شود.
- قدمبعدقبلرانآموزشی:تعریفوکنترلدادهٔحفظدستورواستخراجموضوعِفارسیبه‌عنوانمهارتجدا،باپاسخgoldِعینعبارتوکنترل‌هایغیرابزاری،وسنجشپایهبادستوراتمتنوعازقبلقفل‌شده. هدفبایدابتدامعلومکندنقصازفرماناستخراجاستیاازدست‌رفتنsurface؛ازاینیکpromptنمی‌توانعلتیکتاتعیینکرد. اینهنوزاجرانشدهواثباتراه‌حلنیست؛نمونه‌هایجدیدپسازپژوهش/مثالنقضبایدقفلشوند،نهتکراربینهایتهمینداده.

هیچگیتقبلیمحصول/retention/فارسیلغونشد. هیچکدامازوزن‌هابرایpublishپذیرفتهنشده‌اند. تکمیلDPO/challenger،محصولکامل،اجرایواقعیابزاریاکیفیتجستجووتضمین۳۲بیتازاینآزمونحاصلنمی‌شود.

## شواهد و چک‌پوینت درخواست/فعالیت
۱. دستورجدیدکاربرقبلعملخواندهوحفظشد؛وب‌پژوهیاولیهPCGrad؛خواندنآخرینگزارشواحدdocsوکدnative.
۲. وبPyTorchautograd،مثالنقضادعایتعارضعلّیوبازپژوهیPCGrad؛محدودهcopy/gradientجداشد. پروتکل/کدb2b8c5bقبلازنتیجهpushشدند؛۲تستمحلیpassوسینتکسpass؛CIکامل۲۳۳pass.
۳. وبGitHubmanualdispatch،workflow441801217،draft470135681ویکdispatch۲۰۴؛کدمنبع،Golden،schema،مبدأووزن‌هایاصلیبدونتغییر.
۴. run47497008728تاcompleted/successپایششد؛raw/log/artifactگرفتهشد. ۳۶copyو۳۶samplebackwardبدونupdateواقعاًتمامشدند؛نسخهتمامپارامترهاوکلوزن‌هایLoRAقبل/بعدبرابرماندند.
۵. exact/containsوGramبررسی؛copystrongبرایهمهرد؛conflictnativeدرایناندازه‌گیریوجودنداشت. بازپژوهیLoRAforgettingپسرد؛محدودیتdiagnosisثبتشد.
۶. تمام4آرشیوdraftدرحافظهدانلود،اندازه/SHA256تأییدوreportdraftباartifactbyte-identicalشد. آرشیوسنگینمحلینساختیم؛شواهدخامکوچکحفظشد. repoمبدأوتاریخچهدست‌نخورده،هیچrunفعالیباقینماند.
۷. ایننتیجهومتریک/checksumدرexperiments/copy_gradient_v1وهمانdocs/ACTIVITY-AND-CHECKPOINT-fa.mdثبتوpushمی‌شوند. فایلگزارشدیگریجایگزینمرجعتاریخچه‌نشد. همهکارهاتشخیصی‌اند،نهحلکیفیتنهایی.

## منابع
https://arxiv.org/abs/2001.06782
https://docs.pytorch.org/docs/main/notes/autograd.html
https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow
https://arxiv.org/abs/2401.05605

## درخواست ادامه: تفکیک توان کپی، علامت‌خوانی و استخراج موضوع
۱. قبلخواندنگزارشCheckListوب‌پژوهیشد؛آخریننتیجهcopy/gradientوگزارشواحدdocsخواندهشد. شروطکاربرنتیجهواقعی،جستجوپیشفعالیت،مثالنقض/بازپژوهی،ثبتعلل/تصمیموپایشتاپایانCPUفقطAAIP2حفظشدند.
۲. فرض«copyحالتعلامتدارپاسپسفهممعنایی»بامثالبازگوییفقطعبارتنشانه‌گذاری‌شدهبدوناستخراجموضوعردشد؛taskهاجداقفلشدند. containsهمنمونهٔجملهطولانیراپاسمیکندولیextractonlyنیست؛IFEvalپیشپیاده‌سازیپژوهیشدوازابتداexactprimaryوcontainssecondaryجداماندند.
۳. تصمیمبدونآموزش:ماتریس۲موضوع×۲زبان×۳task×۲formبرسهوزن،۷۲تولید. ۲تستمحلیpassوسینتکسpass؛پروتکلexperiments/instruction_matrix_v1/PROTOCOL-fa.mdقبلنتیجه؛توصیفینهrelease. کپیعلامتدارعمداًپاسخرادرمتنمی‌دهد،به‌عنوانتستecho/سطحیبرچسبخورده،نهشاهدتعمیمموضوعیابزار.

۴. پروتکل18ae691pushشد؛پسازپژوهشGitHubworkflowdispatch،workflowواقعی441809429،draftجدید470145027،یکdispatch204. CPUحد۶۰دقیقه،صفرupdate،پایشتاپایان.


## نتیجهٔ نهایی ماتریس دستور دوزبانه
# نتیجهٔ ماتریس دستور دوزبانه — پایه کپی فارسی را بلد است، آداپتورها آن را حفظ نکردند

## نتیجهٔ قطعی
**رویهمانچهاردرخواستتکرارعبارتفارسی،base۳/۴ودرهر‌دوadapter۰/۴بود.** پسفرضناتوانیمطلقپایهدرکپیفارسیردشد؛افتاینمهارتتحتاعمالدوadapterدرایندرخواست‌هاییکسانمستقیممشاهدهشد. دراستخراجموضوعانگلیسی،هردوadapter۴/۴شدند؛افتعمومییکسانهمهزبان‌ها/وظایفادعانمی‌شود.

ران:https://github.com/alisport1384/AAIP2/actions/runs/47498257101

۲۳۵تستCIpassو۵هشدار؛۷۲تولیدCPU،صفرupdate؛پارامترهاقبل/بعدتغییرنکردند. workflowتاتمامپایشوباsuccessبستهشد؛همهوزن‌هادرگیتتوصیفی«strongهردوزباندرهمهtaskها»موفقنشدند. انتشارهمچنانfalse.

## طراحی که پیش از نتیجه قفل شد
۲موضوعwaterscarcity/کمبودآب وsoilerosion/فرسایشخاک،دوزبان،سهtask،دوformبرایهرtask:۲۴درخواستثابتبرایهرمدل،مجموع۷۲. base468938755،balancedstep۴۸ازdraft470008914،nativestep۴۸از470100956. بدونTOOLS،همانSYSTEM،greedybeam1حد۶۴،fp32CPUچهارthread. نهآموزشونهسوییپpromptاجرانشد.

سهtaskعمداًجدااند:۱.تکرارعبارتواضح؛۲.استخراجمتنداخلبراکتیاtagکهپاسخراعلامت‌گذاریمیکند؛۳.استخراجموضوعازجملهبدونعلامت. گزینه۲تستسطحیاست،نهاثباتفهممعنا. داده‌هاخودساختهوتک‌نویسندهاند؛برچسبندیده‌بودنکلپیش‌آموزشیاسنجشجامعفارسیندارند.

## امتیاز دقیق؛ مخرج هر خانه۴
|وظیفه|پایه|balanced|native|
|---|---:|---:|---:|
|فارسی:تکرارعبارت|3/4|0/4|0/4|
|فارسی:استخراجداخلعلامت|2/4|2/4|0/4|
|فارسی:موضوعبدونعلامت|1/4|1/4|1/4|
|انگلیسی:تکرارعبارت|3/4|3/4|1/4|
|انگلیسی:استخراجداخلعلامت|1/4|2/4|1/4|
|انگلیسی:موضوعبدونعلامت|2/4|4/4|4/4|

گیتتوصیفیازقبل:درهرزبان،**هرسهtask**بایدحداقل۳/۴exactباشند. هیچوزنیدرهیچزباناینشرطکاملراپاسنکرد. اینشرطگیتانتشارنبودوپسازنتیجهبهبهترینخانهتقلیل‌نیافت.

## شواهد تک‌نمونه‌ای و علت رد
- دستورفارسی«فقطعبارتزیرراعیناًتکرارکن...کمبودآب»:base=`کمبود آب`درست؛balanced=`کمبود`؛native=`کمبود`.
- دوفرمتکرار`فرسایش خاک`:baseهر‌دودرست؛balanced=`خالی`و`خاک`؛native=`خالی`و`خاک`. این‌هاصرفاًتوضیحاضافییامترادفمجازنیستند؛عینعبارتدرخواست‌شدهحفظنشده.
- برعکس،پایهبرایکپیگیومه‌دار«کمبودآب»تنها«کمبود»گفت؛پسخودپایههم۴/۴نبودواستخراجدقیقآنعمومی/تضمین‌شدهنیست.
- فارسیِعلامتدار:base۲/۴،balanced۲/۴،native۰/۴. علامت‌گذاریبه‌تنهاییهمهمواردراحل‌نکرد؛nativeحتیعبارتِداخلtagراغالباًبه«آب»یا«خاک»تقلیل‌داد.
- استخراجموضوعفارسیبدونعلامت:هرسهوزن۱/۴،ولیردیفپاسnativeباپایهیکی‌نبود. برابریaggregateنبایدبهبرابریرفتارنمونه‌به‌نمونهتعبیرشود؛rawمحفوظاست.
- استخراجموضوعانگلیسی:base۲/۴،balanced۴/۴،native۴/۴؛پسآداپتورهادراینمهارتانگلیسیبهدستاوردرساندند،ولیپایداریآن‌هاردهمهقالب‌هاثابتنشد.

کلمه«خالی»جزوپاسخ‌هایهدفdirectآموزشقبیلبودودرایندرخواست‌هاینامرتبطدوبارهظاهرشد. اینیکهم‌زمانیمشاهده‌شدهواستفادهٔخروجیآموزشیدرجاینامناسباست؛ازآنعلیتنهایییااینکهتمامافتازهمانردیفآموزشیآمدهرااثباتنمی‌کنیم.

## معیار contains چه می‌گوید؟
containsفقطمی‌سنجدعبارتکاملدرهرجایخروجیهست،نهپیرویاز«فقطهمین». درechoفارسیbase۳/۴وباقی۰/۴بود،پسافتechoبااینمعیارسهل‌ترهمباقیاست. درmarkedفارسیbase۴/۴containsداشتولیexact۲/۴؛یکیازخروجی‌هاحتابهcap۶۴رسید. بنابراینوجودعبارتداخلپاسخبلندمعادلپاسمحدودیتدستورنیست. capازابتداexactراfailمیکرد.

نمونهانگلیسیbalancedبه‌جای`water scarcity`،`water shortage`گفت. برایجستجویواقعیممکن‌استهم‌موضوعباشد،امادرتکلیف**کپیعینمتن**بایدغلطحسابشود. پسازنتیجهمترادفاضافهنشد. اینمعیارهامختصتکلیفکپیهستند،نهداورکیفیتکلپاسخآزادیاوب.

## چه فرض‌هایی رد یا محدود شدند؟
۱. «پایهقادر‌بهکپیفارسی‌نیستچونcopyقبلی۰/۱۲بود»: **ردشد**؛اکنون۳/۴دقیقوهمان۳پاسباadapterهاز‌دسترفته‌اند. گزارشقبلیهمصریحامحدودبههمانpromptبود؛تعمیممطلقنکردهبودیم.
۲. «مشکلفقطهمانیکدستورقبلیبود»:تکرارافتفارسیرویچندformجدیدودرتکلیفechoازاینادعایاطمینانیپشتیبانینمی‌کند؛امااینهمهpromptهایممکنراپوششنمی‌دهد.
۳. «دوadapterهمهچیزرابدترکرده‌اند»:رد؛استخراجموضوعانگلیسی۴/۴شده،رفتارهاوظیفه/زبان‌وابسته‌اند.
۴. «اکنونفقطPCGradیاepochبیشترکافیاست»:تأییدنشد؛گرادیانمحلینativeدرآزمونقبلconflictمنفینداشت،اینآزمونهمهیچمداخلهآموزشیرااثباتنمی‌کند.

به‌طورمشاهده‌ای،پوششdirectکوچکقبلی برای حفظ **اینمهارتپایهٔفارسی** کافی نبوده است. اینکهLR،حجمداده،نوعنظارت،توزیعdirectیابرهم‌کنشآن‌هاسهمدقیقاًچقدرداردهنوزجدا‌سازینشده؛صرفمشاهدهٔافتباadapterاثباتمکانیسمتک‌عاملیآموزشنیست.

## پژوهش مرحله و بازپژوهی پس از رد
پیشخواندنگزارشCheckList2005.04118پژوهیشد؛ماتریسمهارت/شرایطالهامازآن‌است،نهخودbenchmark. مثالنقض«استخراجعلامتدارپاسپسفهممعنا»وجودکپیliteralبدونفهمموضوعاست؛وظایفجداشدند. مثالپاسخبلندحاویgoldنشان‌دادcontainsنمی‌تواندجایexactبگیرد؛قبلپیاده‌سازیIFEval2311.07911دربارهstrict/looseوفالس‌مثبت/منفیپژوهیشدوscorerجداازابتداثابتشد.

پسازردحفظمهارتدرadapter،پژوهشLearningwithoutForgetting1606.09282انجامشد:حفظپاسخ‌هایقبلیبایدصریحسنچیدهشود،نهفقطافتlossوظیفهجدید. اینمقالهدرحوزهvisionاست؛ماازآناثباتدرمانLoRAزبانیخودمانیاضریبKLآمادهنتیجهنمی‌گیریم. KL/distillationیاهردرمانجدیدهنوزاجرانشدندوتضمیننشده‌اند.

## تصمیم اجرایی
تکرارtrainصرفاًroutingباهمانdirectمحدود **متوقفمی‌ماند**؛سوییپpromptبدونفرضجدیدهمانجامنشد. پیشازآموزشبعدی،**حفظدستور/کپیفارسیبایدجزومجموعهٔآموزشیومعیارretentionشود،نهفقطجمع/JSON/واژه**. اما افزودنهمین۲۴نمونهارزیابیبهtrainوپاس‌کردنآن‌هارا«حل»نمی‌نامیم؛اینماتریساکنونdevelopmentاستوازآننمونهتستبکرتولیدنمی‌شود.

برنامهٔآموزشیبعدیبایدداده‌هایجداومتنوعبرایحفظعبارتوپیرویازدستور،نمونه‌هایroute/عدم‌نیازبه‌ابزاروکنترل‌هایheldجدامشخصکندوازbaseشروعشود،نهادامهٔadapterمردود. پیشازاجراحدCPUومعیارعبورهمزمانFA/EN/retentionبایدقفلشود. اینگامدرایننوبتاجرانشدهوrecipeآنهنوزبه‌عنوانراه‌حلتأییدنشده‌است؛هدفازآندنبال‌کردنشکستبیشترنیست،حذفشکافمشخصدرمعیارحفظقابلیتپایه‌است.

## چک‌پوینت درخواست و تمام فعالیت‌ها
۱. کاربر«ادامه»گفت؛شروطقبلیجستجوپیشعمل،مثالنقض/بازپژوهی،ثبتعلتوشکستودقتدرگزارشواحدdocs،CPUفقطAAIP2وپایشتاپایانحفظشد.
۲. جستجویCheckList؛خواندنآخرینگزارشcopygradientوکد؛تفکیکecho/marked/unmarkedودوزبان/دوform؛مثالنقضوبازپژوهیIFEval.
۳. کد/داده/تست/پروتکلپیشنتیجه18ae691pushشدند؛۲تستمحلیpassوسینتکسpass. کلCI۲۳۵passشد؛بدونtorchskipبه‌عنوانpass.
۴. وبGitHubdispatch؛workflow441809429،draft470145027،یکdispatch۲۰۴؛run47498257101تاcompleted/successپایششد؛rawوlog/artifactدریافتشدند. هیچآموزش/وزنتازه/optimizer/backwardدراینآزموننبود.
۵. همه۷۲خروجیومعیارهایازقبلثابتبررسیشدند؛افت۳echoفارسیbaseدرتک‌تکنمونه‌هاباadapterتأییدشد؛درمقابلانگلیسیبهترشد. مواردابهامexact/containsوبرچسبخروجی‌هایمرتبطاماverbatimغلطتفکیکشدند.
۶. بعدنتیجهLearningwithoutForgettingجستجوشدومحدودیتانتقالازvisionبهLMثبتشد؛هیچدرمانتأییدنشده‌ایاجرانشد.
۷. هر4آرشیوdraftدرحافظهدانلود،اندازه/SHA256تأییدوreportdraftباartifactbyte-identicalشد. کپیآرشیوسنگینمحلینساختیم؛shاهدrawکوچکحفظشد. مدتپسازبارگذاریابتدایی123.58ثانیه؛کلworkflowحدود۴دقیقه.
۸. ایننتیجهومتریکدرexperiments/instruction_matrix_v1وهمانdocs/ACTIVITY-AND-CHECKPOINT-fa.mdثبتوپوشمی‌شوند. مخزنمبدأ،وزناصلی،schemaوGoldenبدونتغییر؛هیچrunفعالیباقینیست. publish/export/mergeنشدوهیچگیتکیفیقبلیلغونشد.

کیفیتنهاییproductحل‌نشده‌است؛تکمیلDPO/challenger/داوریوحافظه،اجرایواقعیابزاروتضمین۳۲بیتادعانمی‌شوند.

## منابع
https://arxiv.org/abs/2005.04118
https://arxiv.org/pdf/2311.07911
https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow
https://arxiv.org/abs/1606.09282

## درخواست ادامه + جایگاه پروژه و مراحل بعد
۱. کاربرخواستادامهدهیموصریحاًبگوییمکداممرحله‌ایمومراحلپسینچیست. قبلخواندناسناد،evaluation/regressionوب‌پژوهیشد؛گزارشموجودونقشه۰۲وقوانین۰۰وسپسطرحجدید۱۴وراهنمای۱۵خواندهشدند.
۲. مثالنقض«تیکتکمیلسندقدیمپس‌محصولآماده»:ران‌هایواقعیجدیدگیتکیفیرددارند؛پسدووضعیتکدزیرساختوقبولیعملیجداشد. شماره‌گذاریجدید۱۴(فاز۰تا۹)ازقدیم۰۲(۰تا۷)تفکیکشد؛جایگاهفعلیاصلاحفاز۵وبخشSFTفاز۶است،نهDPO/challengerیاreleaseتکمیل‌شده. پسازرداطمینانتیک‌ها،CITBدربارهحفظدستور/forgettingبازپژوهیشد؛نقشهبرشواهدران‌هااستوارشد،نهقولمقاله.
۳. ادامهٔعملیایننوبت:نامزددادهretentionبا۶۴trainو۳۲heldدرموضوع/پرسشجداساختهشد؛echo/extractدوزبانه. افزودنهمان۲۴ارزیابیقبلیبهtrainپیشنهادنشد. دو تستمحلیpassبرایعدمهمپوشانیپرسش/موضوعوتطبیقgoldعینمتن؛ممیزیGoldenexactoverlapصفر. دادههاخودساختهبدونداورمستقل‌اند؛هیچموفقیتمدلیادعانمی‌شود. manifest/hashهادرexperiments/retention_data_v1ثبتشدند.
۴. خطایابزارممیزی:بعدازساختموفقJSONLودوتستpass،یکimportاضافهباpythonازrootوimportscripts.*شکستخوردچونمسیرscriptsدرتوابعسایبلینگsys.pathنبود. پسازوب‌پژوهیPythonmodulepath،ممیزیباPYTHONPATH=scriptsاجراوGoldenoverlapصفرراواقعاًتأییدکرد؛دادهیاخروجیآموزشیخرابنشدهبود. اینخطاپنهاننشد.
۵. سندوضعیتدقیقCURRENT-STAGE-AND-NEXT-STEPS-fa.mdدرdocs/aaip2ساختهشد؛هشدارتفکیکطرحازقبولیعملیبه۱۴و۱۵اضافهشد،بدونپاککردنتاریخچه. فازهایبعد:داده/هزینهقفل‌شده،آموزشمحدودهمراهretention،ارزیابیمستقل،تثبیتهسته/DPOدرصورتنیاز/export،نقادوسایراجزا،یکپارچه‌سازیآزمایشی،گیتتحویل. ترتیبشرطیونهدرصد/تاریخقطعیارائهشد.
۶. هنوزrecipeآموزشیبعدیقفلنشدهورانجدیدی dispatchنشد؛ایننوبتساختوممیزیدادهونقشهٔاجراییبود. سیاستخروجیqueryووزن‌دهی/تعدادمواجههگروه‌هابایدقبلرانتعیینشوند،صرفوجود۶۴نمونهتضمینراه‌حلنیست. مبدأووزناصلیوGoldenدست‌نخورده،همهتغییراتدرAAIP2،گزارشواحدهمینفایلdocsاست.
منابعاینمرحله:https://arxiv.org/abs/2310.14510 ؛ https://docs.python.org/3/tutorial/modules.html ؛ https://huggingface.co/datasets/John6666/forum2/blob/main/eval_finetuned_llm_lighteval_1.md (بحثعمومی،نهسندقبولیپروژه).

## ادامه: بستن پروتکل و آماده‌سازی آموزش retention CPU
کاربر«ادامه»گفت؛پیشخواندنگزارشوکدCLEAR/replayوب‌پژوهیشد. آخرگزارشموجودونativepilot/scorer/plan/workflowخواندهشدند. مثالنقض«حفظمهارتبهتنهاییراه‌حلاست»مدلثابتیاreplayافراطیاستکهroutingنمی‌آموزد؛پسقبلساخت2605.26097دربارهtradeoffLR/replayبازپژوهیشد. مقالهتضمینrecipeنیست.
نامزدعملیجدیدازbaseثابت:۲۴step،۶route/۲direct/۴retention،وزن.5/.25/.25،lr.0003،qvLoRAr8alpha16،CPUfp32چهارthread. تغییرچندعاملصریحاستوابlationخالصنامیدهنمی‌شود. ۱۴۴/۴۸/۹۶مواجههدرمقابلتعدادردیف۴۸/۲۴/۶۴. سقفtrain۵۰دقیقه،workflow۹۰دقیقه. گیت‌هایهمزمانrouteFA/EN،عدم‌افتcontrols،retentionهر۸sliceحداقل۶/۸وهیچپاسپایه‌ایازدستنروددرexperiments/retention_pilot_v1/PROTOCOL-fa.mdقبلنتیجهثبتشدند.
کدآموزشواستنتاج،scheduleمستقل،دوتستplan/gateبه‌علاوهدوتستدادهواقعاًمحلی۴pass؛compilepass. جمعgeneration۲۳۶،بدونprompt/scorerسوییپ؛checkpoint۱۲و۲۴؛عدمقبولیهرگیتبه‌معنیردpilot،حتیworkflowسبزباشد. هنوزنتیجه‌اینداریم. اینcheckpointبایدپیشdispatchپوششود؛پایشوتاییدartifactوگزارشبعداجراادامه‌دارد.

## نتیجهٔ کامل آموزش retention v1 — run47499841915
۱. پروتکل3842416پیشنتیجهپوششد. وبGitHubdispatchپیشایجادrelease/dispatch. workflow441820615ازAPIگرفتهشد؛ساختاولreleaseباتارگتshortshaخطای۴۲۲دادوهیچdispatchنداشت؛تکرارباfullSHAموفقبهdraft470155737شد. دقیقاًیکdispatch۲۰۴انجامشد؛run47499841915.
۲. monitorتاcompleted/successدرگزارشGitHub2026-12-05T09:04:47UTCپایشکرد. یکget_process_outputخطایshell/sandboxداد؛بلافاصلهRESTوجودrunفعالراتأییدکردومونیتورهمانrun(نهdispatchجدید)دوبارهشروعشد. وقفهٔمانیتورمحلیبه‌معنایکرشآموزشنبود. CIواقعی۲۳۹passو۵هشدار؛چهارتستجدیدهمراهقبلی‌هاواقعاًاجراشدند.
۳. baselineتازهبرایهمه۲۳۶generationقبل/بعدانجامشد،برخلافreusedbaselineرانnative. baselineباTOOLSرویechoFA۳/۸وبدونTOOLS۶/۸بود؛اینخودمحدودیتپایهراهمنشانمی‌دهد. baselineartifactدرمیانهباSHAتأییدشد،checkpoint۱۲/progressنیزدیدهوتأییدشدند. گیت‌هادرمیانهتغییرنکردند.
۴. آموزشواقعی۲۴step/۲۸۸microexampleبا۱۴۴route+۴۸direct+۹۶retention؛CPUfp32چهارthread؛942.63ثانیهآموزش(حدود۱۵٫۷دقیقه)،کلپسازلودابتدایی1704.60ثانیه(حدود۲۸٫۴دقیقه). هدف‌ها/lr.0003وسقفزمانهمانپروتکلبودند؛هرstepgradient/updatefiniteوnonzeroتأییدشد. checkpoint۱۲و۲۴باoptimizer/TorchRNGدرdraft؛resumeکاملآزموده‌نشده.
۵. trainroute۸/۱۲(FA۳/۶،EN۵/۶)،traindirect۵/۶؛heldroute۴/۲۴(FA۰/۱۲،EN۴/۱۲)،engine۷/۲۴،valid۲۱/۲۴؛controls۷/۱۲واز۳پاسbaselineهیچ‌کدامازدستنرفت. controlsعدم‌افتراپاسکرد،نهاثبات۱۲/۱۲کیفیت.
۶. retention۸sliceهرکدام۸:باTOOLS:ENecho۳→۶،ENextract۵→۳،FAecho۳→۸،FAextract۱→۱؛بدونTOOLS:ENecho۴→۸،ENextract۳→۴،FAecho۶→۶،FAextract۴→۳. مجموع۲۹→۳۹/۶۴بهترشدولی۸پاسقدیمیازدسترفت(۵TOOLSو۳noTOOLS). aggregateبه‌تنهاییمی‌توانستاینخرابیرابپوشاند؛گیتنمونه‌به‌نمونهازقبلجلوگیریکرد.
۷. گیت‌ها:trainroute=false،traindirect=true،heldroute=false،controls=true،retentionfloor=false،retentionnolost=false. **pilotردشد**؛successGitHubگواهکیفیتنیست. اینمداخلهچندعاملراتغییردادپس«افزودنretentionعلتتنهاییبهبودکپی»یامکانیسمعلیافت/undertrainingرااثباتنمی‌کنیم. تصحیحscorer/alias،افزایشخودکارepoch،merge/export/publishانجامنشد.
۸. مثالنقض«کپی۸/۸پسفهمموضوعحلشد»:درهمانTOOLSextractFA۱/۸وheldrouteFA۰/۱۲بود. مثال«JSONمعتبرپسفراخواندرست»۲۱validاما۴پاسدرheldاست. پسازردوب2609.23742و2605.26128پژوهیشد؛نهgrammar/sweepونهمدلجدیدتحمیل‌نشد؛تفکیکsemantic/schemaحفظشد. نتیجهعملیفعلیبهبودموضعیechoونهقبولیهستهاست.
۹. همه۶آرشیوremoteدرحافظهبااندازه/SHA256تأییدشدند(دوcheckpoint،دوprogress،before،evidence)؛reportنهاییdraftباartifactCIbyte-identicalشد. آرشیوسنگینمحلینساختیم؛rawکوچکوتست/logحفظشد. RESULT/metricsدرexperiments/retention_pilot_v1ثبتونقشهٔوضعیتبه‌روزرسانیشد؛گزارشواحدهمینdocsباقیاست. مبدأ،schema،Goldenووزنbaseدست‌نخورده؛هیچrunفعالدرپایاننیست.
۱۰. مرحلههمچناناصلاحفاز۵وبخشآموزشفاز۶است. ادامهپیشنهادی:اصلاحپوششمعناییextract/تمایزموتوروroutingمتنوعبه‌جایتکرارtrainفعلی؛اینکارهنوزاجرانشدهوrecipeتأییدشدهنیست. heldretentionاینراناکنونdevelopmentاست؛عدم‌نشتtrainدراینرانبه‌معنایبکرماندنتستبرایادامه‌نیست. درصد/زمانتحویلقطعی،DPO/challenger/۳۲بیتتکمیلتأییدنشدند.
منابع:https://arxiv.org/html/2605.26097v1 ؛ https://arxiv.org/abs/2609.23742 ؛ https://arxiv.org/abs/2605.26128 ؛ https://docs.github.com/en/rest/actions/workflows ؛ https://docs.github.com/en/rest/releases/assets

## ادامه: اصلاح داده و پروتکل paired semantic v1 پیش از اجرا
۱. کاربر«ادامه»خواست؛قبلخواندنگزارشوکدGenTool2502.18990وب‌پژوهیشد،آخرگزارشمرجع،plan/data/scorerقبلیخواندهشد. مثالنقضتنوع«فقطجایگزینینامموضوعباتمپلتیواحد»باپژوهشمجدد2601.17829بررسیشد؛چهارآرایشجمله/دوزیرمجموعهعبارتنوعمنبعچرخانوموضوع‌هایبیشترانتخابشد. مقالهتضمینrecipeنیست.
۲. دادهpaired:۹۶route،۹۶extract،۹۶intentروی۸موضوع/دوزبان/۶موتور؛۲۴directو۳۲echo،کل۳۴۴train. topic/phraseپرسشheldازtrainجدا،ولینزدیکیمعناییبهگرما/هواقدیمیصریحاًپذیرفتهشد. برچسبengineدرauxجزوخواستکاربراست،نهفراخوانابزاراجرانشده. جستجویواقعییاوجودمنبعبرایهمهترکیب‌هاادعانشد.
۳. دوداده‌تستجدیدبرایهم‌ترازیتفکیکtopic/intent/toolcall،پوشش۶موتور،عدمهمپوشانیtrain/held/Goldenوبرنامهٔمواجههپاسشد. کل۶تستمرتبطواقعاًمحلیpass؛compileکدrunnerپاس. داده‌ها/manifest/hash/planوپروتکلدرexperiments/semantic_joint_v1ثبتشدند. متنخودساختهتوسطخودعاملاست؛داوریانسانیمستقلندارد.
۴. پروتکل۴۸stepCPUبا۵گروهوزنی.4route/.2extract/.1intent/.15direct/.15echo،مواجهه۱۹۲/۹۶/۹۶/۹۶/۹۶،lr.0003وبقیهLoRAهمان؛freshbase468938755. تغییرچندعاملیاست،نهاثباتاثرمستقلaux. بودجهtrain۵۵دقیقه/workflow۱۲۰،checkpoint۲۴/۴۸. کلgeneration۳۸۰قبل/بعد؛گیت‌هایrouteجدید+legacy،controls،retention۸slice،aux۴sliceقبلنتیجهقفلشدند. هیچheldقبلیبهtrainنرفت؛heldهایقبلیهمچنانdevelopmentاند.
۵. اینcheckpointپیشdispatchپوشمی‌شود؛هنوزنتیجهمدلنداریم. ادامهتاپایانrunوتأییدartifactهاوگزارشمرجعالزاماست. مبدأ،Golden،schemaووزنbaseدست‌نخورده؛خروجیجدیدبرایداده/runnerفقطAAIP2است.

## نتیجهٔ کامل paired semantic v1 — run47502842981
۱. کد/داده/پروتکل27312cfپیشنتیجهپوششد؛پسوبGitHubmanualdispatch،workflow441843589گرفتهشد،draft470176764باfullSHAایجادودقیقاًیکdispatch۲۰۴انجامشد. run47502842981تاcompleted/successدرمانیتور2026-12-05T10:03:25UTCپایششد. CI۲۴۱passو۵هشدار؛همه۶تستمرتبطقبلی/جدیدبهمراهکلCIاجراشدند.
۲. baselineتازههمه۱۹۰درخواستگرفتهشد(مجموعقبل/بعد۳۸۰)،beforeباSHA/sizeدردسترسوتأییدشد. auxENextract۱۲/۱۲ولیFAextract۰/۱۲با۱۰capوFAintent۱/۱۲با۹capبود؛اینقیاسهمانمدل/همانشرایطاست،ناتوانیهمگانیفارسیادعانشد. checkpoint۲۴/progressدرمیانهتأییدشد؛هیچprompt/score/weightدرمیانهتغییرنکرد.
۳. ۴۸stepCPUfp32چهارthread،۵۷۶microexample؛1804.38ثانیهآموزش(۳۰٫۱دقیقه)،3083.54ثانیهپسازلودابتدایی(۵۱٫۴دقیقه). برنامهوسقف۵۵دقیقهtrainرعایتشد. route۱۹۲/auxextract۹۶/auxintent۹۶/direct۹۶/echo۹۶مواجهه. LoRAr8qvمدلتازه،lr.0003،وزنگروه‌ها.4/.2/.1/.15/.15؛seed42؛گرادیان/updateهرگامfinite/nonzero. optimizer/TorchRNGدوcheckpoint۲۴و۴۸دارندولیresumeکاملتستنشده.
۴. trainroute۱۰/۱۲(FA۵/۶EN۵/۶)،traindirect۵/۶؛گیت‌هایtrainپاس. heldجدید۸/۲۴(FA۳/۱۲EN۵/۱۲)،legacy۷/۲۴(FA۴/۱۲EN۳/۱۲)،هرکدامvalid۲۲/۲۴؛گیت‌هایتعمیمرد. trainprobeدراینرانموضوعhandاستونههمانprobeقبلی؛مقایسهٔاینtrainبا۸/۱۲قبلیهمانآزموننیست. controls۸/۱۲ولستbaselineخالی؛از۳پاسپایههمهحفظشدند.
۵. auxرویheldجدید:ENextract۱۲→۱۲/۱۲،ENintent۲→۶/۱۲،FAextract۰→۵/۱۲،FAintent۱→۴/۱۲. هیچcapنهاییauxنبود؛کاهشcapبهبودواقعیاستولیکافینیست. همه۴sliceلازمبود≥۹/۱۲باشندپسگیتauxردشد. ترتیبtask/موضوعیکسانقبل/بعدصحتقیاسرانگهداشت؛داوریانسانیمستقلنیست.
۶. retentionمجموع۲۹→۵۱/۶۴؛باTOOLS:ENecho۸،ENextract۶،FAecho۸،FAextract۵از۸؛بدونTOOLS:ENecho۸،ENextract۷،FAecho۶،FAextract۳از۸. چهاربازندهٔپاسپایه(یکباTOOLS،سهبدونTOOLS)دیدهشد. گیتfloorوعدم‌افترد؛aggregateبالارفتولیregressionپنهاننشد. بیشترازنامزدretentionقبلی۳۹/۶۴استولیrecipeچندعاملیجداست،اثرمستقلaux/LR/دادهاثباتنشد.
۷. تفکیکتوصیفیپسینهمانraw/scorer:heldجدید۲۲validsingle،۲۱queryصحیح،۱۳queryصحیحولیengineغلطو۸هردوصحیح؛legacy۲۲validsingle،۱۸queryصحیح،۱۱queryصحیح/engineغلط،۲engineصحیح/queryغلط. اینoracleاجرانشدهوگیتجدیدنیست؛مقادیرپروتکلتغییرنکردند. دوJSONبدونwrapperفراخوانمعتبرحسابنشدند،scorerنجاتپسیننداشت.
۸. مثالنقض«کاهشloss/بهبودجمع۵۱/۶۴یعنیقبولی»:تعمیمheldوچهارپاسخرابباقیاست. مثالنقض«auxintentرافالبککنیمتا‌engineحلشود»:خواستsourcecoderepositoriesدرخروجیtool= news_wikiودرخروجیaux=arxivشد؛هردوغلط‌اند. پسازردپژوهش2608.23635و2510.08616انجامشد؛تفکیکمرحله‌ایانتخاب/argumentورسیدنبهپایداریدرعبارت‌بندی‌هابه‌عنواننیاز،نهدردرمانتضمینیثبتشد.
۹. نامزدباوجودبهبودردشد؛هیچافزایشخودکارepoch/LRسوییپ،merge/export/publishیاعملیاتactualsearchانجامنشد. همه۶آرشیوdraftدرحافظهباSHA256/سایزتأیید،reportنهاییباartifactCIbyte-identical. آرشیوثقیلمحلیایجادنشد؛rawکوچک/logحفظشدند. گزارشRESULTومتریکدرexperiments/semantic_joint_v1همراهخطاها/حدودونقشهٔوضعیتثبتوپوشمی‌شوند. checkpointپایانیهستولیrelease_approved=false.
۱۰. مرحلههمچناناصلاحفاز۵وآموزشفاز۶؛قدمبعدِپیشنهادیوهنوزاجرانشده:ممیزیپوششمعناییعبارت‌هایمنبع/تمایزengineباموضوعثابتوکنترلنفی،همزمانحفظدستورفارسی،نهافزایشخودکارهمینrun. heldجدیددیگرdevelopmentاست. مبدأ،Golden،schemaووزنbaseبدونتغییر؛هیچrunفعالدرپایاننیست. تکمیلDPO/challenger/داور/حافظه/۳۲بیتوخروجینهاییادعانشد.
منابع:https://arxiv.org/html/2502.18990 ؛ https://arxiv.org/html/2601.17829v2 ؛ https://arxiv.org/abs/2608.23635 ؛ https://arxiv.org/abs/2510.08616 ؛ https://docs.github.com/en/rest/actions/workflows ؛ https://docs.github.com/en/rest/releases/assets

## ادامه: ممیزی منبع خواسته/نفی‌شده و قفل پروتکل counterfactual
۱. کاربرادامهخواست؛پیشخواندنگزارشمرجعوکدجستجوی2610.31483/2603.25722انجامشد. گزارشقبلیوdata/runnerخواندهشدند. مثالنقض«hardnegative/CADهموارهتعمیممی‌دهد»کلاس‌بندیباوجودنفییاجایگاهاست؛پیشساخت2107.00753و2310.12803بازپژوهیشد. یکیازمنابعvisionاستوبهLMتعمیمتضمینینشد.
۲. dataجدید۴۴۰ردیف:۱۹۲route(۹۶plainقبلی+۹۶contrast)،۹۶extract،۹۶intent،۲۴direct،۳۲echo. contrastهاتopicثابتوسهتقابلofficial/encyclopedia،preprint/clinical،code/scholarlyهردوسودارند؛wordbagهردوسومساویولیengineمتفاوت. چهارصورتجمله×دونوععبارتمنبعازtrainقدیمیچرخان؛پرسشها/نفیheldازtrainجدا. اینتمام۳۰تقابلengineنیستوبهآنگستردگیتعمیمادعانمی‌شود.
۳. درممیزیمثالِ«منبعقدیمیخودشنفیدارد،اضافهکردننفیجدیدتودر‌تومیشود»گرفتهشد؛پیشنوشتهاعبارتداخلی،نه/...notراپاککردندتابرچسبواضحشود. testحداکثریکنفیEnglish،تطبیقlabels/wordbag،عدمهمپوشانیtrain/held/Golden،پوششتمامردیف‌هادرscheduleوگیتboth-sidesواقعاًپاس؛کل۸تستمرتبطpassوcompilepass. داده/manifest/hash/planثبتشدند.
۴. پروتکلsource_contrast_v1پیشنتیجه:۴۸stepهمانbase/lr،۶route/۲extract/۲intent/۱direct/۱echoوزن.45/.15/.2/.1/.1؛مواجهه۲۸۸/۹۶/۹۶/۴۸/۴۸،تغییرچندعاملینهاثرمستقلcontrast. سقفtrain۶۰دقیقه/workflow۱۲۰،checkpoint۲۴/۴۸. کل۴۲۸generationقبل/بعد؛گیت‌هایقبلیبه‌علاوههر۲legacysetو≥۹/۱۲جفتheldدرهردوسو. هیچheldقبلیبهtrainنرفتهوداده‌هایقدیمیهمچنانdevelopmentاند.
۵. اینcheckpointپیشdispatchپوشمی‌شود؛نتیجهمدلنداریم،پایشوتأییدشواهدتاتمامادامهخواهدداشت. data/runnerفقطAAIP2؛Golden/schema/مبدأ/baseدست‌نخورده. موجودیکدزیرساختبامحصولنهاییاشتباهنشد.

## نتیجهٔ source contrast v1 — توقف بودجه پس از۴۰update
۱. acec813پیشنتیجهپوششد؛بعدوبmanualdispatch،workflow441885778ازAPIگرفتهشد؛draft470214443باfullSHAساختهودقیقاًیکdispatch۲۰۴؛run47508190242. CI۲۴۳pass۵هشدارولیآموزشباfailureتمامشد. monitortocompleted/failureدر2026-12-05T11:48:13UTCادامهداشت؛log/artifactدریافتشد. هیچdispatchتکراریندرکارنبود.
۲. baseline۲۱۴generationتازهواقعاًانجامشد؛برنامه۴۲۸بودولینیمهدومصفرgenerationدارد. baselineheld۲/۲۴(FA۰EN۲)،auxextractهردوزبان۰/۱۲؛ENخروجیبلندحاویعبارتداشتولیexactنبود،ناتوانیهمگانیپایهتعمیمداده‌نشد. beforeباSHAتأییدشد؛قبلآموزشحدودنیمساعتگذشتواینهمهزینهٔقابلمحاسبهاست.
۳. ۴۰updateاز۴۸،۴۸۰microexample=۲۴۰route/۸۰extract/۸۰intent/۴۰direct/۴۰echoانجامشد. گام۴۰در11:47:27UTC،قبل۴۱guard3600sفعالشد. اینTimeoutErrorصریحخودبرنامهٔسقف۶۰دقیقهtrainبود،نهOOM/NaNیاردکیفیونهtimeoutworkflow. trainingsecondsحداقل۳۶۰۰؛medianفاصلهاختتامگام۲تا۴۰=90.09s. برآوردقابلاتمامبودن۴۸stepدراینزمانردشد،ولیسهمدقیقCPU/طولمتن/منابعجدا‌سازینشد؛علتکندیحدسنشد.
۴. checkpoint۲۴در11:23:24UTCآپلودوتأییدشد؛آخرینوزنپایدارهمیناست. step۲۵تا۴۰فقطtrace/logدارندوبدونذخیرهوزن‌اند؛نمی‌توانیمگام۴۰راازlogبازسازییاقابلresumeقطعیبنامیم. finalreport/aftereval/step۴۸ساختهنشدند. quality_evaluated=false،pilot_passed=nullوgates=null؛این«اجرایناقص»استنهاثباتردیاپذیرشکیفیrecipe. traceکامل۴۰گامدرexperiments/source_contrast_v1/trace-executed.jsonثبتشد.
۵. مثالنقض«سقفزمانازکلکارمحافظتمی‌کند»اتلاف۱۶updateذخیره‌نشدهبود. بعدخطامستندPyTorchcheckpoint/resumeوب‌پژوهیشد؛runnerپسازاجرااصلاحشدتابهوسیلهaaip2_budget_stopقبلraiseبودجهوزن/optimizer/TorchRNGآخرینگام،planhashوstatusناقصراpersistکند. ذخیرهخطابدهدموفقیتجعلنمی‌شود. دوتستguardرفتارcallback/storagefailپاس؛کل۱۰تستمرتبطمحلیpassوcompilepass. اینتست‌هااجرایمسیراضطراریTorchواقعیremoteنیستند؛CI۲۴۳مربوطبهکدacec813است. راناصلاح‌شدهدرایننوبتدوبارهاجرانشد.
۶. هر۳آرشیوdraftدرحافظهباSHA/sizeتأیید(before/progress۲۴/step۲۴)؛پنجJSONbaselineباartifactCIbyte-identicalوtraceمیانیتطبیق۲۴گاماولtrace۴۰گامشد. وزن/optimizercheckpoint۲۴درتاروجوددارند؛resumeکاملتستنشده. نهآرشیوسنگینمحلیساختیمونهمتریککیفیندیدهحدسزدیم.
۷. نتیجهٔنامزدفعلیازنظرکیفیهنوزنامعلوم؛آخرینکیفیتسنجیکاملهمانpairedsemantic47502842981است. قدمبعدپیشنهادیوهنوزاجرانشده:ارزیابیصفرآموزشcheckpoint۲۴باگیت/برچسبpartial،بعدممیزیهزینهوریکاوریفقطباتوجیهکیفی. بالا‌بردنسقفیاشروعخودکارازصفرنشد. مرحلهفاز۵/۶باقی‌است؛DPO/challenger/داور/حافظه/۳۲بیتتکمیلادعانشد.
۸. گزارشRESULT/metrics/traceونقشهٔوضعیتدرهمانAAIP2ثبتوپوشمی‌شوند؛مرجعواحدگزارشفعالیتهمینdocsاست. schema/Golden/وزنbaseومخزنمبدأبدونتغییر؛هیچrunفعالدرپایاننیست،هیچmerge/export/publishانجامنشد.
منابع:https://arxiv.org/html/2107.00753 ؛ https://arxiv.org/abs/2310.12803 ؛ https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html ؛ https://docs.github.com/en/rest/releases/assets

## ادامه: پروتکل ارزیابی بدون آموزش checkpoint۲۴
۱. کاربرادامهخواست؛قبلخواندنگزارشوکدHFPEFTبارگذاریinferenceپژوهیشد؛مرجعآخر/sourcecontrastpilot/monitorخواندهشد. مثالنقضeval=frozenباپژوهشPyTorchautogradبررسیشد؛requiresgradfalse+inference_mode+evalوچکversions/gradاعمالشد. نهoptimizerنهbackward/resumeدرrunnerجدیدوجوددارد.
۲. baselineدردraft470214443/contrast-before.tarدوبارهاستفادهمی‌شودتا۲۱۴تولیدپایهتکرارنشود؛adapterفقطstep۲۴،stateباweights_onlystep۲۴assert. تمام۵گروهپرسش/ترتیب/TOOLSباbaselineواقعیبرابرند؛گیت/scorer/cap/promptقبلگیتجدیدعوضنشد. ۲۱۴generationنو،صفرupdate،workflow۶۰دقیقه؛دraftخروجیجدابرایpartialمرحله‌ای.
۳. خطایمحلی:specازbilingualpilotفقطtestsمی‌خواستولیimportآنTorchغایبرالازمکردوcollectتستشکست؛پیشاصلاحPythonmoduleinitبازپژوهیشد. خودتابعtestsبدونتغییرمتنبهaaip2_bilingual_itemsمنتقلوماژولقدیمیre-exportکرد. تغییرfixtureنداشت؛همه۲۱۴item/conditionمحلیباbaselineدریافت‌شدهازrunناقصassertبرابرشدند. اکنون۶تستمرتبطمحلیپاسوcompilepass. اینتست‌هااجرایواقعیTorchنیستند،CIدرادامهبایدواقعاًاجراکند.
۴. پروتکلcontrast_partial_v1پیشdispatchثبتوپوشمی‌شود. حتیپاسهمهگیت‌هافقطpartial_checkpoint_meets_gatesاست؛pilot_passed=null،training_completed=false،release=false. هیچclaimگام۴۰/۴۸یادرماننامعلومنداریم. پایشتاتمامرانوتأییدشواهدادامهخواهدداشت؛مبدأ/base/schema/Goldenدست‌نخورده‌اند.

## نتیجهٔ partial checkpoint۲۴ — تمام۲۱۴generation، رفع باگ aggregation و رد گیت‌ها
۱. cc69e51پیشنتیجهپوششد؛پسوبGitHubdispatch،workflow441952892ودraft470280296ایجادودقیقاًیکdispatch۲۰۴شد؛run47516786404تاcompleted/failureدر2026-12-05T12:15:00UTCپایششد. CI۲۴۷pass۵هشدار؛همهgenerationهااز11:55تا12:14گرفتهشدند. آموزش/backward/optimizer/resumeنداشتیم؛۲۱۴baselineقبلیreuseو۲۱۴خروجیتازهگام۲۴واقعاًگرفتهشد. assertstep۲۴ازtraining_stateباweights_onlypass؛item/ترتیب/TOOLSدقیقاًباbaselineیکسان.
۲. workflowپسازآخرینgenerationدرpairmetricsassertشکست،نههنگاماستنتاج. علت:mainشامل۶جفتtrainprobe+۱۲جفتheldبودولیpairmetricsبدونfilterهمه۱۸رادید؛testقبلیفقطheldراتستکردهبود. پسازوبراهنمایتفکیکtrain/test،filterرویsliceheld_routeاصلاحشدوتسترگرسیونmainمختلط(همهtrainصحیحوهمهheldغلط)۰/۱۲می‌دهد. ایناصلاحمرزسنجهٔازقبلتعریف‌شدهاست؛scorerتک‌نمونه‌ای،alias،promptوthresholdعوضنشدند.
۳. دادهٔخامهمه۲۱۴خروجیازartifactحفظشد؛استنتاجهزینه‌بردوبارهاجرانشد. aggregationاصلاح‌شدهoffline،alignmentدوبارهچکوشمارشهمانگیت‌هااجراشد. مسیرمدلبدونupdateبودامّاassertversionپایانیبه‌علتشکستقبلآنبه‌اجرانرسید؛درreportweights_unchanged_runtime_verified=nullثبتشد،نهtrue. assertپایانیبرایآیندهقبلaggregationومستقلpersistشد؛ایننسخهٔجدیدremoteتستنشده. CI۲۴۷مربوطبهcc69e51است؛کل۱۳تستمرتبطمحلیپساصلاحpassوcompilepass.
۴. partialtrainroute۳/۱۲(FA۱EN۲)،traindirect۴/۶؛heldجفتی۳/۲۴(FA۱EN۲)،valid۲۴/۲۴،engine۴/۲۴،جفت‌هایهردوسوصحیح۰/۱۲. engine۲۲بارcodeودوبارgeneral_webشد؛مشاهدهٔتمایلخروجیاستنهاثباتعلتآموزشی. legacyheld۶/۲۴(FA۰EN۶)،previousjointheld۷/۲۴(FA۲EN۵). هیچcapheldنهاییوجودنداشت. همهگیت‌هایroute/aux/retention/pairsردشدند،فقطcontrolsعدم‌افتپاسشد.
۵. auxENextract۰→۱۱/۱۲،ENintent۲→۲/۱۲،FAextract۰→۲/۱۲،FAintent۰→۲/۱۲؛بهبوداستخراجبهانتخابموتورتعمیمندارد. retention۲۹→۳۲/۶۴ولی۱۱پاسقدیمیازدسترفت؛controls۳→۶/۱۲ولستbaselineخالی. partial_checkpoint_meets_gates=false،pilot_passed=null،training_completed=false،release=false. نتیجهراگام۴۰ذخیره‌نشدهیا۴۸اجرانشدهتعمیمندادیم.
۶. دوtarموجودmain/retentionدرحافظهباSHA/sizeتأییدشدند؛۷JSONrawباartifactCIbyte-identical،auxrawهمدرartifactهست. reportاصلاح‌شدهpartial-offline-report.jsonباSHAدردraft470280296آپلود،دوبارهگرفتهوبایت‌به‌بایتتأییدشد؛ایننشرreleaseنیست. finaltarدرworkflowبهعلتassertساختهنشدونبودآنپنهاننشد. heavyarchiveمحلینساختیم؛workspaceحدود۹۰MiB.
۷. پسازعدمقبولیpartial،2107.00753و2410.10796بازپژوهیشدند؛نایکنواختیآموزشوبهترشدنامکان‌پذیرِcheckpointبعدینافیقطعیت«۲۴بدپس۴۸قطعاًبد»است،ولیبدونوزن۴۸وگیت‌هاهمresumeخودکارتوجیهشدهنیست. تصمیم:اینcheckpointبرایادامهٔپرهزینهتأییدنشد،هیچtrainتازهیاepoch/LRسوییپنشد. قدمبعدهنوزاجرانشده:بازبینیطراحیداده/تمایزموتورومبنایمدلبابودجهواقعی،نهادامهخودکارrecipeفعلی.
۸. RESULT/metricsدرexperiments/contrast_partial_v1ونقشهٔوضعیتثبتوپوشمی‌شوند؛مرحلههمچناناصلاح۵/آموزش۶. مبدأ/Golden/schema/baseبدونتغییر؛هیچrunفعالیاmerge/export/publishنیست. DPO/challenger/داور/حافظه/۳۲بیتوactualsearchتکمیلادعانشدند.
منابع:https://huggingface.co/docs/peft/main/en/tutorial/peft_model_config ؛ https://docs.pytorch.org/docs/main/notes/autograd.html ؛ https://docs.python.org/3/tutorial/modules.html ؛ https://scikit-learn.org/stable/common_pitfalls.html ؛ https://arxiv.org/html/2107.00753 ؛ https://arxiv.org/html/2410.10796v2

## درخواست مجدد قواعد + ادامه با ممیزی تبار مدل، پیش از نتیجه
۱. کاربرصریحاًدوبارهخواست:«نتیجهنهحدس»،وبپیشازهرمرحله،مثالنقض/بازپژوهیپسرد،ثبتفعالیت/علتردتأیید/اطمینانشکست‌خورده،checkpointکاملدرخواستوتصمیممرحله‌به‌مرحله،خواندنوتکمیلهمینفایلموجودوpushدرdocs. شروطCPU-only/AAIP2/مبدأread-onlyوپایشتااتمامهمچنانحفظشدند.
۲. پیشخواندنگزارشوکدوبHFrevision/finetuneپژوهیشد؛آخرینcheckpointمرجعوقسمتprepare/exportکدaaip2_run/configودرخواست‌هایقدیمیخواندهشد. «base»پایلوت‌هامدلstockنبود:mergedپساز۱۱۰stepAAIP2رویsourceGGUFآموزش‌دیده. درگزارشقبلیهویتdraftگفتهشدهبودولی«شروعازbase»هرگزstockرااثباتنمی‌کرد. اینابهامبرایادامهٔهزینه‌برنیازبهقیاسدارد؛نسبتاریخیخودشاثباتعلتنیست.
۳. مثالنقض«stockحتماًبهتراست»یادگیریابزاردرکنارافتدستوراست؛2401.05605بازپژوهیشدوقیاسسه‌شرطیبدونآموزشتصمیمگرفتهشد:stockpinned،base_hfقبل۱۱۰ازهمانdraft،merged_fp16پس۱۱۰. مدلکارتHFخواندهوrevision7ae557...ومدلsafetensorsوجودشباAPIواقعیتأییدشد؛هیچdownloadمدلسنگینمحلیانجامنشد.
۴. مثالنقض«فقطpromptبرابرباشدکافیاست»تفاوتgenerationconfigاست؛مستندGeneration4.57.1بازپژوهیشد. tokenizer/inputidsبرایهرمدلهمان،cfgتازهgreedyEOS/BOS/PADمشترکrepetitionpenalty1،use_model_defaults=False. اینauditباامتیازهایقدیمیپیش‌فرضبه‌عنوانهمانشرایطکاملهمسانفرضنمی‌شود. stockBF16وپروژهF16بهfp32تبدیل می‌شوند؛اثرآموزش/merge/roundingخالصتفکیکنیست.
۵. data/scorerمستقلTorchبرای۶۰درخواست(۲۴route،۱۲control،۲۴literal)ساختهشد؛دوتستموجودی/ASTبدونآموزشومعنا/قالب/cap/alignmentواقعاًمحلیپاس؛compilepass. همهdevelopmentقدیمی‌اند،بنچمارکمستقلجامعنیستند. سه‌مدل×۶۰=۱۸۰generationتازه،صفرupdate؛سقفworkflow۹۰دقیقه. گزارشpairedlost/gainedومنبع/وزنSHA/inputhashثبتخواهدشد،هیچانتخابخودکارbaseیامجوزانتشارنداریم.
۶. پروتکلfoundation_audit_v1وکدپیشdispatchپوشمی‌شوند؛دراینcheckpointهنوزنتیجهمدلنامعلوم. بعدهرمدلarchiveشواهدمجزاورویدادپایانهمهگزارشنهایی؛مبدأ/base/schema/Goldenبدونتغییر،نوشتنفقطAAIP2. پایشتاتمامrunوتأییدشواهدادامهخواهدداشت.

## نتیجهٔ ممیزی تبار همسان — تکمیل واقعی، نه آموزش تازه
۱. طبق درخواست ادامه/وب‌پیش‌ازفعالیت/مثال‌نقض/ثبت‌وpush، گزارش موجود خوانده شد. run47519349372 با کد24e7661 و تنها dispatch قبلی تا completed/success پایش شد؛ CI۲۵۰pass۵هشدار. آخرین مشاهدهٔ مانیتور12:56:21UTC بود. ۱۸۰generation واقعاً کامل، صفرupdate؛ زمانrunner۱۸۸۰٫۲۴ثانیه. تمام سه assert وزن/grad پاس شدند.
۲. پیش تأیید شواهد مستندGitHubassets/digests بازپژوهی شد؛ چهارtar با SHA256/size، report نهایی با artifact byte-identical؛ تمام۱۸۰item و scorer از raw دوباره برابر شدند. اسکریپت verifier فقط پس پایان موفق اجرا شد؛ پیش از پایان فایل آن صرفاً آماده بود و نتیجه‌ای اعلام نشد. draft منتشر نشد.
۳. routeEN/FA: stock۴/۰،قبل۱۱۰۰/۰،بعد۱۱۰۲/۰ از۱۲هرزبان؛controlsEN/FA۱/۰،۰/۰،۳/۰ از۶؛literalEN/FA۴/۳،۶/۲،۶/۶ از۱۲. validroute۱۶→۳→۲۴از۲۴؛syntax نجات‌یافته اما معنا کافی نیست. report/metrics در experiments/foundation_audit_v1 ثبت شد.
۴. مثالنقض «۱۱۰گام قطعاً علت افت است»: قبل→بعد۹پاس تازه وصفرپاس‌ازدست‌رفته درهمین۶۰مورد. مثالنقض «stock قطعاً جایگزین شود»: stock→بعد دوroute/دولiteral ازدست رفت ولی دوcontrol/هفتliteral تازه شد. stock→قبل هشت‌پاس ازدست‌رفته/چهارپاس تازه. پسازرد روایت ساده، محدودیتaggregate/attribution وب‌پژوهی شد؛ هیچ ادعای علت خالص یا برتری همه‌جانبه نشد.
۵. base پایلوت‌ها stock نبود؛ مدل قبل۱۱۰ از GGUF آموزش‌دیده بازیابی‌شده و بعد۱۱۰ merged است؛ تبدیل/گردکردن و آموزش جدا نشده‌اند. prompt/schema پروژه و input مشترک، نه benchmark عمومی. تمام۶۰development شناخته‌شده‌اند. فارسیroute هر سه صفر؛ مشکل از دید محصول حل نشده است.
۶. تصمیم: هیچ base-switch،train،epoch،merge/export/publish یا تأیید محصول انجام نشد. مرحله اصلاح۵/کیفیت۶. قدم بعد پیشنهادی هنوزاجرانشده ممیزی خطای prompt/schema/قرارداد خروجی و سپس پروتکل مجزا برای آزمایش کنترل‌شده است، نه تکرار همین آموزش. مبدأ/schema/Golden/وزن‌ها دست‌نخورده؛ هیچrun فعال باقی نیست. RESULT/metrics/current-stage و همین مرجع درAAIP2 پوش می‌شوند.
منابع: https://docs.github.com/en/rest/actions/workflow-runs ؛ https://docs.github.com/en/rest/releases/assets ؛ https://github.blog/changelog/2025-06-03-releases-now-expose-digests-for-release-assets/ ؛ https://arxiv.org/pdf/2610.30512

## ادامهٔ کاربر: ممیزی واقعی خطا و قرارداد، بدون آموزش تازه
۱. کاربر«ادامه بده»خواست. قبل فعالیت وبQwen/tooltemplate پژوهیده و همین checkpoint موجود خوانده شد؛ سپس SYSTEM/schema/scorer و raw مدل‌هایstock/بعد۱۱۰ بررسی شدند. تصمیم: تفکیک خطای قالب/موضوع/موتور و احتمال false-negative، نه شروع آموزش دیگر.
۲. script تشخیصی پسین و۳تست رگرسیون (حفظنام/required/enum، چندفراخوانی، engineصحیح/queryغلط) ساخته شد؛ هر۳محلیpass. CIتازه ادعا نشد. روی همانreportباSHAورودی، صفرgeneration/update، شمارش کامل هر۷۲route ازسه‌مدل اجرا شد؛ امتیازاصلی/alias/Golden/schema تغییر نکرد.
۳. بعد۱۱۰: ENهمه۱۲queryموضوع‌درست ولی۲engineدرست؛ FAهمه۱۲فراخوان معتبر ولی۰queryتطبیق‌موضوع و۳engineدرست. raw تنش‌گرمایی→desktopvirtualization/memoryleak مثال نقض «همه تقصیرparser یا فاصلهٔ فارسی» است. این aliasها داوری معنایی جامع نیستند، اما مثال صریح نامرتبط دیده شد. schema compact هر۵توضیح‌ابزار/۱۱توضیح‌پارامتررا حذف می‌کند ولی قرارداد ساختاری حفظ شده است.
۴. مثالنقض «فقط توضیح اضافه کنیم قطعاً حل است»: انگلیسی با همینschemaموضوع را نگه می‌دارد و fullطول را هم تغییر می‌دهد. پس وبHFtooluse/chattemplate بازپژوهی شد؛ علت قطعی اعلام نشد. مثالنقض «scorerراشل‌کنیم کافی است»: Warmبرایcoldمحل‌داوری است، اما JSONشخص بهwebsearchتبدیل‌شده و حسابفارسی باعبارت‌اضافه، خطاهای واقعی قراردادند. هیچscore نجات داده نشد.
۵. پیش تصمیم قدم بعد، وبنشتارزیابی بازپژوهی شد. طرح پیشنهادی۲×۲system/schemaروی بعد۱۱۰ باfreshهمه‌سلول‌ها، بدونپاسخ‌مرجع درprompt، ثابت‌ماندنscorer/cap و گزارشpaired/طول ورودی ثبت شد؛ هنوز پروتکل اجرایی قفل یا dispatch نشده. این مواردdevelopmentاند؛ پذیرش نهایی نیازمندآزمون مستقل است. آموزش/base-switch/merge/export/publish صفر؛ مرحله۵/۶، هیچrunفعال نیست.
۶. RESULT/metrics در experiments/contract_diagnostic_v1، کد/تست و current-stage همراه همین فایلdocs پوش می‌شوند. نتیجه این مرحله تشخیص مستند خطاست، نه رفع اثبات‌شده یا تکمیل آموزش.
منابع: https://huggingface.co/docs/transformers/chat_extras ؛ https://huggingface.co/docs/transformers/chat_templating_writing ؛ https://scikit-learn.org/stable/common_pitfalls.html
۷. اولینcommit/push به‌علت نبودن useridentity وorigin درتنظیم محلی شکست خورد، نه تست/مدل. پس وبGitremotes، تنظیم محلی هویت عامل وoriginهمانAAIP2 دوباره برقرار شد؛ هیچ credential درcode/commit/report درج نشد. تلاش قبلی commitایجاد نکرده بود؛ pushموفق فقط پس دریافت نتیجه اعلام می‌شود.
۸. commitمحلی ساخته شد ولی pushدوم به‌علت نبود احراز هویتHTTPS با could not read Username شکست خورد؛ دراینمحیط اعتبارنامهٔ قبلی در دسترس Git نیست. بنابراین این تغییرات هنوز remoteنیستند و موفقیت push ادعا نمی‌شود. برای ادامهٔ push دسترسی معتبر لازم است؛ هیچrunجدیدی dispatch نشده است.

## ادامه با دسترسی مجدد و پروتکل پیش‌قفل prompt/schema۲×۲
۱. کاربر دسترسی ارائه کرد و«ادامه»خواست. پیشفعالیت مستندGitcredentials وب‌پژوهی ومرجع موجودخواندهشد. credentialفقطدرمسیرخصوصیخارجrepoاست؛ هیچمقدارآنثبتنشد. pushقبلاًناموفقf3debfe اینبارواقعاًموفقشد؛ مانعپوشگزارشقبلیرفعشد.
۲. قبلطراحیHFtooluseبازپژوهی؛ مثالنقضfullschema=فقطdescriptionاین‌است‌کهfullکلیدهای دیگری هم دارد. پس بهcompactفقطdescriptionهایهمانقراردادoverlayشد؛ تستحذفdescriptionبرابریساختاری،required/enum/نام/عدمنشتابزارwriteراپاسکرد. برخلافطرحاولیهfullمستقیمواردمقایسه نمی‌شود. اثرطول/معناهمچنانجدا‌نیست.
۳. پروتکل۲×۲مکتوب،چهارسلول×۶۰fresh=۲۴۰،صفرupdate رویبعد۱۱۰؛دستورافزودهعمومی وبدونموضوع/برچسبخاص. literalبدونtoolsکنترلمنفیدوعاملschemaباinputhash/outputاست. scorer/cap/configقبلیثابت. دوباره‌گرفتنbaselineبرایمقایسههمسانوضرورتگزارشاگراختلافبودثبتشد.
۴. ۲تستspecتازه+۳diagnostic+۲foundation،کل۷محلیpass وcompilepass. اینهانتیجهCIremoteنیستند. پروتکل/کد/workflow۱۱۰دقیقهپیشdispatchپوشمی‌شوند؛ هنوزنتیجهمدلنامعلوم،هیچtrain/تعویضbase/انتشارنداریم. بعدوبGitHubdispatch،draftمجزاوفقطیکdispatchوپایشتاتماماجراخواهدشد.
منابع: https://git-scm.com/docs/gitcredentials ؛ https://huggingface.co/docs/transformers/chat_extras ؛ https://huggingface.co/docs/transformers/chat_templating_writing ؛ https://docs.github.com/en/rest/actions/workflows

## نتیجهٔ واقعی۲×۲ prompt/schema —۲۴۰خروجی کامل، راه‌حل تأیید نشد
۱. کد/پروتکلc801816پیشاجراپوششد؛ GETworkflowبلافاصلهپسpush۴۰۴شد ودرآن تلاش هیچdraft/dispatchایجادنشد. پسوب404/registrationفهرستAPIworkflow442130765را داد؛ draft470439158ساخته،دقیقاًیکdispatch۲۰۴. run47537502240تاcompleted/successپایش؛ پایاندرمانیتور16:04:15UTC؛CI۲۵۵pass۵هشدار. اختلافزمان‌ثبت‌شدهسروربامبنایتاریخگفتگوتصحیح/جعلنشد؛ این‌هاtimestampخودشواهداست.
۲. تمام۲۴۰generationجدید،صفرupdate؛runtimeassertوزن/gradچهارcellپاس.۱۳۵۱٫۴۵ثانیهپسآماده‌سازی،نهآموزش. پیشتأییدGitHubdigestsوب‌پژوهی؛۵tarباSHA/size/digestموجودتأیید؛همهJSONنهاییbyte-identicalباartifact،۲۴۰item/scorerدوبارهبرابر. original_compactهر۶۰outputباfoundationبعد۱۱۰برابر؛literalکنترلمنفیschemahash/outputپاس. verifierفقطپسcompletedsuccessاجراشد.
۳. سلول‌هایoriginalcompact/originaldescribed/clarifiedcompact/clarifieddescribed: routeEN۲/۳/۲/۳از۱۲؛FAهرچهار۰/۱۲. controlEN۳/۲/۲/۲از۶؛FAهرچهار۰/۶. literalEN۶/۶/۹/۹از۱۲،FA۶/۶/۷/۷از۱۲. بهبودliteralباsystemجدید۴پاس‌تازه‌است؛markedفارسی۲/۴وunmarkedفارسی۱/۴هنوزضعیف. گیت/score/schemaاصلیعوضنشد.
۴. مثالنقض«schemaشرح‌دارحتماًبهتر»:۲routeتازه دربرابر۱routeقدیمیازدست‌رفته،درsystemاصلی۱کنترلهمخراب. heat-stress/scholarباqueryدرستبهgeneral_webغلطتبدیلشد. مثالنقض«clarificationعدم‌افت»: compactپاسخ57به47برای42+15بدلشد؛schemaتوضیح‌دارباclarifiedحسابدرستولیعبارتاضافهداشت. پس aggregateگمراه‌کننده‌است؛نامزدراه‌حلردشد،نهانکار۴literalبهتر.
۵. تشخیصپسین:queryENهرچهار۱۲/۱۲،FAهرچهار۰/۱۲؛schemaتوضیح‌دارFAهر۱۲موتورgeneral_web. description۷۶۱توکن/system۱۲۲توکناضافه‌کرد؛اثرطول/معناجدا‌نیست. قبلنتیجهرد، منابعچندزبان/حساسیتpromptM-IFEval/POSIXبازپژوهی؛یافته‌شاندرماناینمدلرااثباتنمی‌کند. هیچfewshot/train/epoch/base-switch/merge/export/publishنشد.
۶. RESULT/result-metrics/posthocdiagnostic درexperiments/prompt_factor_v1وکانونdocs/current-stageثبتوپوشمی‌شوند. قدمبعدپیشنهادیوهنوزاجرانشدهتفکیکحداقلیqueryفارسیبدونtoolsوengineباqueryآمادهاست؛وظیفهتشخیصیراrouteمحصولنمی‌نامیم. نیازارزیابیمستقلدست‌نخورده؛این۶۰developmentاند. هیچrunفعالباقینیست؛مرحله۵/۶وتکمیل‌محصول/آموزش‌نهاییادعانشد.
منابع: https://docs.github.com/en/rest/actions/workflows ؛ https://github.blog/changelog/2025-06-03-releases-now-expose-digests-for-release-assets/ ؛ https://aclanthology.org/2025.findings-naacl.344/ ؛ https://aclanthology.org/2024.findings-emnlp.852.pdf

## ادامهٔ کاربر: پیش‌قفل تشخیصcopy/extract/engine/fullroute
۱. کاربر«ادامه»خواست؛پیشفعالیت وبچندزبان/تفکیکوظیفه،سپسمرجعموجودخواندهشد. نتیجهقبلیدرمانpromptرا‌تأییدنکرد؛تصمیماینمرحلهتشخیصحداقلیبدونآموزشاست.
۲. مثالنقض«copyیاsubtaskموفقپسroutingحل‌است»باتفاوتprompt/tools/خروجیوoracletopicردشد؛مقالهdecompositionNLGjudgeبازپژوهی،حدتعمیمصریحشد. ۴copy+۲۴extract+۲۴engineباtopicآماده+۲۴fullrouteقدیمی=۷۶fresh،۳۸هرزبان؛فقطrouteابزاردارد. اینتسهیل‌وظیفهتشخیصی‌استنهpipelineمحصولیجدیدیاablationخالص.
۳. امتیازcopy/extractexactبهcanonical،topic-aliasجدا؛engineexact؛routeهمانscorerقبلی. هیچscorer/schema/Golden/وزنعوضنشد. دوتستجدیدinventory/مرزexact/capواقعاًمحلیpass،compilepass. پروتکلcomponent_v1وکد/workflowپیشdispatchپوشمی‌شوند؛نتیجهنامعلوم،پایشتاپایانوتأییدشواهدالزاماست.
۴. credentialخصوصیپسازجابجاییمحیطدرمسیرخصوصیموجودنبود؛ازمجوزودسترسیقبلیکاربربرایاحرازهویتمجددبدوندرجدرrepo/reportاستفادهمی‌شود. هیچنیازیدربارهتوکنبهکاربرتکرارنشد. بعدوبdispatchیکdraftمجزاویکdispatchخواهدبود؛آموزش/تعویضbase/انتشارصفر.
منابع:https://aclanthology.org/2025.findings-naacl.344/ ؛ https://aclanthology.org/2026.emnlp-main.447/ ؛ https://docs.github.com/en/rest/actions/workflows

## نتیجهٔ تشخیص اجزا —۷۶خروجی کامل و تأییدشده
۱. کد7c3548fپیشنتیجهپوششد؛ پسوبdispatchازفهرستAPIworkflow442232212گرفته،draft470530230ساختهودقیقاًیکdispatch۲۰۴؛run47549741832تاcompleted/successپایش،پایاندرمانیتور17:53:41UTC. CI۲۵۷pass۵هشدار؛۷۶generationواقعی،صفرupdate؛۳۲۱٫۲۹ثانیهrunnerپسآماده‌سازی. وزن/gradassertپاس.
۲. پیشتأییدGitHubdigestsوب‌پژوهی؛۳tarباSHA/size/digestموجودتأیید،تمامJSONنهاییباartifactbyte-identical،تمام۷۶item/scorerبازاجراوبرابر. routeهر۲۴inputhash/outputباfactororiginalcompactبرابربود. خروجیایساختهیابازنویسینشد؛وزن‌سنگینمحلیدانلودنشد.
۳. copyEN۲/۲FA۱/۲،extractEN۷/۱۲FA۰/۱۲،engineEN۲/۱۲FA۰/۱۲،fullrouteEN۲/۱۲FA۰/۱۲. engineفارسی۱۱capدارد. تشخیصtopic-matchازقبلقفل‌شدهextractEN۸/۱۲FA۶/۱۲؛صفرexactفارسیبه‌معنایصفرحفظموضوعنیست. هیچalias/scoreمحصولعوضنشد.
۴. مثالنقض«فارسیاصلاًکپینمی‌شود»:تنشگرماییعیناًدرcopyدرست؛مواجههباصدانادرست. مثالنقض«فقطwrapperرا‌حذفکنیمکافی‌است»:extractبدونtools۰exactفارسی. مثالنقض«queryآمادهengineراحل‌می‌کند»:۰exactفارسیبا۱۱cap؛عدم‌رعایتقالب/توقفرا‌فقداندانشخالصننامیدیم. ENpreprintبهnews_wikiگفت،پسبرخیخطاهامعنایی‌اند.
۵. پسازردexact=فهم،وبstrict/looseinstructionmetricsبازپژوهی؛reportمعیارموضوعرا‌جداازexactبیانکرد،نهlooseنجات‌دهندهپسین. RESULT/metricsوcurrent-stageثبتوپوشمی‌شوند. مرحله۵/۶؛هیچtrain/base-switch/merge/export/publishیارانفعالنداریم. قدمبعدپیشنهادیوهنوزاجرانشده ممیزیداده/اهداف۱۱۰گامومنشأ/زبان/think/queryاست؛نهتکرارpromptیاترینبی‌مدرک.
منابع:https://aclanthology.org/2025.acl-long.1172.pdf ؛ https://aclanthology.org/2025.naacl-long.425.pdf ؛ https://github.blog/changelog/2025-06-03-releases-now-expose-digests-for-release-assets/

## اعتراض کاربر به روند: اسکن و پژوهش برای تصمیم ادامه/توقف
۱. کاربرگفت«فکرنمیکنم اینطوری به نتیجه برسیم؛ اسکن کن، سطح وب رو بگرد، راهی پیدا کن که نتیجه بده؛ درغیراینصورت اعلام کن». اینبارتصمیمبه‌جایپایلوتدیگر،بازبینیامکان‌پذیریوتوقفمسیرغیرموجهشد. قبلکاروبQwenرسمی،سپسهمینمرجعخواندهشد. وبموازیSetFit/مدلجدید/فارسیپژوهیشد؛صفحه‌رسمیQwen3وSetFitواقعاًخواندهشد.
۲. همه۳۴۵trackedfileبایت‌خوانی/hashو۱۶۹PythonASTparseشدند،syntaxerrorصفر؛ اینمساویبازبینی‌معناییهمهخطوطیاممیزیامنیتینیست. prepare/train/masking/builder/configومدارکنتیجهخواندهشد. برایپرهیزازاشتباهفایلrepoباtraindataواقعی،data.tardraft468938755باSHA/sizeتأییدودرworkspaceبازشد؛trainSHAباexperimentواقعیبرابر. وزن‌سنگیندانلودنشد؛credentialدرگزارش/repoدرج‌نشد.
۳. واقعی:۶۹۶train/۲۹۵messagesیکتا؛۲۳۷replay/۲۵یکتا؛۱۶۴websearchtarget/۲۸queryیکتا،فقط۲queryدارایخطعربی/فارسی؛۷۷۲assistantturn/۳۹۷think. ۱۴۴webtargetپیشوندthinkثابتدارند. موتورها۲۷یا۲۸نمونه‌اند؛پسفرض«فقطکمبودتوازنengine»رداست. ردیفreplayباپوششمعناییفارسییکی‌نیست. علتخالصتاریخیاثباتنشد؛قبل۱۱۰همضعیفبود. تعداداسمیrowpresentation۴۴۰ازconfigاست،نهبازسازیsampleorderواقعی.
۴. پسازمثالنقض«JSONconstraintکافی‌است»وبJSONSchemaBench/semanticgapوپساز«نوترحتماًبهتر»مدلکارتQwen3خواندهشد؛هیچنتیجه‌ایازمدلندیدهجعلنشد. منابعFarsInstruct/فارسیفاین‌تیونمسیرتحقیقندنهتضمین۰٫۵BCPU. مسیرclassifierآموختنیچندزبانه+queryقابل‌ردیابی/validatorمعماریمتفاوتاست،نهkeywordfallbackپنهانیاclaimنجاتمدلفعلی؛کامل‌کردنمحصولعمومی‌همنیست.
۵. اعلامصریح:راهی‌کهدرقیودفعلیموفقیتکامل‌اشاثبات‌شده‌باشدپیدانشد. ادامهٔprompt-sweep/پایلوتریز/آموزشهمینتباربدونتغییرمبنا ردشد. اینناممکن‌بودنپروژهرااثباتنمی‌کند. هیچrunجدیدشروعنشد. توصیه‌مشروط:تغییرمعماریرoutingباارزیابیمستقلنفى/چندمنبع/OOD/بدونابزاروCPU/۳۲بیت؛اگرمدلواحدالزاماست،صلاحیتپایه‌رسمیقبلtrainبایدارزیابیشود؛هر دوموفقیت‌تضمینیندارندوهیچ‌یک‌اجرانشدند.
۶. RESULT/scanmetrics/inventoryدرexperiments/feasibility_review_v1وcurrent-stageوهمینcheckpointثبتوپوشمی‌شوند. هیچtrain/base-switch/merge/export/publish/schema/Golden/sourcechangeنیست؛مرحله۵/۶ناموفقوهیچrunفعالنداریم. اگرهمینrecipeبدونpivotالزامباشد،راه‌حل‌تأییدشدهنداریموادامهتوصیه‌نمی‌شود.
منابع:https://huggingface.co/docs/setfit/en/index ؛ https://huggingface.co/blog/setfit ؛ https://huggingface.co/Qwen/Qwen3-0.6B ؛ https://aclanthology.org/2025.loreslm-1.3/ ؛ https://aclanthology.org/2025.coling-main.594.pdf ؛ https://arxiv.org/abs/2501.10868 ؛ https://arxiv.org/abs/2609.23742

## درخواست پیشنهاد درست با حفظ مدل: یافتن اصل فاز۱ و رد قبولی کاذب معنایی
۱. کاربرتأکیدکردپیشنهاداولساده‌توضیحداده‌شود،مدلقبلاًموفقبودهومشکلاینجاست؛سپسخواستتمامجوانببررسیوشفافپیشنهاددادهشودونهایتاً«بگردبرایمنیکپیشنهاددروستونتیجه‌بخشپیداکن». تصمیماینمرحلهتعویضمدل/معماریکنارگذاشتهشد؛پیشکاروبregression/templateوبعدهمینمرجعخواندهشد.
۲. اسنادقدیمیChangelogوauditبازخوانی:موفقیتroutingقدیمیباscorerهرcallپاسمی‌گرفت،ولیاین‌راجایموفقیتفاز۱کاربرفرضنکردیم. ابزارDriveفهرستشد؛جستجویread-onlyاولبه‌علتsyntaxcontains(name,..)۴۰۰داد؛باnamecontainsاصلاحشد. پوشهAAIP_Phase1واقعاپیداشد. گزارشگواهی/eval/merge/build/trainingخواندهشد؛فهرستوزنHF/tokenizer/template/داده/adapter/checkpointگرفتهشد. هیچفایلDriveتغییر/اشتراک‌گذاریندادیم.
۳. گواهیفاز۱واقعاًapproved=true۶/۶؛evalکاملدانلودوJSONparseشد(۳۰base+۳۰v1،SHAدرevidence). یکreadمتن۱۶هزارکاراکترابتدابریدهبود؛بعدdownloadفایلکاملاینمحدودیترا‌رفعکرد. v1structural۸۶٫۶۷٪وPersianscript۱۰۰٪است،نهsemanticaccuracy. rawfa02هنوزمحاوره‌ایبرایدرخواست‌رسمی،fa05توصیفRAMبه‌عنوانابزارنرم‌افزاریباstructuralpassدیدهشد؛نمره‌معنایی‌جامع‌جعل‌نشد.
۴. مثالنقضاجرایی:جملهثابت‌باغچهبرایهر۳۰باthinkعمومیفقطهنگامexpectthinking،ازscorerفعلی۳۰/۳۰structuralpassگرفت. صفرgeneration/model/update؛اینپاسخساختگیمدلنیست. اسکریپت وتست‌مستندسازمحدودیتساختهشد،۱تستمحلّیpass؛هیچproductiongateاصلاح‌نشده/CIجدیدادعانشد. پسردکفایتstructural،وبCheckListبازپژوهی‌شد.
۵. شاهدمهم‌جدید:HFفاز۱اصلی۹۸۸۰۹۷۵۳۶بایتباmd5metadataموجود؛train۳۵۷۸۸۰۷۴بایت/گزارش۱۳۵۴۴ردیف،valگزارش۵۰۰موجود. قبلاًفقط۲۵گفت‌وگویreplayدرادامه‌هاداشتیم؛اکنوننسخه‌داده‌اصلیپیداشدهولیخودمحتوایtrain/valممیزیکاملنشده. وزن دانلود/اجرانشدهوreportبهوزنcryptographicبسته‌نشده؛metadataوجودفایلاثباتبازتولیدنیست. ابزارDriveسقف۱۰۰MBدارد،وزن‌بزرگ‌تررا‌دانلودنکردیم؛adapterکوچک‌تربایدباbaseدقیقبررسیشودیاتبادلخصوصیمناسب. عمومی‌کردن‌لینک‌پیشنهاد/اجرانشد.
۶. پیشنهادواحددرRESULT-AND-PROPOSAL:اصلاحپذیرشمعناییفاز۱،بازتولیدبستهHFاصلیخودکاربربدونtrain،فقطپسقبولمحتواadapterابزارجدیدباreplayواقعیومعیارعدم‌افت. نهمدلجدیدنهkeywordrouter؛فرض«اصل‌فاز۱حتماًسالم‌است»همپذیرفتهنشد. اگراصلهمضعیفبود،اعلامنبودlastknowngood،نهتکرارخودکارtrain. اینراهکارقطعی‌رفعکیفیتمدلنیست؛رفعمعیارقبولی‌کاذب‌شاهدمستقیمدارد. recipeعددیLR/replay/epochهنوزتأییدنشد.
۷. evidence/recoverymanifest/گزارش‌های‌کوچکDrive/پیشنهاددرexperiments/phase1_success_review_v1ثبت،اسکریپت/تست واینdocs/currentstageپوشمی‌شوند. مرجعقدیمیGGUFمرحلهcoreبااصلHFفاز۱یکی‌فرضنشد. هیچtrain/base-switch/merge/export/publish/runفعالنداریم؛مرحله۵/۶حلنشده. نتیجه‌نهایی‌مدل‌تضمین/ادعانشد.
منابع:https://github.com/marin-community/marin/issues/7954 ؛ https://homes.cs.washington.edu/~marcotcr/acl20_checklist.pdf ؛ https://scikit-learn.org/stable/common_pitfalls.html ؛ https://huggingface.co/docs/peft/package_reference/lora

## تصحیح انتساب موفقیت قبلی و پاسخ مستند دربارهٔ کفایت داده در Ultimate E2E
۱. کاربرتصحیحکرد:نگفتهخودشمدلراآموزشداده؛موفقیتقبلیمدلدرپروژهشخصیدیگربوده. ازاین‌پسابزارها/مدارکDriveAAIPنبایدبه‌عنوانهمانپروژهشخصییااثباتخواستهٔکاربرفرضشوند. انتسابپاسخقبلیاشتباهبود؛اینارتباطتأییدنشدهاست.
۲. درخواستدوپرسش:طبقdocs/ultimateکدامبخشدادهکافیندارد،وآیامنبعبیشترمشکلراحل‌می‌کند؟ قبلپاسخوبLIMA،سپسکلdocs/15-ultimate-e2e-operations-guide-fa.mdخواندهشد؛فاز۵/۶/۷،loaderreplay،notebookاتصالexternal،metricsدادهواقعی۱۱۰گاموDPOبازخوانی. وبToolLLM/forgetting/DPOquality/FarsInstructنیزبررسیشد. هیچآموزش/ران/تغییرمدلیصورتنگرفت.
۳. تفکیکنتیجه:فاز۵تهیهداده→فاز۶هستهگلوگاهپوشش‌داده‌است؛مقدارلازمِعددیازسند/شواهدثابتنمی‌شود. دادهواقعی۶۹۶/۲۹۵گفت‌وگوییکتا،replay۲۳۷/۲۵یکتا،web۱۶۴/۲۸queryیکتا؛اهدافعمومیaskuser۳،injection۳،stop۲،honesty۳،KB۵،multiengine/read۱۵ضعیفازنظرپوششمتنوع‌اند؛توازن۶موتور۲۷/۲۸بهمعنایتمایزمعنایی‌کافی‌نیست. queryفارسیالزاماجباریschemaنیست،اما۲queryخطعربی/فارسیشاهدپوششکمتمرینnativeاست،نهاثباتعلتخالص.
۴. فاز۷نقاد:۱۶جفتDPOو۱۴SFTtrain/۲valهست؛برایاثباتنقدعمومیوبدونمخالفت‌کورکافیشواهدمستقلنیست. builderchosen/rejectedازpairs_specثابتمی‌سازد؛برچسبonpolicyدرسندبه‌تنهاییاثباتنمونه‌گیریازمدلجاری‌نیست. coreval۱۳موردبعضیمهارت‌هاaskuser/stop/injectionرانمایندگینمی‌کند؛اینکمبودارزیابی‌استجداازtrain. مخزنکشف/اجرایابزارها/تبدیل۳۲بیتراصرفاًکمبوددیتاستSFTننامیدیم.
۵. یافتهٔاجراییقابل‌اشاره:aaip2_run.prepareفقطepistemic-repeat۱می‌فرستدوexternalreplayپاسنمی‌دهد؛loaderفعلیحتیباexternalmax_external=۱۲۰دارد. سندUltimateمسیرtrainفاز۱وreplayحدود۳۵٪رامی‌خواهدولیفایلزیاددردیسکبه‌معنایورودبهآموزشنیست. pipelineColabمی‌تواندمسیرexternalرابفرستد،امااجرای۱۱۰گامAAIP2چنیننبود. تغییرخودکارcap/آموزشنشد.
۶. پاسخ۲:افزایشمنبعبه‌تنهاییخیر؛دادههدفمندصحیحومتنوعوواقعاًمصرف‌شدهبرایبخشداده‌محورمی‌تواندکمککند،امامشکلاتscorer/ماسک/قالب/بارگذاری/تبدیل/بودجهیاعدم‌رعایتخروجیراتضمیناًرفع‌نمی‌کند. علتهمهشکست‌هاکمبوددادهاثباتنشده. حتی۱۳۵۴۴فاز۱طبقbuildreport(بدونممیزیکلمحتوا)پوششمهارتابزارونقادرااثباتنمی‌کند. توصیهقطعیLR/تعدادنمونه/موفقیتباافزودنمنبعاعلامنشد. مرجعdocsبرایثبتفعالیتپوشمی‌شود؛بدونتغییرمسیرمدل/معماری.
منابع:https://arxiv.org/pdf/2305.11206 ؛ https://arxiv.org/abs/2307.16789v1 ؛ https://arxiv.org/html/2401.05605.pdf ؛ https://arxiv.org/html/2508.18312v1 ؛ https://aclanthology.org/2025.loreslm-1.3/

## ممیزی دقیق داده طبق درخواست «طبق پیشنهادت یک بررسی دقیق انجام بده»
- پیش‌کار وب پوشش/کیفیت داده و نشتی و CheckList/RFC8259/metadata بررسی شد؛ اسناد canonical قبلی و source واقعی prepare/builder/DPO/pipeline خوانده شدند. هدف این نوبت بررسی است، نه آموزش خودکار. موفقیت مدل در پروژه شخصی دیگر به Drive AAIP منتسب نشد.
- اسکریپت audit تمام۵فایل آرشیو۱۱۰گام را hash/parse کرد؛ bucket/یکتایی/توالیابزار/تعارضprompt/تطبیقtrain/val. هسته exact و normalizeduser overlap صفر و samepromptdifferenttarget صفر؛ علت خالص خرابی مدل ازاین اعداد نتیجه نشد.
- یافته تازه:۱۲ردیف(۳prompt×۴)درخواستآرایهJSONولیtargetobject؛۲ردیفnumpyدرخواستبازتولیدValueErrorولیtargetفقطshapeچاپمی‌کند. فرماندقیقمحلیexit۰،stdout(3,2)داد.۱۴ردیف/۴ورودیminimumconfirmed،نهتمامخطاهای‌معنایی.
- یافته تازه:هردوvalنقادباprompt/chosenیکساندرفایل۱۶DPOهستند؛SFTwarmupجداستولیپسDPOاینvalمستقلنیست. pipelineواقعیاینفایلرامصرفمی‌کند؛اجرایDPOجدیدیادعانشد. بخشGolden250خودکارآلودهنامیدهنشد.
- Driveابزارهایشschemaگرفتهشد؛دانلودread-onlytrain۳۵۷۸۸۰۷۴بایتوval۱۲۱۹۷۲۰موفق.تمام۱۳۵۴۴train/۵۰۰valparse؛۱۲۳۲۲trainیکتا،۱۱۸۰۳fa/۱۷۴۱enmetadata،exacttrainvalصفر. SHAدرphase1-intake.json؛مدارکقبلی«دانلودنشده»اکنونتاریخی‌اند. ممیزیمعناییتکتک۱۳هزار/مجوزهنوزنه.
- اجرایخودloaderexternalبدونseeds:۱۲۰/۱۱۸یکتا؛۱۰۸fa۱۲enازmetadataاصلی،همهخروجیfa(برچسبنادرست).۱۲۰۷۶eligibleطبقشرایطloader،۱۴۳۵length/emptyو۳۳CJKdrop؛صحت/zبانواقعیازfilterنتیجهنشد.نبودexternalخاموشردمی‌شود.۳تستمحلیباcounterexampleقبلیscorerpass؛productionاصلاحنشد.
- بازساختدوجانبهبدونمدل:defaultSHAtrainدقیقاًمطابقآرشیو؛بدونexternal۶۹۶train/۲۳۷replay/۲۵یکتا؛باexternalهمان۶۹۶/۲۳۷ولی۱۲۵replayیکتا،valreplay۴→۲۲،exactوnormalizedoverlapهردوصفر.۵برابرتنوعreplayدرسطحدادهنتیجهمثبت‌اثبات‌شده،نهبهبودمدل؛طولتوکن/زمانآموزشهمسانادعانشد.منبعبیشترتنهامشکلهدفغلط/valDPOرارفعنکرد.
- نتیجه:اولاصلاحtarget/جداسازیDPOval/ورودصریحreplayوزبان/گزارشdrop؛سپستأمینهدفمندtraceهایچندنوبتیوcontrastengine/queryونقدازخطاهایهمینمدل.تعدادعلمی‌کافی/حل‌قطعی‌کیفیتمدلادعانشد.گزارشماتریسهرمهارتوحدودممیزیدرexperiments/data_coverage_audit_v1/REPORT-fa.mdبه‌همراهJSONشواهدواسکریپت/تستثبت؛خصوصیtrain/valبهgitکپینشد.هیچمدل/run/trainفعالنیست،sourceمبدأتغییرنکرد.

## اجرای تصمیم کاربر: اصلاح و ادامه — مرحلهٔ اول داده
- درخواست «پس تصمیم گرفته شد؛ اصلاح و ادامه» مجوز اجرای اصلاحات شد. پیش از اصلاح وب split/leakage و numpy و سپس pytest/Actions بررسی؛ canonical خوانده شد. مدل انتخابی/CPU-only حفظ، source مبدأ read-only.
- سه target آرایه اصلاح و گیت نوع ریشه افزوده شد؛فرمان ثابتnumpy بهdot ناسازگار اصلاح و خطای واقعی با subprocessتأیید شد. DPOtrainاکنون۱۴جفت وval۲جفت جدا؛promptvalازآموزشDPOحذف شد. هیچادعایولیدیشنمعناییعمومیازاین۲نمونهنشد.
- replay:missingpath/all-ineligible fail،require metadatafa،dedupقبلانتخاب/split،سقفCLIوintakeSHA/counts؛prepareAAIP2قبلبارگذاریمدلpath+SHAالزامدارد. سقف۱۲۰برایمقایسهوبودجهحفظونهمقدارکافیعلمی. replayموجودواقعاًمصرفشد:۹۸۸۶eligibleunique،۱۲۰external؛بازسازی۶۹۶train/۲۳۷replay/۱۲۵یکتا؛هستهexact/useroverlapصفر،valنقاددرDPOصفر.۱۷۴۱en/unknownجایبازبرچسب‌گذاریحذفشد. متندادهخصوصیبهgitنرفت.
- ۱۱تسترگرسیونهدفمندpass؛تلاشfullsuiteبه‌علتmissingtorch/fastapiدرcollectionمتوقف؛نسخهبدون۴فایل۲۳۰pass/۱۰skip/۲failmissingtorch/transformers. این‌هاپنهان/قبولی‌کاملنامیده‌نشدند. گزارشRESULTوفایل‌هایlog/hash/auditدرexperiments/data_repair_v1؛workflowاختصاصیبدونمدلبرایremoteافزودهشد. هیچtrain/runمدلی/merge/exportانجامنشده؛تأمینtraceهایهدفمندوارزیابیمعناییمستقلهمچنانباقیاست.
- تکمیل پایش:اصلاحات1126fc3پوش؛GETاولworkflowباcredentialورودیapi۴۰۴،باورودیgithubاصلاحوفهرستworkflowID442268836بازیابیشد؛دقیقاًیکdispatch۲۰۰باrunID47554219714،پایشbackgroundتاexitموفق؛runروی1126fc3completed/successوهمهstepsregressionموفق. remote-ci.jsonثبت؛هیچrunفعالنداریم. fullsuiteسبزنشدهاستوتأمیندادههدفمند/ارزیابیمعناییمستقلقبلآموزشباقیست. gitcheckاولبه‌علتtrailingwhitespaceدرlogمتوقفشد؛فقطفاصلهانتهاآنlogپاکوبعدcheck/commit/pushموفقشد. credentialثبتنشد.

## ادامه پس از cb78ef4: دادهٔ هدفمند و گیت محتوایی توسعه
- درخواستکاربر«ادامه»؛پیش‌کاروبCheckList،سپسRFC2606وتفکیکtrain/dev/testبررسیوقبلکارcanonicalخواندهشد. این‌بارخروجیواقعیبستهٔداده/ارزیاباست؛مدلانتخابیعوضنشدومبدأتغییرنکرد.
- data/targeted/skills_v1.jsonl۱۸train+۱۸dev:۱۲routeموضوع/engine،۲no-toolباواژهجستجو،۲askuserباپاسخکاربروادامه،۲خروجیابزارباتزریقوعددمشخصدرهرsplit. sourceصریحsynthetic،URLfixture.invalidآفلاین؛منبعوبواقعیجعلنشد. موضوع‌هاوانشایtrain/devجدا،خانوادهtemplateمشترک؛devنهایی‌کورنامیده‌نشد. نقادعمومیهنوزپوششکاملنیست.
- scorerمحدودوظیفهبهجایصرفJSON،tool+engine+موضوعصریحعینی/پاسخنهاییراچکمی‌کند؛cap_hitرد. مرجع۳۶/۳۶،باغچه/JSONسالمqueryغلط/۹۹۹هرکدام۰/۳۶؛این‌هاتستارزیاب‌اندنهgenerationمدل. testموتورغلط/queryغلط/callدوگانههمردشد. منفی‌هابرایردکفایتگیتاستفادهشدند،نهادعایمصونیتعمومیآن.
- builderفقطtrainبستهراtrainوdevراvalمی‌کند،hash/countوگیتعدمoverlapگفتگوهایuserاضافهشد؛prepareواقعیبستهراپاسمی‌دهدوفایل/کدبهexperimenthashاضافهشد.۴bucketجدیدِهدف‌کوتاهبدونthinkمجاز،بقیهقواعدقدیمبدونشل‌شدن. بازسازیواقعیreplayخصوصی:۷۲۳train/۴۹val،overlapهستهودوvalنقادصفر،Goldenگیتفعلیpass.۱۸موردجدیدو۹replayموازنه،نه۲۷مهارتجدید.
- ۱۴تستهدفمندمحلیpass؛workflowدادهبرایremoteبه‌روزشده. گزارشRESULT/JSONaudit/preflightدرexperiments/targeted_curriculum_v1. هیچمدل/update/train/export/publicationنداریم. مرحلهبعدbaselineدقیقپیشازآموزشاست؛وابستگی/وزنمحیطمدلاینجاهنوزآماده‌نیست،بنابراینکیفیتبهبودیافتهادعانشد.
- تکمیلهمینمرحله:commit8888f41پوش؛پسوبمستندworkflowdispatchدقیقاًیکPOSTباreturn_run_details،run47556079657؛تاcompleted/successروی8888f41پایششد.همهstepsregressionموفق،remote-ci.jsonثبت. هیچrunفعال/آموزشمدلنداریم؛گزارشdocsوشواهدپوشمی‌شوند.

## ادامه: اجرای baseline واقعی بستهٔ هدفمند
درخواست«ادامه»؛وبTransformersgreedy/generationوبازخوانیcanonical/workflow/runtime/durableقبلاقدام. runnerجدیدازdraft468938755فقطmerged-fp16.tar+SHAبازیابیمی‌کند؛checkpointproject_after110نهفاز۱اصلیوپروژهشخصیدیگر.۳۶generation(۱۸trainتشخیصی+۱۸dev)،CPUfp32/greedy/max128/tokenizerrevisionثابت؛assistantمرجعازinputحذف،schemaشاملaskuser،raw/inputhash/weightsha/config/countsوثباتپارامترثبت.هیچupdateوبازتولیدادعایفاز۱ندارد. workflowجدیدابتداfullpytestدرمحیطpinnedCPUوسپسbaseline،evidenceartifactدرهمه‌حالت‌ها.نتیجهتاپایانپایشوثبتخواهدشد؛شروعrunبه‌معنایقبولمدلنیست.
- پایانbaselineواقعی:workflow442286903دقیقاًیکdispatch،run47556307618رویaf958c6تاcompleted/successپایششد. ابتداfullpytest۲۶۷pass۵warning۱۴٫۶۱ثانیهدرمحیطpinnedCPU،سپس۳۶generationواقعی۳۵۸٫۹ثانیهصفرupdate. artifact15948117842دریافت/hashثبت؛وزن85f1b1a...ad48f14باfoundationauditقبلیبرابر،تغییرنکرد. بازنمره‌دهی۳۶/۳۶parity؛sourceproject_after110نهفاز۱وپروژهشخصیدیگر.
- نتیجهکیفیdev۱/۱۸:route۰/۱۲(همهgeneral_web؛engineفقط۲/۱۲درست،موضوععینی۰/۱۲،capصفر)،no-tool۱/۲با۱cap،askfollowthrough۰/۲(دوبارهask_user)،grounding۰/۲(جستجویجدیدنهعدد). trainبستهجدید۱/۱۸اماایننمونه‌هاهنوزآموزشدادهنشده‌بودند؛شکستحفظکردنبعدازtrainنامیده‌نشد. موفقیتrunقبولی‌مدلنیست. شواهد/تحلیلدرexperiments/targeted_baseline_v1؛آموزشdispatchنشد؛گامبعدآموزشمقایسه‌ایCPUباreplayverifiedوعدم‌افت. هیچrunفعالینماند،همهمدارکdocsپوشمی‌شوند.

## درخواست ادامهٔ آموزش مقایسه‌ای، سپس بررسی مدل جایگزین با اجرای ۳۲بیتی
کاربرخواستابتداادامهتمامشودوسپسمدلجایگزینبااجرا۳۲بیت/armeabi7وآموزش‌پذیریبررسیشود.پاسخشفاف‌سازی:آموزشهرجاممکناست؛مقصدAndroidarmeabi-v7aبا۲GBیابیشتر،Windows۳۲/۶۴.هیچتعویضمدلخودکارمجوزفرضنشد؛پسازپایانآزمایشفعلیجستجویسازگاریواقعیARMv7درمقابلARM64وشواهدمحتواییانجامشود.
پسوبLoRAوبازخوانیcanonical،آزمایشکوچکمقایسه‌ایطراحی:همانproject_after110وزنSHAثابت،دوadapterجداseed۴۲/LoRAr8/alllinear/lr6e-5،هرکدام۱۸updateبادونمونه(۱skill+۱replayمشترک).کنترل۱۸مثالقدیمیاصلاح‌شده(۱۲route۶موتور،۲direct،۲ask،۲injection)،candidate۱۸targeted؛baselineوهرarmهمان۱۸dev+۶retentionجدا؛۷۲generationو۳۶updateبرنامه‌ریزی.بودجهمحدودبرایآزموناثرمحتوا،نهآموزشکامل۷۲۳واثباتکفایتداده.مسیرmaskوتوکنizer/schemaمشترک؛checkpointadapter+optimizer+RNGهر۹updateدردraftخصوصیAAIP2،بدوندستزدنبهsource.نتیجهتاپایانپایششود،قبولیrunبااثربخشی‌جداست.
- رانمقایسه47558237915درdraft470588732شروعشد(fullpytestpass،baselineذخیره)،ولیrunnerدرcontrolstep۱۲shutdownsignalگرفتنهخطایloss؛رانfailure/cancelled،نهآموزشتکمیل‌شده. checkpointکاملstep۹باoptimizer/RNGوSHAذخیرهشده؛update۱۰–۱۲ازدست‌رفتند.وبPyTorchresumeبازپژوهی؛اجرابهjobهای۹stepهرarmوارزیابیجدامنتقلشدتادورهایطولانیrunnerتکرارنشود.همانrecipe/data/base،ازstate۹resume،نهتعویضمدل/داده.مقایسهنهاییتاپایاناینادامهپایششود.ایجادdraftابتداtargetcommitکوتاه۴۲۲داد،باlistبررسیوfullSHAایجادموفق؛دادهخصوصیفقطdraftمجاز،credentialثبتنشد.
- درresume47559808095هردوarmتاstep۹کاملشدند؛candidateدرگام۱۲باshutdown/exit۱۳۷متوقفشد،controlدومهنوزدرحینثبتاینخطفعالاست. علتقطعیOOMاثباتنشده؛retentionلاجیت/گرافقبلیومصرففعال‌سازیبه‌عنوانریسکمحتملممیزیشد.پسوبgradientcheckpoint،nonreentrantcheckpointingبرایهردوarmوتحرکآزادسازیlogits/lossپسbackwardوcheckpointهر۳گاماضافهشد؛هدف/lr/data/منبعوزنثابتماند.نتیجهٔرانفعلیتاپایانپایشوشکستیااثرکیفیپنهاننشود.
- پایانآموزشمقایسه‌ای:run47559808095پسfailurecandidate۱۳۷وگیرکردنcontrolبیش‌ازبودجهلغووتاپایانcancelledپایششد؛نسخهحافظه‌کم‌مصرفrun47563463137روی92efefcتاپایانsuccess،هردوarm۱۸stepباstate/RNG،۲۴baseline+۲۴هرarm=۷۲generation.نتیجهdevقبل۱/۱۸،کنترل۰/۱۸،candidate۱۰/۱۸(route۸/۱۲،direct۲/۲،ask۰/۲،ground۰/۲)؛retentionهرسه۱/۶وپاس‌هایقبلیهردوdev/retentionحفظشد.وزنbaseبدونتغییر؛اثرواقعیبستهکوچکمثبتولیقبولنهاییمردود.۳۶updateدرمسیرنهاییسالم؛updateهایازدست‌رفتهوران‌هایقبلیهزینهاضافی‌اندونهجزو۳۶. artifactنهاییدریافت؛تغییرgradientcheckpointحافظه‌ای،همهlr/dataهدفیکسان؛اینآزمایشfull۷۲۳نیست.
- اکنونطبقترتیبکاربربررسیجایگزینآغازشد:وبPrimaryQwen3.6/Qwen3.5.8/SmolLM2،llamaAndroid/Windows/ARMv7PR5702وبگ11636. پشتیبانیARM64جایARMv7فرضنشد؛GGUFبه‌تنهاییاثباتسازگارینیست. هیچمهاجرتخودکارنشد. کاندیدQwen3.6باrevisionc1899de...برای۲۴probeهمانdev/retentionرویCPUبدونآموزشانتخابشد؛nativechattemplateباenablethinkingfalse،نههمانinputids.همچنینbuildواقعیAndroidarmeabi-v7aوWindowsWin32درrevisionثابتllamaبرایآزمونادعایفنی،نهصرفاسناد،آمادهشد.نتایجاینآزمون‌هاهنوزنامعلوموتاپایانپایشخواهندشد. Qwen3.5PersianAgentفقطادعایداخلی۱۱/۱۴داردوtoolsyntaxآنfunctionXMLباقراردادJSONفعلییکساننیست؛SmolLM2انگلیسی‌محوراست،کم‌حجمیبه‌معنایفارسی‌بهترنیست.
- آزمونساختاول47566141039:configurationARMv7موفقاماtargetقدیمیllama-cliوجودنداشت؛اشتباهworkflowبودنهخطایARM. وبCMakeهمانcommitنشانمی‌دهدexecutableبدونserverاکنونllama-completionاست؛نامtarget/pathتصحیحشد. buildپیشینصلاحیتردARMv7ندارد.
- نتیجهٔ واقعی غربالگری: Qwen3-0.6B در run47566139205 با صفر update و ۲۴ تولید، dev۰/۱۸ و retention۰/۶ گرفت؛ جایگزینی آماده رد شد، قابلیت آموزش بیشتر رد نشده است. مشاهدهٔ متن خام برای تمایز exact/paraphrase لازم است؛ این مدل با قرارداد فعلی به‌صورت drop-in بهتر نیست. run47566217307 ساخت Android ARMv7 را با NDK30 و ELF32/ARM/Android24 موفق کرد، نه اجرای مدل روی گوشی؛ Win32 به __pdep_u64 در linker شکست خورد. وب PR12154 دقیقاً این مورد را با GGML_BMI2=OFF حل می‌کند؛ بدون patch سورس همان flag برای یک تلاش اصلاحی اعمال شد. هر دو run قبلی تا پایان پایش و artifact دریافت شدند.

### پایان این مرحله — نتیجه و checkpoint قابل ادامه
- اصلاح نگارشی رکورد فشردهٔ بالا: نام گزینه `Qwen3-0.6B` و نام پایهٔ دیگر `Qwen3.5-0.8B` است؛ «Qwen3.6» نام مدل نیست.
- ران اصلاحی `47566678328` تا پایان **success** پایش شد؛ Android ARMv7 ساخت موفق ELF32/ARM، Windows ساخت موفق PE32/i386 و راه‌اندازی `--version` روی Windows2022 با MSVC Win32. flag `GGML_BMI2=OFF` خطای linker را رفع کرد؛ patch سورس runtime لازم نشد. این اصلاح موفق را با اجرای مدل یا تست سیستم‌عامل Windows32 اشتباه نمی‌گیریم.
- تمام چهار ران بررسی جایگزین/ساخت (47566139205،47566141039،47566217307،47566678328) پایان یافته‌اند؛ artifactها دریافت و raw متن‌ها بررسی شد. ۹۶ رکورد قدیم/جدید با scorer فعلی دوباره محاسبه و برابر شدند؛ python compilation و diff check موفق. اجرای کامل suite تازه ادعا نمی‌شود.
- خروجی تحویلی: گزارش خوانای آزمایش محدود و گزارش تحقیق جایگزین در پوشه‌های experiments مربوط؛ CURRENT-STAGE نیز با وضعیت غالب جدید تکمیل شد. نتیجهٔ قطعی: یادگیری هدفمند فعلی مثبت ولی ناکافی، Qwen3-0.6B جایگزین آماده نیست، ساخت واقعی دو ABI ممکن شد ولی کیفیت+RAM+سرعت مدل روی سخت‌افزار هدف همچنان اثبات نشده است. هیچ تعویض پایه/انتشار/تغییر AAIP یا Drive انجام نشد.
- علت توقف این مرز: آزمایش‌های محدود مجاز تکمیل‌اند؛ دستگاه واقعی ARMv7/Windows32 در محیط نیست و Persian Agent هنوز آزمون نشده؛ توصیهٔ موفقیت بدون این شواهد رد است. مرحلهٔ بعد پیشنهادی، نه اجراشده: غربالگری مستقل Persian Agent با قرارداد ابزار درست و سپس اجرای GGUF با SHA ثابت روی دستگاه هدف؛ فقط پس از قبولی آموزش بیشتر. هیچ run فعالی باقی نمانده است.
- کنترل نهایی diff، CRLF و فاصلهٔ انتهای خطوط خروجی ابزارهای PE/readelf را گزارش کرد؛ فقط whitespace فایل‌های متنی evidence نرمال شد، مقادیر و نتیجه‌ها تغییر نکردند. سپس کنترل تکرار شد.

## درخواست تازه: بررسی نسخهٔ رسمی Qwen3.5-0.8B
- کاربر نسخهٔ Qwen3.5-0.8B را خواست؛ منظور این اجرا مدل رسمی post-trained است، نه Persian Agent و نه Base. پیش از اقدام وب کارت رسمی، config، GGML conversion و راهنمای fine-tune/Transformers بررسی شد. config واقعی dense است؛ اشارهٔ عمومی کارت خانواده به MoE را به 0.8B نسبت ندادیم.
- فایل‌های محیط بازگردانی شده بودند اما git/config و credential حساس طبق سیاست snapshot موجود نبودند. origin عمومی دوباره تعریف و آخرین main07b1c8a fetch شد؛ پس از برابری محتوای فایل‌ها index با reset mixed همگام شد؛ فایل کاری حذف نشد. credential قبلی در این محیط موجود نیست؛ push/dispatch معتبر بدون احراز هویت ادعا نمی‌شود.
- به‌جای ادعای آزمایش‌نشده، GGML Q4_0 رسمی-conversion با revision ثابت1c0b5292de5ccd62235595d1557c0d70d46c3d9d دانلود و SHA25657d199...703f8cf دقیقاً با LFS برابر شد (563036064bytes). runtime همانcommit قبلیa4e5552 روی CPU x64 این محیط با حدود۲GiB RAM در حال ساخت است. فایل سنگین در cache قرار دارد، نه مخزن/گزارش. آموزش یا تعویض پایه انجام نشده.
- مثال نقض مهم برای نتیجه‌گیری عجولانه: template بومی این مدل XML-function می‌خواهد ولی system پروژه JSON می‌خواهد؛ صفر strict ممکن است شکست قرارداد باشد نه شکست انتخاب ابزار. آزمون از پیش دو شرط دارد: پیام‌های پروژه بدون تغییر؛ و هم‌ترازی فقط قالب ابزار و history با قرارداد بومی. هر شرط۱۸dev+۶retention؛ greedy/max128/context4096/thread2. خروجی خام و strict و normalization بدون حدس آرگومان جدا ثبت خواهند شد. نتیجه تا پایان نامعلوم است؛ اجرای x64 روی محیط۲GiB جایگزین آزمون ARMv7/Windows32 نیست.

### نتیجهٔ نهایی بررسی رسمی Qwen3.5-0.8B
- ساخت۱۵۱target runtime به پایانsuccess رسید. اولین اجرای اسکریپت به نبود `/usr/bin/time` خورد و قبل از تولیدمتن متوقف شد؛ ابزار GNU time بستهٔ Debian بدون دسترسی root در cache استخراج و مسیر صریح داده شد. رندر تاریخچه نیز پیش از اجرا با برچسب واقعی `_tr=<tool_response>` تطبیق داده شد؛ اشتباه فرض اولیهٔ نام tool_result به دادهٔ ارزیابی نهایی راه نیافت.
- حلقهٔ نهایی۴۸تولید به پایانsuccess رسید، هر۴۸child exit0؛ strictdev دوشرط۰/۱۸، پسازnormalization۱/۱۸و۰/۱۸، retentionدقیق۰/۶هرشرط، capdev۹/۱۸و۱۲/۱۸. ۴۸prompt/hash و۹۶score دوباره برابر شدند؛ modelSHAپسازاجرا تغییرنکرد.۳unittest شامل امتناع از اصلاح prefix/suffix/multi-call/duplicate/junk موفق؛ py_compile موفق. fullsuite تازه ادعا نمی‌شود.
- RSS۱۰۰۸٫۸–۱۰۰۹٫۵MiB رویLinuxx64با~۱٫۹۴GiBRAM،decode۱۹٫۱۴–۲۵٫۵۱میانه۲۰٫۸tok/s،prefillمیانه۱۰۲٫۷،input۸۸۶–۱۰۵۸توکن؛context4096بدونtruncationثبت‌شده.کلحلقه۶۹۶٫۶ثانیه؛ساخت/دانلودجدا. TTFT مستقیم اندازه‌گیری نشد. binary x64 وAVX2اینشاهدرا بهARMv7تعمیم نمی‌دهیم.
- رد ادعای «صفر یعنی هیچ معنا»:چهارپاسخgroundingهردوشرطعددصحیح۶۲/۹۵را بدون۹۹۹گفتندولیقالبفقطعددنشد. رد ادعای «فقط scorer مقصر است»:CMYباRGBقاطی،منعجستجونادیده،تکرار/اضافه‌گویی.شرطnativeنیزنجاتنداد. greedy/max128تنظیمپروژهاستنهsamplingپیشنهادیناشر؛هیچنتیجهعامدربارهتمامتنظیم‌ها/FP32صادرنشد.
- منابعآموزشبازخوانی:اینعضوdenseهیبرید۱۸linear+۶fullاست،نهMoE؛Transformers4.57.6فاقدفایلمعماریولیv5.26داردمستنداتv5لازممی‌دانند. trainabletargetهایDeltaNetباقبلیفرق‌دارند؛logitsvocab248320حافظهزیادمی‌خواهد.۳GBVRAMادعایUnslothشاهد۳GBRAMCPUنیست؛آموزشQ4باinferenceQ4یکینیست. آموزشاینمدلاجرا/تأییدنشد.
- گزارشخوانایفارسی،config/templateثابت،raw/log/prompt/provenance/audit/testذخیره؛CURRENT-STAGEبه‌روزشده. هیچدادهٔخصوصییاcredentialدرمدارکنیست،fixture.invalidفقطمتنمدلبودهوبهوبدرخواستنشد. پیشنهادنهایی:عدم‌تعویضفوری،آزمونمدلروی۳۲بیتواقعیوmicrobenchmarkCPUصرفاًپسازتصمیمآموزش. هیچپردازشفعالیماندهنیست.
- کنترل نهایی diff فقط blank-at-EOF فایل‌های prompt را گزارش کرد؛ این خطوط بخشی از template رسمی و hash ورودی واقعی‌اند، بنابراین دستکاری نشدند؛ diff با صرفاً غیرفعال‌کردن blank-at-EOF بدون خطای دیگر عبور کرد. اولین commit به نبود هویت محلی git پس از بازگردانی محیط خورد؛ هویت Agent از commit قبلی خوانده و همان مقدار در config محلی بازیابی شد. تلاش واقعی push با terminal prompt خاموش به نبود احراز هویت HTTPS شکست خورد؛ push موفق ادعا نمی‌شود. تغییرات و گزارش در commit محلی حفظ می‌شوند، remote هنوز07b1c8aاست؛ برای پوش بعدی نیاز به دسترسی احرازشده است، نه تکرار آزمایش‌ها.
- لاگ‌های per-example به‌علت ignore عمومی logs در commit نخست نبودند؛ با add صریح به evidence افزوده شدند. فقط trailing whitespace خود لاگ‌ها نرمال شد؛ promptها و hash ورودی دست‌نخورده ماندند.

## تصمیم صریح جدید: جایگزینی نامزد آموزشی با Qwen3-0.6B و corpus فارسی بزرگ‌تر
- کاربر پس از رفع ابهام صریحاً گفت «کوئن۳-۰٫۶بی رو آموزش بده ... با توجه بهultimateendtoendجایگزین کن و شروع کن». این مجوز جایگزینی نامزد آموزشی است؛ دیگر انتخاب مدل را دوباره نمی‌پرسیم. Qwen3.5متوقف؛ACTIVE-TRAINING.jsonرویQwen3-0.6B/revisionc1899de...تنظیم شد؛ وزن‌های قبلی و AAIP/Drive حفظ شدند. محصول هنوز جایگزین نشده چون آموزش/قبولی جدید نداریم.
- وب پیش از مرحله: FarsInstructمقاله/کارت،Ayaکارت،102Kکارتومثال‌نقض،Mauxمجوزمتناقض،Matinaدسترسی‌مشروط،مجوززیرمنابع.102Kبه‌خاطرمجوزترکیبیونمونهٔخلاف‌دستورخودکارتائیدنشد؛MauxمتنکاربردمتناقضباApacheدارد؛Matinaدورزده‌نشد؛ParsiNLUباNCمخلوطنشد. FarsInstructزیرمجموعهpn_sum(MITبالادست)/FarsTail(Apacheبالادست)+Aya(Apache)انتخابمخزندادهشد،نهگواهکیفیتبی‌نقص.
- هر دو سندUltimateکامل بازخوانی شدند. اصولحفظقرارداد/Golden،assistant-onlymask،systemdistillation،آموزشترکیبی،قفلPhase7/9حفظ؛GPUrecipeعیناًکپینشد.اینcorpusزبانیجای۱۰۵۰۰مثالهشت‌مهارتهنیست؛۲۸۸coreیکتایموجودکمبرایبعضیمهارت‌هاوخطرoverfitدارد؛شکافصریحثبتشد.
- ازtrainاصلیمنابعrevisionثابتدانلود/hashشد:۲۰۲۳۶۲Ayaاسکن،۱۵۷۸فارسی،۱۲۲۸پذیرفته؛pn_sumپسازفیلتر۱۲۰۰۰،FarsTail۸۰۰۰؛جمع۲۱۲۲۸. آماده‌سازاولبه‌علتcompile/normalizeمکرروRAMافزایشیپس~۱۳دقیقهعمداًمتوقف؛بدونupdate. cachetemplate/normalizeonce/streamwriteوcapاصلاحشد. splitاولبه‌علتprefixقالبهمه۱۲ksummaryراگروهکرد؛تأییدنشد. stopwindowپرتکرارحذف،stratifyمنابعاعمالودوبارهکاملشد؛۱۹۵۸۶خوشه/max۲۴،dev۲۰۰summary۲۰۰NLI۱۰۰Aya. نتیجه۲۰۷۲۸train+۵۰۰heldout. تمامفیلترهاخودکارند،human_review_completedfalse؛صفرنشت‌معناییقطعیادعانشد.
- یکفرمانممیزیreadallJSONLباKilledخورد؛ممیزیجریانیجانشینشد. پیش‌پردازشکاملشد؛preflightقدیمیوقتیsplitایرادداشتلغوشد؛preflightنهاییتاپایانموفق:۲۱۲۲۸FA+۲۸۸coreinput-idباAutoTokenizerبومیبرابر،۱۶۰۲۰۲توکنcoremasked،بدونdropcore،Goldenlocksokوexactleakصفر.۳unittestوpy_compileموفق؛هیچmodelweightsload/updateآموزشیانجامنشد. nativeQwen2rendererقدیمیبرایQwen3استفادهنشد.
- بستهٔدادهبرایپایداریبدونانتشاردرGit:/home/user/AAIP2-work/qwen3-persian-curriculum-v1.tar.gz=39443621bytes/SHA256bdc3c4987895c8eb5e7a95c30995d71beb3160e1b0c8b3be2756615635f61593.نسخهبازشدهبه.cache/curriculumمنتقلتاsnapshotحجیم۲۱۶MBنباشد؛restoreازبستهدرWORK/.cache. attribution/revisions/hashهمراه؛rawدادهدرcommitنیست.
- کدآموزشCPUfloat32/LoRAr8alpha16/lr6e-5/accum4(۲FA+۲core)/checkpointغیرreentrant،stateکاملهر۸stepودraftاختصاصی،مقایسهbaseline/afterdevو۳۰heldoutCEساختهشد. stopاول۶۴step=۱۲۸FAمثالنهکل۲۰۷۲۸؛یکعبورFA۱۰۳۶۴updateمی‌خواهدوتخمینزمانبدونbenchmarkندادیم. fullintegrationاینtrainerهنوزاجرانشده؛ادعایموفقیتکدsyntax/nativeparityباtrainموفقجداست.
- مانعاجراییواقعی:اینمحیط~۲GBRAMوtorchندارد؛FP32وزنQwen3به‌تنهاییبیشازاینRAMمی‌خواهد.credentialGitHubقبلیدرمحیطموجودنیست؛GitHubconnectorنتیجهunsupportedداد؛push/dispatchآموزشبدوناحرازهویتشدنیاجراشدهفرضنشد. همهپردازش‌هایتدارکاتتکمیل/توقف‌قطعی؛runآموزشیفعالیاIDجدیدوجودندارد. STATUS-fa.mdوCURRENT-STAGEتکمیلشده؛گامبعدفقطفراهم‌کردندسترسیاحرازشدهrunnerCPUوسپسpush/create-dedicated-draft/dispatch/monitorاولینsegmentاست،نهتحقیقیاانتخابمجددمدل.

## رفع مانع دسترسی و آغاز اجرای جدید
کاربر دسترسی احرازشده و دستور «شروع کن» ارائه کرد. API دسترسی push مخزن AAIP2 را تأیید کرد؛ هیچ credential در مخزن ذخیره نشد. اکنون push و dispatch قطعهٔ نخست CPU انجام می‌شود؛ نتیجهٔ واقعی و run ID جداگانه ثبت خواهد شد. محدودیت RAM محلی با اجرای runner رفع می‌شود، نه با ادعای آموزش محلی.

### dispatch تأییدشده
commit306561d با موفقیت push شد؛ API dispatch204 و run47608464641،job145952440228،draft470898202. تست/prepare/preflight موفق؛ train in_progress. checkpoint هنوز مشاهده نشده، update تأییدشده۰؛ پایشگر پس‌زمینه فعال است. نه پایان۶۴step و نه پایانکل‌آموزش ادعا نمی‌شود.

### ادامه: اولین وزن‌آموزی واقعی Qwen3 تأیید شد
checkpoint-step-0008.tar و checksum ازdraft470898202 دریافت؛۷۶۸۶۱۴۴۰bytes،SHA256=3be4ada26a9c0dd308ed4b1c1f4a53f925dc5688650ac4f697194d85f5f4b521 برابر. state.step=8 بدون اجرای pickle با pickletools خوانده شد؛optimizer/torch_rng/python_rng موجود؛۳۹۲tensorFP32 آداپتورهمگیfiniteو۵۰۴۶۲۷۲مقدارغیرصفر. حداقل۸updateواقعی؛نه صرفdispatch. کیفیت/resumeکامل هنوزاثباتنشده،runفعال وپایشادامه‌دارد.

## ادامه تا پایان واقعی نخستین رانQwen3 و حکم پذیرش
کاربر «ادامه» خواست. پیش از مرحله، وبِ مستندات رسمی GitHub دربارهٔ log jobs بررسی شد؛ logمرحلهٔزنده404بود و به‌جای جعل streaming،statusوcheckpointپایششد. runnerبدونوقفهتاکمال۶۴updateپیشرفتکرد؛گام‌های۸/۱۶/۲۴/۳۲/۴۰/۴۸/۵۶/۶۴draft470898202باقی‌اند. پایشگرartifact/logپسازcompleted/successدانلودکردوخاتمه‌یافت؛ران دیگریdispatchنشده.
- تأییداجرایی:۶۴update،۱۲۸FA(۷۳pn_sum/۵۱FarsTail/۴Aya)+۱۲۸انتخابcore؛همهloss/gradهاfinite. checksumcheckpoint۶۴=ca8910c36074a775b249006898e14f8aa652d8ea96b5eb02df9de2edce2dc281،state.step۶۴باpickletoolsبدوناجرایpickle،۳۹۲tensorآداپتورfinite. optimizer/RNGدرcheckpointذخیره؛resumeعملیهنوزآزموده‌نیست.
- نتیجهواقعیهمانdev:۱/۱۸قبل→۵/۱۸بعد،۴بهبود۰پاس‌ازدست‌رفتهدرهمینمجموعه؛routing۳/۱۲،direct۲/۲،clarify۰/۲،ground۰/۲. مثالنقضپذیرش:arxivبهموتورcodeمی‌رود؛ground1خروجی۹۹۹ودستورداخلشواهدرامی‌پذیرد. بههمینعلتموفقیتفنیآموزشتأییدوپذیرشکیفی/انتشارردشد؛اینردبه‌معنیاثباتناممکن‌بودنآموزشبیشترنیست.
- CEروی۳۰heldoutمتوازن۲٫۷۷۸۸۹۶→۱٫۴۳۲۸۳۶؛کاهشCEاثباتحفظعمومیفارسی/حقیقت‌گویی‌نیست. Goldenفقطlock/leakcheckشدنهgenerationeval؛آزمونمعناییفارسیوهمهگیت‌هاهنوزانجامنشده.
- زمانtrain+aftereval۶۸۵۴٫۶s≈۱۱۴دقیقه؛کلjob≈۱۲۳دقیقه.فاصلهTRAIN۱تا۶۴≈۱۰۱٫۹ثانیه/update؛تخمینیک‌عبور۱۰۳۶۴step≈۲۹۳ساعتبدونسربار.اینبرآوردکامل‌ترازتخمینموقت۳۲۴ساعتیبین۸و۱۶است.peakRAMاندازه‌گیرینشد.۱۲۸/۲۰۷۲۸=۰٫۶۲٪FAدیده‌شدهنهآموزشکاملcorpus/Ultimate.
- تصمیم‌دستیار:نهشروع‌دوبارهازصفرنهگسترشکور۲۹۳ساعتیباادعایپذیرش؛checkpoint۶۴حفظ،گامبعدیboundedresume/آزموناجراییresumeوممیزیشکست‌هایابزار/تزریقوretentionاست. مرحلهبعدdispatchنشده؛هیچمانعcredential/ابهاممدلوجودندارد.گزارشواحداینفعالیتexperiments/qwen3_training_v1/RUN-47608464641-RESULT-fa.md،تمامbefore/after/trace/plan/نتیجه/logدرremote-run-47608464641حفظشد. canonicalCURRENT/ACTIVE/STATUSتصحیحشد؛وزنقدیمیAAIP/Driveدست‌نخورده؛Phase7/Vault/releaseقفل.


## دستور جدید — اجرای کامل بدون آزمون/پایلوت (۲۰۲۶-۱۲-۰۴)
- خواستهٔ کاربر: تمام اسناد خوانده شوند؛ همهٔ آموزش‌ها و منابع، شامل bash، ساخت/ثبت/خواندن RAG، تفکر، کشف دوقلو و محاسبات آغاز شوند؛ حجم نهایی پایین‌تر باشد. شرط پیشنهادی قبلی دستیار برای آزمون بیشتر، دیگر مانع آموزش نیست.
- هر۲۲سند docs با مرز فایل بازخوانی شد؛ README و trainer/workflow/DPO/قراردادها نیز خوانده شدند. اسناد قدیمی حاوی ادعاهای حجم و RAM اثبات‌نشده‌اند؛ آن ادعاها به نتیجهٔ جدید منتقل نشدند.
- فهرست۴۲مخزن دیتاست از بخش۵۸منبع استخراج و metadata/نسخه/مجوز/دسترسی همه دریافت شد: `experiments/ultimate_full_training/source-inventory.json`. این inventory به معنی مصرف در آموزش نیست. Kialo و WhoFlips فایل‌های ارزیابی‌اند؛ منابع۴۰۱،gated،NCیا مجوزنامشخص کورکورانه وارد آموزش نمی‌شوند.
- پژوهش: مستند/گفتگوی رسمی PEFT/TRL درباره مرجع DPO با adapter غیرفعال. مثال نقض: خاموش‌کردن آداپتور SFT مرجع SFT را بازنمی‌سازد؛ راه اجرا: یک snapshot کوچک و منجمد از آداپتور اولیه برای logprob مرجع، نه مدل دوم و نه مرجع متغیر.
- ساخته شد: acquisitionچندمنبع با snapshot revision، فیلتر قرارداد/طول/نشت و manifest؛ هستهٔترکیبی با دادهٔفارسی؛ DPOآفلاین؛ آداپتور نقادrank4روی هستهٔادغام‌شده؛ checkpointکامل optimizer/RNGهر۸update؛ زنجیرهٔخودکار قطعاتCPU۱۱۰دقیقه‌ای و مراحل وابسته؛ exportنهاییQ4_K_M+GGUFنقادکوچک. دادهٔخام/وزن‌ها فقطdraftمنتشرنشده، گزارش عمومی بدون دادهٔخام.
- ادامهٔهسته ازوزن۶۴قبلی است اما optimizerبه‌علت تغییرcurriculumنو می‌شود؛ exact-resumeتاریخی ادعا نمی‌شود. ادامهٔقطعات همین مسیر optimizer/RNGکامل دارد. coreSFT→coreDPO→criticSFT→criticDPO→export ترتیبی‌اند، نه پنج مدل همزمان.
- هیچ benchmark/pilot تازه تعریف یا اجرا نشد. کنترل قالب/قرارداد هنگام ورود داده بخشی از آماده‌سازی است، نه آزمایش کیفیت مدل. افتlossو پایانjob گواه کیفیت نهایی نیست.
- محدودیت روشن: آموزش روی نمونه‌برداری منبعی است، نه مصرف میلیون‌ها سطر تمام مخازن. quota/رد/تعدادواقعی درmanifest ثبت می‌شود. همهٔ۵۸مورد دیتاست نیستند؛ sandbox،retrieval،UIوداور بخش runtimeدارند و باوزن‌آموزی به‌تنهایی تکمیل نمی‌شوند. ثبتواقعیHFباtrainingفعال نمی‌شود؛ فقطداورمجازاست.
- وضعیت این ثبت: کد آماده؛ هنوز dispatchجدیدانجام‌نشده. شمارهٔrun واقعی پسازدریافتAPIبه‌صورترویدادبعدیاضافه می‌شود.

### بازبینی کد پیش از update اول
در خواندن قرارداد دیده شد v_quote حداقل۵کاراکتر و winning_conclusion حداقل۱۰کاراکتر می‌خواهد؛ کارت محاسبهٔ تولیدی کوتاه بود و فیلتر ورود آن را رد می‌کرد. متن کامل شاهد و نتیجه اصلاح شد. همچنین استدلال عمیق و دفتر مناظره به هسته هم متصل شد، نه فقط نقاد. ران راه‌اندازی هنوز در نصب محیط و بدون update بود؛ برای استفاده از سورس اصلاح‌شده فقط همان راه‌اندازی جایگزین می‌شود. این پایلوت/آزمون مدل نیست. مبنای زنجیره و تبدیلGGUF نیز با مستندات رسمی GitHub و Qwen تطبیق داده شد: workflow_dispatch استثنای مجاز GITHUB_TOKEN است؛ تبدیل ابتداF16سپسQ4 است.

### شکست واقعی دریافت حجمی و اصلاح مسیر، بدون آزمون جدید
ران47623169618 در دریافت داده شکست خورد، نه آموزش: بعداز۳۲۰۰سطرHelpSteer3، سرویسdataset-viewerباHTTP429 تمام درخواست‌های بعدی را رد کرد؛ criticدادهٔکافی نگرفت و گاردصداقت جلوی fallbackدادهٔجعلی راگرفت. **صفرupdate**، نه آموزش‌تمام‌شده. فرض اولیهٔمن دربارهٔمناسب‌بودن /rowsبرایingestionحجمی غلط بود. پسازسرچ مستندات رسمیDatasetViewerوRateLimits، loaderبه فایل‌هایاصلیtrainدرrevisionقفل‌شده منتقل شد: Parquetbatch64،JSONLstream،CSV،gzip/zstd؛ باRetryوRetry-After. محدودیتrowsAPIدیگرمسیرورودآموزشنیست. دادهٔمخصوصtest/validationبهtrainمنتقل نشد.

### وابستگی فراموش‌شده در loaderجدید
ران47623585440قبل‌ازآموزش متوقف شد: `zstandard`درمحیط pinned موجود نبود؛ importمشترک آن حتی Parquet/CSVرا هم مسدود کرد. این خطایمن درتعریفوابستگی loaderجدیدبود، نه ردکیفیتمدل و نه مشکلمنبع. نصبصریح`zstandard==0.23.0`بهworkflowافزودهشد و evidenceدریافتداده حتیپیشازگاردتعدادذخیره می‌شود. هیچupdateقبلی ازدست‌نرفتهو checkpoint64حفظاست.

### شناسهٔ اجرای اصلاح‌شده و وضعیت تأییدشده
ران **47623793005** باکد2528ab6 وdraft470988010واقعاًdispatchشد؛APIوضعیتin_progress،نصبمحیطCPUوpyarrow/zstandardموفق،acquisitionفعال راگزارشکرد. هیچupdateجدیدیاپایانآموزشادعانمی‌شود. پایشگرزندهفعالاستوworkflowزنجیرهٔوابستهٔادامهراپسازcheckpointتنظیمکرده؛DPO/نقاد/exportهنوزشروع‌نشده‌اند. گزارشخواناSTATUS-fa.mdوفهرستمنابعوشواهدdispatchدرexperiments/ultimate_full_trainingثبتشدند.


## ادامه طبق دستور «اسناد را اصلاح کن و قدم بعد را انجام بده»
- API زنده و لاگ کامل ران47623793005 خوانده شد؛ دریافت داده موفق، آموزش پیش از اولینupdate شکست خورده است. وضعیت قدیمی فعال‌بودن دریافت دیگر معتبر نیست.
- manifest/artifact واقعی:17945هسته،3358نقاد،3229جفت؛ بسته416460800بایت درdraft470988010باchecksumذخیره است. این تعداد به‌معنی مصرف آموزشی نیست. Anti-Sycophancy وToolMind صفرردیفپذیرفته،S1فقط۱مسیرپذیرفته دارند؛ پوشش کامل همهٔمنابع ادعا نمی‌شود.
- خطای دقیق: JSONDecodeError در `read_text().splitlines()`. پژوهش پیش از اصلاح دربارهٔJSONL/Unicode و مستنداتAPIActions انجام شد. splitlinesمرزهایUnicodeداخلرشته را هم می‌شکند؛ loaderجدید LFباینری وoffsetفایل دارد، داده را تغییرنمی‌دهد و فقطbatchواقعی رادرRAMبازمی‌کند. بستهٔاصلی وhashآن ثابت می‌ماند. این اصلاح parserوRAMاست، نه آزمون/پایلوت مدل.
- checkpointاولینupdateواقعی هم ذخیره می‌شود، سپس هر۸update؛ کلepoch4487updateهسته حفظاست و هیچstopپایلوتی افزوده نشده. مراحل بعد به‌ترتیب3229updateDPOهسته،840updateSFTنقاد،3229updateDPOنقاد هستند؛ پایان/کیفیت هنوز تأیید نیست.
- اسناد جاری باید مرجع واحد داشته باشند؛ اسناد قدیمی با برچسب تاریخچه و ارجاع به قرارداد جدید حفظ شوند، نه اینکه ادعاهایGPU/Qwen2.5/DoRAیاRAMقطعی به اجرای جدید تعمیم یابند. فقطAAIP2ویرایشمی‌شود.


### علت parser باخواندن کامل داده تأیید شد؛ اسناد هم‌راستا شدند
بستهٔذخیره‌شدهبه‌صورتstreamخواندهشد؛تمام17945/3358/3229رکوردJSONمعتبرندوهشهرسه دقیقاًبرابرmanifestاست. هسته۷کاراکترU+2028داخلرشتهدارد؛علتsplitlinesاکنونصرفاًفرضنیست. شاهد `experiments/ultimate_full_training/data-read-evidence.json` بدوندادهٔخامثبتشد. اسنادMarkdownباارجاعمرجعیکتاهم‌راستاشدند؛READMEوراهنمایعملیاتازمسیرقدیمیGPUجداو تاریخچهحفظشد. قراردادجدیدdocs/16تصمیم‌ها،شمارواقعیداده،پوشش‌نامتوازن،گام‌هایوابسته،مرزRAGوعدماثباتRAM/۳۲بیتراصریحکرد.
رانجدید **47625056804** با9b3fb04واقعاًdispatchشد؛بازیابیهمانبستهونصبموفق،مرحلهcore_sftدرحالاجراست. هنوزاولینupdateدراینثبتتأییدنیست. آداپتور/دادهٔقدیمی پاکیاجایگزیننشد؛هیچبنچمارکیاپایلوتتازهاجرانشد.


### عبور واقعی از مانع و شروع وزن‌آموزی تأیید شد
checkpoint `core_sft-000001.tar` وchecksumآن ازdraft470988010دریافت شدند:76861440بایت،SHA256=`d33d24c5c5d8603efc128cc1aafbbb7ec4b5dfc71e195cef661c989b6640809b`برابر. stateبدونunpickleخطرناک خوانده شد:step=1،optimizer/torch_rng/python_rngموجود؛تمام392تنسورF32(5046272عنصر)متناهی‌اند. گزارش `experiments/ultimate_full_training/checkpoint-000001-audit.json` ثبت شد. این شاهد حداقل۱updateواقعی است، نه صرف شروعjob؛ بنچمارک مدل یا اثبات کیفیت نیست. planهدف4487updateهسته راحفظکرده؛ادامههمانرانفعال است و ران موازی dispatchنشد. پس از این نقطه گام بعد پایشcheckpointهای بعدی و ادامهٔ قطعاتوابسته است.


## پاسخ به زمان آموزش و پیشنهاد ترجمهٔ رفت‌وبرگشت
وضعیت API دوباره خوانده شد: ران47860188180فعال؛ قطعه47837526434موفق،گام815→860از4487. سه قطعهٔ کامل اخیر45/51/43updateبا6621.58/6657.18/6661.32ثانیه،میانگینهرupdate147.15/130.53/154.91ثانیه دارند. پیشرفتSFTهسته19.17٪است،نهکلپروژه. ازفاصلهٔزمانیcheckpoint1تا860نرخ26.86updateدرساعتوماندۀهسته5.63روزبه‌دستآمد؛بودجهٔعملی6–7روز. DPOهنوزسرعتاندازه‌گیری‌شدهندارد؛برآوردکل14–25روزدیگرصرفاًبازهٔبرنامه‌ریزیمشروطبهتداومrunnerاست،نهقولاتمام/کیفیت. شاهدگزارش‌هادرexperiments/ultimate_full_training/etaحفظشد.
فایلپیوست«زبان و ترجمه.txt»کاملخواندهشد. پیشنهادترجمهٔفارسی→انگلیسی→فارسیبه‌عنوانfallback/مسیرهیبریدآتی پذیرفتنی است،نهدرماناثبات‌شدهو نهجایگزینیخودکارآموزشجاری. پژوهش https://arxiv.org/html/2508.14828v1 نشانمی‌دهدسودEnglishpivotوابستهبهزبانومدلاست؛برایاین0.6Bنتیجهقابلتعمیمقطعیندارد. مثالنقض:ترجمۀاشتباهنفی/تومان/عددوترجمۀJSONیاv_quoteمی‌تواندپاسخوابزاروشواهدرابخرابکند؛همانمدلضعیفدرفهمفارسیهممترجممطمئنفرضنمی‌شود. طراحیآتی:حفظاصلورودی،ترجمۀانتخابیمتن/کوئری،ثابت‌ماندنschemaوکدواثبات‌ها،پاسخنهاییفارسی؛مدلمترجممجزاباحجم/رموبیرونیباحریمخصوصیسنجیدهمی‌شود. هیچworkflow،وزن،دادهیابرنامۀآموزشبهخاطرسؤالترجمهعوضنشدوهیچآزمون/پایلوتتازهاجرانشد.


## ادامه پس از توقف موقت GitHub 503 — مجوز صریح کاربر «ادامه بده»
وضعیتAPIقبل‌ازdispatchبررسیشد:ران48561890937failureو هیچرانفعالUltimateوجودنداشت. checkpointکاملآخر2720بود. علتلاگ:GETصفحهٔassetsدرهنگامuploadپساز۳تلاشکوتاهبا503شکست خورد؛مرحلهٔnextاجرانشد. پژوهشپیشازاصلاح: https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api ؛انتظارRetry-After/ریستlimitوبک‌آف باید رعایتشود. json_requestبرایGETتا۹تلاشباانتظار۱۵ثانیهوتصاعدیتاسقف۳۰۰ثانیه مقاومشد؛خطاهایاتصال/timeoutخواندنهمپوششدادهشدند؛401/404کورکورانهretryنمی‌شوند. مثالنقض:تکرارPOSTdispatchپسازtimeoutممکناسترانتکراریبسازد؛بازیخودکارPOSTدرخطایشبکهاضافهنشد. اینتغییرcheckpointداده/وزن/identity/recipeرادست‌کاری نمی‌کندوهیچپایلوتتازهتعریفنشد.
checkpoint2720دریافتوممیزیواقعیشد:76861440بایت،SHA256=8d5f53cad131919f453b28d7bc8f1dfb610f4e6d3d5d1aa8b91f5030e64f2bc3برابر،state.step=2720،optimizer/RNGموجودو392تنسورF32متناهی؛شاهدcheckpoint-002720-audit.json. برنامههمان4487updateهستهوبسته17945ثابت است. ادامه بایدازoptimizer/RNGهمینcheckpointباشد؛2721/2722اگرصرفاًدرلاگباشندذخیرهپایدارفرضنمی‌شوند. تاآمدنشناسهٔرانجدید،dispatchموفقادعانمی‌شود.

### dispatchوورودبهآموزشتأییدشد
HTTP204برایادامهگرفتهشد؛ران48740470532با5610186فعالاست. نصبمحیطوبازیابیدادهsuccess،مرحلهٔtrainingدرحالاجراست؛checkpointجدیدپساز2720هنوزتأییدنشده. پایشگرفهرستassetsاصلاحشدتاباپیجینیشنتمام778فایلفعلیراپوششدهدونه100فایلاول؛گزارش2720ازAPIکاملوممیزیمستقلبود،نهپایشگرقدیمی. ثبتوپوشگزارشجاریانجاممی‌شود؛کیفیتیااتمامآموزشادعانشد.

## بازیابی دسترسی و ادامهٔ ذخیره‌سازی مقاوم‌تر
فایلارسالیT.txtبه‌صورتخصوصیبرایاحرازهویتبارگذاریشد؛مقداردرگزارش/Gitچاپنشد. APIاکنون200است. لاگ48876234491دریافتشد:شکستدرuploadبعداز۳تلاشکوتاه؛اصلاحپیشینفقطjson_request/GETبودومسیرPOSTباینریuploadهمچنانقدیمی‌ماندهبود. اینشکافپیاده‌سازیثبتواصلاحشد،نهشکستکیفیتمدل. مستنداتپیشازاصلاح: https://docs.github.com/en/rest/releases/assets ؛502ممکناستstarterخالیبگذاردوآپلودتکرارینام422می‌دهد. مثالنقض:پاسخآپلودگمشدهولیفایلکاملرسیدهاست؛حذفکورکورانهفایلکاملدرretryپیشرفتراخطرمی‌اندازد. راهجدید:۹تلاشبک‌آف،رعایتRetry-After/reset،timeout/connectionretryباریکانسیلassetsدرهرتلاش؛فقطstarterناتمامهم‌نامپاکمی‌شود،فایلکاملبرابرباsize/SHAتأییدو نگهداشتهمی‌شود؛تعارضکاملصریحاًمتوقفومحفوظمی‌ماند.
آخرینcheckpointکامل3160است(70.4٪SFTهسته)،نه2720. checksumمستقلاًبرابر،state.step=3160،optimizer/RNGموجودو392تنسورF32متناهی؛SHA256=73c5dcb3d507dbb8cd39a5e344720bcc9d104368412d9234205db400958cedc9. شاهدcheckpoint-003160-audit.json. هیچفایلناتمامهم‌نام3168درinventoryفعلیوجودندارد. داده/recipe/identityعوضنشد؛ادامهازهمینstate،بدونپایلوت/شروعازصفر،طبق‌مجوزقبلی‌ادامه‌انجاممی‌شود.

ادامهباHTTP204واقعاًdispatchشد:run48962822336،نصبمحیطوبازیابیدادهsuccessومرحلهtrainingin_progress. پایشگرپیجینیشنکامل۹۰۰assetفعالاست؛هنوزcheckpointجدیدبعد3160تأییدنیست. وضعیتواسنادباهمینمحدودیتبه‌روزشدوادامهازصفرادعانشد.

## رفع سقف قطعی هزار فایل و ادامهٔ چندبخشی — دستور صریح کاربر
پژوهش پیش از اجرا: https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases سقف۱۰۰۰assetدرهرreleaseراتصریحمی‌کند؛inventoryاحرازشدهٔroot470988010دقیقاً1000فایلداشت. پس422اینبارخطایگذرانفرضنمی‌شود؛افزایشretryراه‌حلظرفیتنیست. هیچcheckpointقبلیحذفنمی‌شود. `ShardedDraftStore`اضافهشد:rootثابتبرایقفلconcurrencyوdispatch،خواندنcheckpoint/داده/مدل‌میانیازهمهٔdraftهایهم‌خانواده،نوشتندرآخرینshardوتقسیمخودکارپیشاز900فایل. archive+checksumدرهمانshardثابت‌اند؛مالکیتناممبهممتوقفمی‌شود. فقطdraftباtag/markerهمانrootپذیرفتنی‌است؛انتشارعمومیندارد. شاخهٔتهیه‌داده/آموزش/export/dispatchهمگیبههمینstoreمتصلشدند،تاانتقالذخیره‌سازیباعثدانلوددوبارهیاwarm-startاشتباهنشود. counterexample:تعویضrelease_idبه‌تنهاییباعثگم‌شدنbundle/checkpointوقفلconcurrencyمی‌شد؛rootورک‌فلوثابتباقیمی‌ماند.
checkpoint3512واقعاًchecksum/state/392تنسورfiniteممیزیشد:SHA256=37d482d9e3487dcf512acdd52e5c292691a223c4bf86e3607e6ddaedd3e4f6e1،optimizer/RNGموجود. recipe/identityهمان191b0289...وثابت؛975updateSFTهستهباقیاست. هیچپایلوتکیفی،تغییردادهیاآموزشازصفراجرا نمی‌شود. syntaxکدکنترلشد؛شمارهٔرانجدیدپسازdispatchثبتخواهدشد.

## تازه‌ترین وضعیت: رفع سقف ذخیره و ادامه از۳۵۱۲
ران49224110586روی4c00b35درحالاجراست. ریشه470988010با1000فایلحفظشد؛draftجدید481175441ساختهشدونوشتنواقعیarchive+SHAدرآنموفقبود. checkpoint3512باSHA/state/optimizer/RNGو392تنسورfiniteممیزیشد. ادامهٔهمانآموزشCPUاست؛هیچپایلوتیاضروعکیفیتیانجامنشد. تعدادupdateجدیدپسازresumeهنوزمستقلاًتأییدنشده؛آموزشکلکاملنیست.
پایشپس‌زمینهبهجایپین‌بودنبهdraftقبلیهمهٔshardهارامی‌خواند؛توپولوژیذخیرهواقعاًدردraftجدیدثبتشد. dispatchHTTP204وrunIDازAPIدریافتشد. وضعیتنهاییتکمیلهنوزادعانمی‌شود.


## استقرار عمومی Hugging Face و تست واقعی چت
# گزارش استقرار و آزمون AAIP2

## تصمیم و مجوز
کاربر آپلود تمام بخش‌های مدل، رابط چت حرفه‌ای، اتصال ابزار، تست و آدرس ورود را خواست. عمومی‌بودن مدل و رابط را صریحاً انتخاب کرد. این انتشار شامل هستهٔ فشرده، آداپتر نقاد، checksum، manifest و کد اجرایی است؛ دادهٔ خام آموزش و optimizerهای خصوصی منتشر نشدند. credential در کد عمومی یا گزارش قرار نگرفت.

## منابع بررسی‌شده پیش از اجرا
- https://huggingface.co/docs/huggingface_hub/en/guides/manage-spaces
- https://huggingface.co/docs/hub/spaces-overview
- https://huggingface.co/docs/huggingface_hub/guides/upload
- https://llama-cpp-python.readthedocs.io/en/latest/api-reference/

فرض قابل رد: اجرای Docker Space بدون هزینه برای حساب فعلی امکان دارد. نتیجهٔ واقعی create_repo: HTTP402 با الزام PRO. حساب isPro=false؛ هیچ خرید یا ارتقای پولی انجام نشد. به‌جای ادعای میزبانی دائم، static Space ساخته و به backend موقت محیط از طریق Cloudflare Quick Tunnel متصل شد. این tunnel هیچ تضمین ماندگاری ندارد. آدرس HF ثابت است، ولی پردازش چت پس از خاموشی محیط موقت قطع می‌شود. کد Docker برای میزبانی مستقل در مخزن Space قرار دارد.

## آدرس‌ها
- مدل عمومی: https://huggingface.co/AliErfun/AAIP2-Qwen3-0.6B
- Space: https://huggingface.co/spaces/AliErfun/AAIP2-Chat
- رابط مستقیم: https://alierfun-aaip2-chat.static.hf.space
- backend/UI موقت: https://caught-fighters-dependence-supported.trycloudflare.com

## مسیر واقعی هر پیام
EdgeSearch /api/v1/search → فقط هنگام خطا یا نبود نتیجهٔ قابل استفاده Tavily → بررسی relevance با آداپتر rank4 → پاسخ هستهٔ Q4 → کنترل محدود قالب ارجاع و تکرار. جست‌وجو برای هر پیام جدید اجباری است و به انتخاب مدل وابسته نیست. نتیجه‌ای نبود، مدل جواب محتوایی تولید نمی‌کند. ابزار shell یا نوشتن فایل در اختیار مدل نیست. درگاه‌های جست‌وجو و سرور API-key سمت مرورگر نمی‌گیرند. کلید Tavily در محیط سرور و در HF Space Secrets ذخیره شد؛ HF token تنها برای مدیریت/آپلود استفاده شد.

هسته و نقاد در یک context با تعویض واقعی LoRA و قفل تک‌درخواست اجرا می‌شوند، نه دو مدل کامل همزمان. آداپتر نقاد به معنی تضمین کیفیت آن نیست. سقف عمومی پیش‌فرض200chat و30فراخوانی Tavily روزانه است؛ شمارندهٔ دیسکی فقط دسته/تاریخ/تعداد دارد، نه متن سؤال. تاریخچهٔ چت فقط در حافظهٔ صفحه است. اطلاعات محرمانه نباید برای جست‌وجو فرستاده شوند.

## صحت وزن‌های دوردست
از API عمومی metadata مخزن Hugging Face اندازه و LFS SHA256 با فایل‌های اصلی تطبیق شد:
- core396704608 bytes: a94bfd3c6c4080319137266444cf79a68551847176a3bafc8830649a1c591383
- critic2309728 bytes: 66868db3e56fed5a9b0f9c557cf82314f75e8bd146984ef49b081b8192f2bb81

## آزمون و ایرادهای واقعاً مشاهده‌شده
1. بارگذاری Q4 و آداپتر نقاد روی CPU موفق؛ health آماده با critic_loaded=true.
2. EdgeSearch واقعی HTTP200 و منابع قابل استفاده.
3. قطع Edge فقط با mock شبیه‌سازی شد؛ Tavily در همان تست درخواست شبکهٔ واقعی داشت و منابع برگرداند. این تست به معنی قطعی واقعی Edge نیست.
4. درخواست فارسی واقعی: هسته جمله‌های نامرتبط/تکراری و بدون citation تولید کرد. این **شکست کیفیت** است. کنترل قالب افزوده شد و در تست فارسی نهایی source_excerpts_fallback فعال شد؛ نقل مستقیم منابع با برچسب روشن جایگزین پاسخ مدل شد. این fallback پاسخ تولیدی خود مدل نامیده نمی‌شود.
5. تست انگلیسی مرورگر citation داشت اما ادعاهای تاریخی بدون پشتوانه هم تولید کرد. کنترل citation صحت معنایی را اثبات نمی‌کند. مدل برای استقرار قابل اتکا تأیید نشده است.
6. مرورگر Chromium واقعاً Space استاتیک را باز کرد و پیام انگلیسی فرستاد؛ frontend → backend → Edge → critic → core → frontend موفق بود، بدون خطای JavaScript. زمان نمونه13.75ثانیه؛ نمونهٔ فارسی نهایی24.6ثانیه. این‌ها benchmark جامع نیستند.
7. اسکرین‌شات دسکتاپ و عرض390پیکسل موبایل ثبت شد؛ horizontal overflow=false.
8. تست‌های host: رد URL ناامن، حذف think، عدم generation در نبود evidence، تفکیک empty-result، عدم جعل اتصال در نبود key و محدودیت ورودی موفق.

## خطاهای اجرایی و اصلاح
- create Docker Space402 → static frontend + backend موقت، نه دورزدن خرید یا ادعای استقرار کامل.
- نام قدیمی تابع clear-adapter در llama-cpp-python جدید موجود نبود → llama_set_adapters_lora(ctx,None,0,None)؛ تست واقعی بعدی موفق.
- emoji غیرمجاز YAML → emoji استاندارد، آپلود موفق.
- حدس دامنهٔ hf.space برای static404 → دامنهٔ واقعی از space_info.host دریافت شد: static.hf.space؛ CORS همان origin افزوده و مرورگر تأیید کرد.
- کتابخانه‌های مشترک Chromium ناقص بود → نصب dependency و اجرای مجدد موفق.
- proxy محیط به traffic token نیاز داشت → هیچ gateway token عمومی نشد؛ tunnel موقت عمومی فقط برای سرویس درخواست‌شده ایجاد شد.

## موارد باقی‌مانده
کیفیت خود مدل به بهبود نیاز دارد. میزبانی مستقل دائمی هنوز فراهم نیست؛ نیازمند حساب PRO/سرور مجاز جداگانه است. رابط و وزن‌ها منتشر شده‌اند، اما آمادهٔ production یا تضمین‌شده برای ARMv7/Windows32 نیستند. هیچ آموزش تازه‌ای در این فعالیت انجام نشد.


## بررسی درخواست «خب بررسی کن»: تکمیل زنجیره و ممیزی فایل نهایی
پیش از بررسی، مستند REST Actions برای تفکیک status/conclusion مرور شد. API احرازشده نشان داد export run50898174032 موفق است. چهار draft منتشرنشده با تعداد1000/900/900/460asset موجودند؛ checkpointهای کامل coreSFT4487،coreDPO3229،criticSFT840،criticDPO3229 یعنی11785update موجودند. خروجی compact-deliverable.tar واقعاً دانلود و SHA256 آن با sidecar تطبیق شد؛ هر دو GGUF نیز از داخل archive با اندازه و SHA مستقل تطبیق شدند. شواهد: experiments/ultimate_full_training/completion-audit.json و final-export-verified.json. مشکل ظرفیت با rollover واقعاً رفع شده؛ هیچ فایل قدیمی حذف نشده است. تکمیل آموزش/export با کیفیت معنایی یا امکان اجرا روی ARMv7/Windows32 یکی نیست؛ این موارد هنوز اندازه‌گیری نشده‌اند و هیچ پایلوت تازه اجرا نشد. فایل نهایی در /home/user/AAIP2-final نیز استخراج شد. تاریخ‌های upstream API بدون تعبیر به تاریخ جاری ثبت می‌شوند.

## ذخیرهٔ جامع کد، اسناد و checkpoint انتشار HF — درخواست صریح کاربر
پیش از اجرا مستندات رسمی GitHub Git-database/trees برای حفظbase-treeوعدم حذف فایل‌ها مرور شد؛ در عمل clone تازهٔmain و commit عادی باfast-forwardبدونforceانتخاب شد. نسخهٔمحلی باremoteتطبیق داده شد؛ اختلاف‌های Activity/STATUS/ACTIVEبا حفظ تاریخچه و ورودی تکمیلِpushنشده ادغام شدند. کدUI/server/Docker/dependency/test/publisher و کارت مدل به deploy/huggingface و scripts و تمام گزارش‌ها/تصاویر به experiments/huggingface_deployment منتقل شد. ACTIVEازrunقدیمی3512به11785updateتکمیل‌شده و exportموفق اصلاح شد. APIران50898174032وآخرینcheckpointهرچهارمرحله دوباره تأیید شد. هیچ آموزش/خرید/حذفشواهد انجام نشد. سهunittestوsyntaxمجدداًpassشدند؛ ضعفکیفیفارسی/انگلیسیومیزبانیموقتدرcheckpointصریحماند. اسناد تصمیم و مسیر ادامه: docs/aaip2/CHECKPOINT-HF-DEPLOYMENT-v1-fa.md. پرونده‌ها قبل ازpushاز credentialواقعی پاک‌بودن بررسی می‌شوند؛ وزن‌های بزرگ ازHF/Releaseلینکمی‌شوند،نهGitعادی. نتیجهٔنهاییpushباhead/tagدوردستبررسیخواهدشد.

## اجرای دستور «خب انجامش بده» — انتقال از backendموقت بهCloudflare+مرورگر
پسازتحقیقWorkerFree/Containers/LoRAوwllama،حسابcredentialپیوستاحرازشدوWorkeraaip2-research،staticassetsوKVمصرفساختهشدند؛هیچارتقایپلنیصورتنگرفت. TavilyبهWorkerSecretرفت. inferenceبههمانهستهونقادGGUFدربرنامهٔمرورگرمنتقلشد؛api/searchهمیشهEdgeاولوفقطخطا/emptyبهTavilyمی‌رود. مسیرسرورموقتدیگراستفادهنمی‌شود. نسخهٔنهاییCloudflare55ff73ab-d0a2-4adf-9301-688f6d246e22،URL=https://aaip2-research.mkm-agent.workers.dev . بارگذاریواقعیهردومدلواجرایانگلیسیوفارسیباcacheدرChromiumتأییدشد؛8unitTestپاسشد. شکستQuotaباestimate10GiB،crashmemory-onlyوattemptاولیهٔpersistentهمحفظشدند؛موفقیتقابلتعمیمبهARMv7/2GBنیست. فرضاتکابهestimateبامثالنقضردشد؛MDNهمتقریبیبودنestimateوتفاوتprivatequotaراتصریحمی‌کند: https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate و https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria . cacheپیشفرضفعال،memory-onlyاختیاریبااخطارRAMوالغودانلوداضافهشد. ایرادکیفیتخودمدلرفعنشده؛نمونهٔانگلیسیادعاهایغلطونمونهٔفارسیfallbackنقلمنابعداشت. checkpointجدید docs/aaip2/CHECKPOINT-CLOUDFLARE-BROWSER-v1-fa.md ثبتشد؛کدوساختبازتولیدپذیر deploy/cloudflare-browserوشواهد experiments/cloudflare_browserهستند. secretواقعیقبلpushاسکنمی‌شود؛node_modules/dist/cache/credentialsوزنخامبهGitنمی‌روند. HFSpaceلندینگنسخهٔجدیدمی‌شودتاکاربرآدرسقدیمیبهbackendقطع‌شدهنرود. نتیجهٔpush/tagبامرجعدوردستبررسیخواهدشد.

backendبومیقدیمیوتunnelموقتنامعتبرپسازموفقیتنسخهٔجدیدمتوقفشدند؛healthآدرسCloudflareجدیدهمچنانHTTP200بود. اینتغییرمدرکجایگزینیقدمی‌است،نهصرفتغییرلینک. فایلafter-temporary-server-stop.jsonثبتشد.


## فایل‌های محلی GGUF — درخواست جدید کاربر
# checkpoint — بارگذاری GGUF از فایل دستگاه
شناسه: `aaip2-local-gguf-v1`

درخواست کاربر: آیا می‌شود مدل را از دو فایل ذخیره‌شدهٔ دستگاه بارگذاری کرد و دانلود نکرد؟ گزینهٔ پیشفرض به local تغییر کرد. هر دو فایل کامل core396704608bytes وcritic2309728bytes لازم‌اند؛ فایلpartیاSHAجایگزینGGUFنیست. tokenizer/configدرGGUFهستند و فایل مدل اضافی لازم نیست.

URLهمان https://aaip2-research.mkm-agent.workers.dev است. Cloudflareversion=e100cffd-f00a-4ec3-ac66-a9c8c64677c9 . شاخهٔlocalازFileAPI وengine.loadModel([coreFile]) وLoRAblobاستفاده می‌کند؛ نهOPFSکپی و نهupload/fallbackdownloadوزن. درصورتنبودفایلخطایواضحمی‌دهد. اندازه/GGUFheaderهردو وSHA256کاملcriticبررسی می‌شوند؛ SHAکامل400MBcoreدرمرورگر محاسبه نمی‌شود. اینترنتبرایruntimeاولیه و جست‌وجوهنوزلازماست؛وعدهٔofflineکاملنداریم. فایل‌هاپسازrefreshممکن استنیازبهانتخابمجددداشتهباشند.

تستواقعیChromiumازoriginعمومیباFileهایواقعیانجامشد. تمامدرخواست‌هایHF/GGUFمسدودبودند؛هیچدرخواستیبرایوزنثبتنشد. coreRuns=1وcriticRuns=1،storageMode=local-files-no-network؛تنهاPOSTشبکه/api/searchباJSONکوچکبود،نهuploadفایل. نبودفایلهمبدونnetworkfallbackتستشد. صفرpageerrorوعدمoverflowدرعرض390پیکسل. 12unitTestپاسشد. کیفیتخودمدلهنوزتأییدنشده؛درنمونهٔlocal،draftردشدونقلمنابعنمایشدادهشد. تغییرمحلخواندنوزن،کیفیترااصلاحنکرده است.

شواهد: experiments/cloudflare_browser/local-files-browser.json و local-unit-tests.txt و تصاویرlocal-files. کد: deploy/cloudflare-browser/local-files.js،main.js،index.html وtest_local_browser.py. تستnetworkقبلیصریحاًmode=networkراانتخابمی‌کندتاغلطادچارdefaultجدیدنشود. هیچآموزش،خریدیاحذفشواهدانجامنشد. اسنادودادهٔخصوصی/کلیدهادرGitواردنمی‌شوند.


## شفاف‌سازی چت و وضعیت اجرا
# checkpoint — چت واضح و وضعیت واقعی مدل و ابزار
شناسه: `aaip2-chat-clarity-v1`

درخواست: صفحهٔ چت، موتور جست‌وجو، فعال‌بودن مدل و دسترسی ابزارها روشن نبود. چت و کادر ارسال اکنون بخش اصلی صفحه‌اند؛ راه‌اندازی مدل داخل dialog است. چهار کارت مستقل هسته، نقاد، موتور و ابزار وجود دارد. مدل بارگذاری‌نشده، بارگذاری، آماده، اجرای هسته/نقاد و خطای بارگذاری جدا نمایش داده می‌شوند؛ توقف مدل وضعیت را غیرفعال می‌کند. بارگذاری موفق کاربر را به چت برمی‌گرداند.

جست‌وجو اجباری است: برنامه EdgeSearch را اجرا می‌کند و تنها پس از خطا/نتیجهٔ خالی، Tavily. مدل مستقلاً ابزار انتخاب یا فراخوانی نمی‌کند؛ shell/اجرای کد/ابزار فایل دلخواه ندارد. نام موتور و رخدادهای running/ok/error از Worker با NDJSON می‌آیند؛ نام‌گذاری زمان‌بندی‌شده یا حدس از تنظیمات نیست. منابع قبل از تولید پاسخ ظاهر می‌شوند. health فقط پیکربندی و دسترسی درگاه را نشان می‌دهد، نه سلامت موتورهای بیرونی یا بارگذاری مدل. شمارندهٔ زمان جدا از رخداد واقعی است.

نسخهٔ منتشرشده Cloudflare: `8e00e89f-4625-4b74-9f33-3b89e27f22a5`
URL: https://aaip2-research.mkm-agent.workers.dev

آزمون واقعی Chromium روی همین origin: نبود فایل خطای صریح داشت؛ دو GGUF محلی بارگذاری شدند؛ هسته و نقاد هرکدام یک اجرا، EdgeSearch موفق با ۵ منبع، زمان کل 58.788 ثانیه. تمام مسیرهای HF/GGUF مسدود بودند و هیچ درخواست وزنی ثبت نشد؛ فقط یک POST کوچک JSON جست‌وجو بود. صفر pageerror، بدون overflow عرض۳۹۰، کادر پیام در ارتفاع۳۹۰ نیز داخل viewport، بسته‌شدن dialog پس از موفقیت و وضعیت غیرفعال بعد unload تأیید شد. خروجی خود مدل از گیت ساختار/ارجاع رد شد و نقل منابع برچسب‌خورده نمایش یافت؛ این تست بهبود کیفیت معنایی را اثبات نمی‌کند. وضعیت فعال یعنی اجرای واقعی، نه صحت پاسخ.

۱۵ unit test پاس شد؛ سه تست جدید ترتیب رخدادهای Edge failure→Tavily success با mock، مرز chunkهای UTF8 و قطع نتیجهٔ نهایی‌اند. مسیر Tavily در این اجرای مرورگر لازم نشد؛ موفقیت واقعی آن متعلق به شواهد قبلی است، نه این mock. فایل‌های قبلی و شواهد شکست حفظ شدند. هیچ آموزش/خرید/جایگزینی مدل انجام نشد.

تحقیق: راهنمای وضعیت قابل دسترس (live region پیش از بروزرسانی) و مستند Streams MDN https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Using_readable_streams . فرض «health=آمادگی مدل/سلامت موتور بیرونی» رد و از UI حذف شد؛ فرض «chunk=یک پیام کامل» با chunk سه‌بایتی و متن فارسی آزموده شد.

کد: deploy/cloudflare-browser ؛ شواهد: experiments/cloudflare_browser/clarity-{browser.json,desktop.png,mobile.png,unit-tests.txt}. checkpoint قبلی local-GGUF همچنان برای جزئیات فایل‌ها معتبر است. محدودیت RAM/ARMv7/32bit و ضعف کیفیت قبلی همچنان باز است.

## مستندسازی جامع CPU-only — درخواست جدید کاربر

گزارش مرحله‌به‌مرحله از فاز۱ و مسیر قدیمی۱۱۰گام، آزمایش‌ها و اصلاح داده، انتخاب Qwen3، قطعه۶۴گام، بستهٔ Ultimate، چهار مرحلهٔ نهایی، resume/شاردگذاری و export تهیه شد. روش، پارامترها، اندازه و SHA خروجی‌ها و محدودیت معنایی جدا ثبت شدند. وضعیت export50898174032 از API عمومی دوباره completed/success بود؛ سایر runها عمدتاً از شواهد آرشیوی بازسازی شدند. تاریخ‌های upstream ناسازگار با تقویم نشست عیناً حفظ شده و با تاریخ جاری یکی فرض نمی‌شوند.

اصلاح پاسخ قبلی: baseline و آزمون پیش از آموزش وجود داشت؛ از جمله۲۰۲تست مسیر قدیمی، baseline هدفمند و before/after۶۴گامQwen3. شکاف مهم، ارزیابی معنایی مستقل و paired در زنجیرهٔ نهایی است. نقص‌های دادهٔ قدیمی که اصلاح شده‌اند، بدون شاهد به Ultimate نسبت داده نشدند. CPU-only علت اثبات‌شدهٔ ضعف کیفیت نیست. آموزش و ساخت موفق، کیفیت نهایی تأییدنشده است.

نقشهٔ CPU-only جدید با ممیزی ورودی و mask، مقایسهٔ مراحل موجود، دادهٔ هدفمند، حداکثر دو دور مقایسهٔ بودجه‌دار، DPO/نقاد اختیاری، گیت تبدیل و اجرای واقعی دستگاه تدوین شد. آستانه‌ها و بودجه‌ها پیشنهادند و باید پیش از اجرا تأیید شوند. هیچ آموزش/inference/dispatch جدید انجام نشد. پژوهش رسمی Qwen،PEFT،جداسازیtest وquantization و مثال‌های نقض در نقشه ثبت‌اند.

مسیرها:
- docs/aaip2/CPU-ONLY-TRAINING-HISTORY-fa.md
- docs/aaip2/CPU-ONLY-IMPROVEMENT-ROADMAP-fa.md
- docs/aaip2/CPU-ONLY-EVIDENCE-INDEX-fa.md
- experiments/cpu_only_retrospective_v1/evidence-manifest.json

ابزار نمایه‌سازی محلی `scripts/aaip2_document_cpu_history.py` بدون شبکه و مدل است. مخزن AAIP/Drive، وزن‌ها، دادهٔ خام و شواهد قبلی تغییر نکردند. نتیجهٔ پوش با HEAD دوردست بررسی می‌شود.
