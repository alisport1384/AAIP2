# نتیجهٔ آموزش مشترک موضوع/نوع منبع/فراخوان

ران:https://github.com/alisport1384/AAIP2/actions/runs/47502842981

کد/پروتکل27312cf؛workflow441843589؛draft470176764. CI:241پاسو5هشدار. اجرایGitHubsuccess؛قبولیpilot=False؛release_approved=False.

## اجرای واقعی
48step،CPUfp32چهارthread،train1804.38ثانیه؛کلtrain/evalپسازلودابتدایی3083.54ثانیه. ۳۸۰generationقبل/بعد،۵۷۶مواجههآموزشیبا۳۴۴ردیف.۹۶route/۹۶extract/۹۶intent/۲۴direct/۳۲echo؛مواجهه۱۹۲/۹۶/۹۶/۹۶/۹۶. freshbase468938755؛qvLoRAr8alpha16seed42AdamWlr.0003wd0clip1. هدف.4route(field.5engine/.25query/.25rest)+.2extract+.1intent+.15direct+.15echo؛همهtrainهاTOOLSدارند.

اینمداخلهتغییرچندعاملداده/وزن/stepsومواجههاست،نهاثباتعلیتauxیامقایسهٔخالصتعدادموضوع‌ها. قالب‌هایآموزشیخودساختهوتک‌نویسنده‌اند،داوریانسانیمستقلندارند. دوheldtopicجدیدازtrainاینرانجدااندولیباگرما/هوادرارزیابی‌هایقبلیارتباطمعناییدارند؛ادعایبکربودندرکلپروژهنداریم. auxقالبدستوراصلیtrainرااستفادهمی‌کند؛تعمیمآنقالبآزمودهنشد.

## مجموعهٔ اصلی؛۱۲trainroute،۶direct،۲۴heldrouteجدید،۱۲control
|بخش|پایه|آموزش‌دیده|
|---|---:|---:|
|train_route|1/12|10/12|
|train_direct|2/6|5/6|
|held_route|2/24|8/24|
|controls|3/12|8/12|

## مجموعهٔقدیمیrouting؛development
|بخش|پایه|آموزش‌دیده|
|---|---:|---:|
|held_route|2/24|7/24|

## auxiliaryرویheldجدید؛موضوع و نوع منبع،باTOOLS
|بخش|پایه|آموزش‌دیده|
|---|---:|---:|
|en/extract|12/12|12/12|
|en/intent|2/12|6/12|
|fa/extract|0/12|5/12|
|fa/intent|1/12|4/12|

## رگرسیونحفظدستورقدیمی؛development
|بخش|پایه|آموزش‌دیده|
|---|---:|---:|
|with_tools/en/echo|3/8|8/8|
|with_tools/en/extract|5/8|6/8|
|with_tools/fa/echo|3/8|8/8|
|with_tools/fa/extract|1/8|5/8|
|no_tools/en/echo|4/8|8/8|
|no_tools/en/extract|3/8|7/8|
|no_tools/fa/echo|6/8|6/8|
|no_tools/fa/extract|4/8|3/8|

## گیت‌هایازقبلثبت‌شده
```json
{
  "train_route": true,
  "train_direct": true,
  "held_route": false,
  "controls": true,
  "retention_floor": false,
  "retention_no_lost_base": false,
  "auxiliary_semantic": false,
  "legacy_route": false
}
```
controlsپاسپایهٔازدست‌رفته:`[]`.
retentionپاسپایهٔازدست‌رفته:`["retention-v1-wetland-en-3", "retention-v1-coast-fa-3", "retention-v1-insect-fa-0", "retention-v1-garden-fa-3"]`؛شناسهٔتکراریوقتییکپرسشدرهردوشرطTOOLS/noTOOLSباختهباشدممکناست. rawشرطوپاسخهرردیفراجدا نگهداشته‌است.

گیت‌هاثابت‌اند؛موفقیتجمعنمی‌تواندافتنمونه‌به‌نمونه،زبانخاص،یاموتور/موضوعغلطراپنهانکند. نهalias/scoreپسازنتیجهعوضشدونهpromptسوییپشد. نتیجهتکمیلDPO/challenger/داوریا۳۲بیتنیست؛actualsearchدراینراناجرانشد. درصورتشکستepochبیشترخودکاریاpublishانجامنمی‌شود.

## شواهد
هر۶آرشیوremote(دوcheckpoint،دوprogress،before،evidence)درحافظهدانلود،سایز/SHA256تأیید؛reportdraftباartifactCIbyte-identicalشد. checksumهادرresult-metrics.json. checkpointهاoptimizer/TorchRNGدارند؛resumeکاملتستنشده. آرشیوسنگینمحلینساختیم،مبدأ/schema/Golden/وزنbaseبدونتغییراند. گزارشمرجعفعالیتdocs/ACTIVITY-AND-CHECKPOINT-fa.mdاست.

## نتیجهٔ اجرایی و نمونه‌های نقض
**نامزد با وجود بهبود، رد شد.** trainroute۱۰/۱۲(فارسی۵/۶وانگلیسی۵/۶)گیتخودرابه‌سختیپاسکرد؛امّاheldجدید۸/۲۴(FA۳/۱۲وEN۵/۱۲)وlegacy۷/۲۴(FA۴/۱۲وEN۳/۱۲)بودند. trainمجموعهٔجدیداستونبایدعدد۱۰/۱۲آنراباtrainprobeقدیمیهمانمجموعهمقایسهکرد.

auxجدید:extractEN۱۲/۱۲حفظشد،extractFA۰→۵/۱۲،intentEN۲→۶/۱۲وintentFA۱→۴/۱۲. فارسیپیشینزیادبهcapمی‌رسید؛پسازآموزشهیچcapدراین۴۸خروجینبود. کاهشcapواقعیاست،امّاexactپایینرامجازنمی‌کند. فارسیheldموضوعجزیره‌هایگرماییشهریدراغلبauxextractبه«جزیره‌های گرمایی»کاهش‌یافت؛اینفقطتفاوتاملایییامترادفنیست،یکجزءموضوعحذفشده‌است.

retentionجمع۲۹→۵۱/۶۴شد(نامزدقبلیرویهمینretention۳۹/۶۴بود،ولیrecipeمتفاوتاستوعلیتتک‌عاملنتیجهنمی‌دهیم). باTOOLS،echoهردوزبان۸/۸شد؛extractFA۵/۸شدولیحد۶/۸راپاسنکرد. بدونTOOLS،extractFA۳/۸بود. چهارپاسپایهخرابشد:withTOOLSعبارت`wetland conservation`به`conservation`؛noTOOLS«سیلاب ساحلی»به«ساحل»،«مهاجرت حشرات»به«مهجرت حشرات»و«باغ‌های شهری»به«باغ». اینگیتسختعدم‌افتازقبلثابتبودوباخوشحالیشدنبهجمع۵۱/۶۴حذفنشد.

controls۸/۱۲شدوهیچ‌یکاز۳پاسپایهخرابنشد؛اینبه‌معنیقبولیتمامcontrolsنیست. مدلدرheldجدیددوخروجیJSONباquery/engineدرستولیبدونwrapperموردقراردادداد؛scorerراپسازنتیجهبراینجاتآن‌هاعوضنکردیم.

### تفکیک توصیفی خطا، نه گیت جدید و نه oracle اجراشده
بعدنتیجهرویهمانrawوشروطscorerقدیمی،از۲۴heldجدید۲۲فراخوانتکیwebمعتبر،۲۱queryدارایموضوعمجاز،۸engine+queryصحیح؛۱۳موردqueryدرستولیengineغلطبود. درlegacy۲۲معتبرتکی،۱۸queryدرست،۱۱queryدرست/engineغلطو۲engineدرست/queryغلطبود. اینتفکیکپسینبرایفهممانعموجوداست؛گیتاصلیعوضنشدوهیچoracle/مدلجدیدی اجرا نشده است.

مثالانگلیسیخواست«downloadable program source repositories»درباره`urban heat islands`،ولیengine=`news_wiki`داد؛auxintentهماندرخواست=`arxiv`بود. پسfallbackسادهٔاستفادهازخروجیintentنیزبه‌عنوانراه‌حلاینشکستتأییدنمی‌شود؛اینطبقه‌بندیخودشضعیفاست. این‌کهدونمودارازیکrecipeبهترشده‌اند،جداسازیعلیتauxیامیزانهمبستگیخطاهابینheadهانکرده‌است.

## پژوهش پس از رد و تصمیم مرحله بعد
پسازردگیت‌هاToolRobustBench2608.23635وکارسطحصورت2510.08616پژوهیشدند. پژوهشمرحله‌ایابزاربهتفکیکانتخاب/argument/اجراکمکمی‌کند،نهاثباتاینکهقانوندستییادادهٔبیشترحتماًدرماناست. نتیجهٔهمینrawهمنشانمی‌دهدموضعجدیدیبرایبهبودوجوددارد:تفاوتنوعمنبعبدونعوض‌کردنموضوع. راهبعدبایدپوششمعناییعبارت‌هایمنبعومثال‌هایتمایزی/نفیراپیشآموزشممیزیکند؛فقطتکراراین۴۸stepیامپ‌کردنکلمهٔآزمونبهengineنباید«حل»نامیدهشود. حفظمهارتفارسیهمچنانشرطهمزمانمی‌ماند.

اینپیشنهادهنوزدررانبعدیپیاده/اجرانشدهوهیچسوییپخودکارانجامنشد. دادهٔheldجدیدبعدازمشاهدهdevelopmentاست؛نبایدپسازاصلاحاتعلیهآن،موفقیتبعدیرابنچمارکمستقلنامید. ارزیابیبزرگتر/مستقلومحصولواقعیهنوزباقیاست. مرحلههمچناناصلاحفاز۵/آموزشفاز۶است؛بهفازانتشارنرفته‌ایم.

منابعپسازنتیجه:
https://arxiv.org/abs/2608.23635
https://arxiv.org/abs/2510.08616
https://docs.github.com/en/rest/releases/assets
