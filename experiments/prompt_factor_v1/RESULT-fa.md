# نتیجهٔ آزمایش۲×۲ prompt/schema — بهبود محدود، راه‌حل رد شد

## تکمیل اجرا و تأیید شواهد
کد/پروتکل `c801816` پیش dispatch پوش شد. پس از404 اولیهٔ GETworkflow (پیش ایجادdraft/dispatch)، فهرستworkflow ازAPIگرفته و workflow442130765 شناسایی شد؛ draft470439158 ایجاد و **دقیقاًیکdispatch۲۰۴** انجام شد. [run47537502240](https://github.com/alisport1384/AAIP2/actions/runs/47537502240) تاcompleted/success پایش شد؛ مشاهدهٔ پایان16:04:15UTC. **۲۵۵تستCI پاس و۵هشدار**.

همهٔ۲۴۰generation تازه، صفرupdate، assertوزن/grad هرچهارسلول پاس؛ runnerپس آماده‌سازی۱۳۵۱٫۴۵ثانیه (۲۲٫۵دقیقه)، نه زمان‌آموزش. پنجtarباSHA256،size وdigestموجودAPIتأیید شدند. تمامJSONآرشیونهایی باartifact بایت‌به‌بایت برابر وتمام۲۴۰item/scorer دوباره تطبیق داده شد. literalکنترل‌منفیschema inputhash/outputیکسان داد. original_compact باfoundationبعد۱۱۰ **هر۶۰output یکسان** وinputhashکل برابر داشت؛ بنابراینbaselineواقعاً بازتولید شد.

## نتیجه در هر سلول
| سیستم / schema | route EN /۱۲ | route FA /۱۲ | کنترل EN /۶ | کنترل FA /۶ | literal EN /۱۲ | literal FA /۱۲ |
|---|---:|---:|---:|---:|---:|---:|
| اصلی / compact |۲|۰|۳|۰|۶|۶|
| اصلی / توضیح‌دار |۳|۰|۲|۰|۶|۶|
| روشن‌تر / compact |۲|۰|۲|۰|۹|۷|
| روشن‌تر / توضیح‌دار |۳|۰|۲|۰|۹|۷|

literalشاملecho/marked/unmarked، هرکدام۴نمونه است. باsystemجدیدENاز۳/۱/۲به۴/۱/۴ وFAاز۳/۲/۱به۴/۲/۱ رسید. بهبودaggregate۱۲→۱۶/۲۴ مشکلextractفارسی را حل نکرد؛ markedفارسی همچنان۲/۴ وunmarkedفارسی۱/۴ است. schemaدرliteralبدونtools اثر نداشت، مطابق کنترل منفی.

## تغییرات جفت‌شده و افت‌هایی که میانگین پنهان می‌کند
- توضیح‌دارکردن schema درsystemاصلی: **۲routeتازه** general_web، اما **۱routeقدیمی scholar و۱کنترل حساب از دست رفت**. بهبود خالصroute۲→۳ مجوز پذیرش نیست.
- افزودنclarificationباcompact: **۴literal تازه** (۳EN،۱FA)، ولی **۱کنترل EN از دست رفت**؛ route تغییری در پاس‌ها نداشت. دوrouteفارسی بهcapخوردند وvalidاز۱۲به۱۰کاهش یافت.
- توضیح‌دارکردنschemaدرsystemروشن‌تر:۲routeتازه و۱routeازدست‌رفته؛ کنترل/literalازنظرپاس‌تغییرنکردند.
- افزودنclarificationدرschemaتوضیح‌دار:۴literalتازه وصفرپاس‌ازدست‌رفته نسبت به همانcell، اما ضعففارسیroute/controlباقی‌است؛ اینقیاس به‌تنهایی کلrecipeرا تأیید نمی‌کند.

مثال نقض «توضیح بیشتر حتماًبهتر»: heat-stress/scholar باqueryصحیح ازscholarبهgeneral_webتغییرکرد وپاسازدسترفت. مثال نقض «دستور روشن‌تر همیشه عدم‌افت دارد»: پاسخENحاصل42+15از`57`به`47`درclarified_compactبدل‌شد؛ clarified_describedپاسخ`42 + 15 = 57`داد که عدددرست ولی خلاف«فقطحاصل»است. همانcontrolدرoriginal_describedهم`47`شد. متنخام حفظ شده؛ scorerنجات‌پسیننداشت.

## تشخیص پسین (جدا از خروجی اصلی)
مدل درهرچهارcell همه۱۲queryانگلیسی را حفظ کرد ولیفقط۲یا۳engineصحیح داشت. درفارسی query-matchموضوع درهرچهارcellصفر ماند؛ توضیحschemaهمه۱۲فراخوانفارسی را بهgeneral_web برد. پس حذفdescriptionبه‌تنهایی درمان خطای موضوعفارسی/تمایزموتورنبود.

توضیحات **۷۶۱توکن** وsystemجدید **۱۲۲توکن** به هرورودیtoolsاضافه‌کرد. میانگینطولورودیtoolsبه‌ترتیب۵۴۰٫۲۸،۱۳۰۱٫۲۸،۶۶۲٫۲۸،۱۴۲۳٫۲۸توکن بود؛ اینقیمت ورودی هم‌زمان با نتیجهثبت شد. اثرخالصمعناازطولجدا نشده؛ زمانcellها۲۶۲٫۸۰،۳۸۱٫۵۹،۳۰۳٫۰۵،۳۹۵٫۷۳ثانیه وترتیب ثابت بوده، پس causalbenchmarkسرعتنیست.

## تصمیم
**این تغییرات به‌عنوان راه‌حل مشکل محصول یا جایگزین تنظیم فعلی تأیید نشدند.** موفقیتworkflow فقط موفقیت اجرای ممیزی است. فرضعملی«شرحschema/clarification به‌تنهایی مشکل را حل می‌کند» ردشد؛ بهبودliteralواقعیِهمینمواردپنهان نشد، ولی بهعموم تعمیم داده‌نشد.

پسازرد، منابعM-IFEval وPOSIXبازپژوهی شدند؛ تفاوت زبان/نوع‌دستور وحساسیتpromptراانگیزهٔتفکیکآزمونمی‌دهند، نه اثباتعلتخاصاینمدل یا تضمینfewshot. هیچfewshot/keywordrouter/بازآموزیخودکار اجرا نشد.

قدمبعد پیشنهادی وهنوزاجرانشده: جداسازی حداقلی «فهم/کپی موضوعفارسی بدونtools» از «انتخابengineباqueryآماده»، باکنترل‌هایEN/FA وبدونتزریقپاسخ‌مرجع درآزمونمحصول؛ اینوظایف تشخیصی‌اند نه جایگزینrouteاصلی. ابتداپروتکل قفل شود؛ ایننتیجهبه‌تنهایی افزایشepochیاتعویضbaseرا توجیه نمی‌کند. آزمون مستقل نهایی همچنان لازم است؛ همه۶۰موردفعلیdevelopmentاند.

مرحلههمچناناصلاح۵/کیفیت۶؛ منبع/Golden/schema/baseدست‌نخورده، هیچtrain/merge/export/publicationیاrunفعال باقی نیست.

منابع روش: https://huggingface.co/docs/transformers/chat_extras ؛ https://docs.github.com/en/rest/actions/workflows ؛ https://github.blog/changelog/2025-06-03-releases-now-expose-digests-for-release-assets/ ؛ https://aclanthology.org/2025.findings-naacl.344/ ؛ https://aclanthology.org/2024.findings-emnlp.852.pdf
