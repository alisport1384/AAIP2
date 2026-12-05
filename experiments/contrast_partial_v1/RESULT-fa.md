# ارزیابی checkpoint۲۴ — سنجش تمام شد، این checkpoint گیت کیفیت را پاس نکرد

**۲۱۴خروجیواقعیبدونآموزشجدیدگرفتهشد.** رویheldجفتیفراخوانصحیح۳/۲۴،فارسی۱/۱۲وجفت‌هایی‌کههردوسوصحیح‌اند۰/۱۲بود. بنابرایناینcheckpointتوجیهکافیبرایا‌دامهٔخودکارآموزشندارد. نتیجهفقطدربارهگام۲۴است؛۴۰ذخیره‌نشدهو۴۸اجرانشدهرااثبات/ردنمی‌کند.

ران:https://github.com/alisport1384/AAIP2/actions/runs/47516786404

کداجراcc69e51،workflow441952892،draft470280296؛CI**۲۴۷تستپاسو۵هشدار**. workflowباfailureتمامشدچونبعدازآخرینgenerationدرaggregationباگداشت؛خروجی‌هاحفظوجمع‌بندیپسازاصلاحبه‌صورتofflineانجامشد. نهworkflowموفقجلوهدادهشدونه۲۱۴تولیدازنواجرانشد.

## هویت checkpoint و مقایسه
baseثابتdraft468938755+adaptercontrast-step-24ازdraft470214443؛training_state.stepواقعاً۲۴assertشد. baseline۲۱۴تولیدران47508190242ازtarتأییدشدهreuseشد. تمامitem/ترتیب/شرطTOOLSقبلوپسازاستنتاجباbaselineدقیقاًمقایسهشدند؛هیچprompt/alias/cap/آستانهبراینجاتپاسخعوضنشد. fp32CPUچهارthread،greedybeam1؛caps۱۹۲برایroute/direct/controlsو۶۴برایliteral. stepارزیابیدرlogاز11:55:04تا12:14:31UTCحدود۱۹٫۵دقیقه(شاملrestore/load)بود؛زمانخالصgenerationبه‌صورتمجزاذخیرهنشد.

آموزشجدیدصفر؛کداجراoptimizer/backward/stepندارد،مدلrequires_gradfalseوevalوgenerationinference_modeبود. **چکversionپایانیپارامترهابه‌علتخطایجمع‌بندیقبلآن،اجرانشد**؛پسفیلدweights_unchanged_runtime_verified=nullاست،نهتأییدشده. اینمحدودیتازادعایصفرupdateدرمسیرکدمجزاست. چکپایانیدرنسخهٔاصلاح‌شدهقبلaggregationمنتقلومستقلذخیرهمی‌شود؛اینمسیرجدیدremoteاجرانشده.

## فراخوان و پاسخ مستقیم
|بخش|پایه|checkpoint۲۴|
|---|---:|---:|
|train_route|1/12|3/12|
|train_direct|2/6|4/6|
|held_route|2/24|3/24|
|controls|3/12|6/12|

legacyheldقدیمی:
|بخش|پایه|checkpoint۲۴|
|---|---:|---:|
|held_route|2/24|6/24|

heldرانpairedsemantic:
|بخش|پایه|checkpoint۲۴|
|---|---:|---:|
|held_route|2/24|7/24|

رویheldجفتی۲۴/۲۴فراخوانمعتبرساختاریبود،امّافقط۴engineدرستوفقط۳engine+queryصحیحداشت. خروجیengineدر۲۲/۲۴مورد`code`ودردومورد`general_web`بود؛اینتمایلخروجیمشاهده‌شده‌است،نهاثباتعلتآموزشیآن. مثال:درخواستپیش‌چاپووارونآنمطالعهٔبالینیهردودرخواستدربارهگندزداییآب،`code`گرفتند. پسوجودkeywordهاییکسانباجابه‌جایینفی/خواستهبهانتخابدرستهردوسومنجربهنشد. هیچcapنهاییheldوجودنداشت؛اینشکستصرفاًقطعخروجینیست.

## جفت‌های held
۰/۱۲جفتدرهردوسوپاسشدند(حدازقبل۹/۱۲). baseهم۰/۱۲بود؛۳پاسپراکندهبه‌معنیآموختنرابطهٔخواسته/ردشدهنیست. سهتقابلآزمودهشد،نهتمامجهت‌های۳۰گانهengine.

## موضوع و نوع منبع در aux
|بخش|پایه|checkpoint۲۴|
|---|---:|---:|
|en/extract|0/12|11/12|
|en/intent|2/12|2/12|
|fa/extract|0/12|2/12|
|fa/intent|0/12|2/12|

ENextractاز۰به۱۱/۱۲رسید،امّاintentEN۲/۱۲ماند؛FAextractوintentهردو۲/۱۲شدند. اینبهبودموضعیاستخراجانگلیسیاست،نهاصلاحrouteیااثباتفهمنفی.

## حفظ دستور قدیمی؛ development
|بخش|پایه|checkpoint۲۴|
|---|---:|---:|
|with_tools/en/echo|3/8|5/8|
|with_tools/en/extract|5/8|2/8|
|with_tools/fa/echo|3/8|8/8|
|with_tools/fa/extract|1/8|2/8|
|no_tools/en/echo|4/8|7/8|
|no_tools/en/extract|3/8|3/8|
|no_tools/fa/echo|6/8|4/8|
|no_tools/fa/extract|4/8|1/8|

جمع۲۹→۳۲/۶۴شدولی**۱۱پاسقدیمی**باختند. controls۶/۱۲شدواز۳پاسپایههیچ‌کدامازدستنرفت؛گیتعدم‌افتcontrolsپاسشد،نهکلکیفیتمحصول. مجموعاندکبهترِretention،رگرسیوننمونه‌به‌نمونهرامجازنمی‌کند.

## گیت‌های از قبل ثبت‌شده، روی checkpoint میانی
```json
{
  "train_route": false,
  "train_direct": false,
  "held_route": false,
  "controls": true,
  "retention_floor": false,
  "retention_no_lost_base": false,
  "auxiliary_semantic": false,
  "legacy_route": false,
  "previous_joint_route": false,
  "counterfactual_pairs": false
}
```
`partial_checkpoint_meets_gates=false`؛`pilot_passed=null`و`training_completed=false`باقیمی‌مانند؛release_approved=false. اجرایناقصقبلیبهآموزشکاملتبدیلنشد.

## خطای واقعی aggregation و رفع آن بدون تکرار تولید
تابعpair_metricsانتظار۱۲جفتheldداشتولیورودیmainعلاوهبرآن۶جفتtrainprobeهمداشت؛۱۸گروهساختودرassertشکست. testقبلیفقطheldراتستمی‌کردوشکلmainمختلطرانمی‌دید. اینباگدرsourcecontrastpilotهمپنهانبود،اماآنرانقبلرسیدنبهaggregationبهبودجهخورد؛امتیازقدیمیمنتشرشده‌ایبااینباگحسابنشدهبود.

پسازمشاهده،راهنمایتفکیکtrain/testوگروه‌بندیسنجهوب‌پژوهیشد؛تابعفقطslice=held_routeرابرمی‌گزیند. تسترگرسیونبا۱۲trainprobeصحیحو۲۴heldغلطحالا۰/۱۲می‌دهد؛پاسtrainنمی‌تواندheldرابالاترکند. scorerتک‌نمونه‌ایوآستانه۹/۱۲عوضنشدند؛اصلاحمرزمجموعهٔازقبلتعریف‌شدهبود،نهتسهیلگیت.

همه۲۱۴rawباهمانscorerموجودباقیماندند؛alignmentهرگروهبررسیوaggregationاصلاح‌شدهofflineرویآن‌هااجراشد. دوتستpartialدربارهinventory/no-updateASTوorder/TOOLS،تسترگرسیونجفت‌هایمختلطوکل۱۳تستمرتبطمحلیپاسشدند؛compileپاس. CI۲۴۷مربوطبهکداجراcc69e51است،نهremotevalidationاصلاحاخیر.

## شواهد پایدار
دوtarموجودpartial-main/partial-retentionدرحافظهباSHA/sizeتأییدوشامل۷JSONrawهمانartifactCIbyte-identicalبودند. rawaux_afterدرartifactCIحفظشد،هرچندfinaltarساختهنشد. reportاصلاح‌شدهبه‌صورتpartial-offline-report.jsonهمراهSHAدردraftتأییدنشده470280296آپلود،دوبارهدریافتوبایت‌به‌بایتتأییدشد. fullreportهمbaselineوهم۲۱۴خروجیجدیدوگیت‌هاوشرحخطارادارد. هیچآرشیوسنگینمحلیایجادنشد.

## پژوهش پس از نتیجه و تصمیم
پسازعدمعبورcheckpoint،2107.00753دربارهمحدودیتCADو2410.10796دربارهنایکنواختبودنرفتارطیinstructiontuningبازپژوهیشدند؛این‌هااثباتعلتاینجایاموفقیتگام۴۸نیستند. مثالنقض«اگر۲۴ضعیفبود،۴۸قطعاًبدتراست»ممکناستادامهآموزشبرخیمهارت‌هارابهترکند؛ولیماوزن۴۸نداریموهزینهٔحدسیاینclaimراتوجیهنمی‌کند. همچنین«فقطچندstepبیشترحتماًحل‌می‌کند»ازایننتیجهاثباتنمی‌شود.

بنابراینresumeخودکاروشروعازصفربرایاینrecipeاجرانشد. شاخهٔcontrastدرcheckpoint۲۴فعلاًبرایادامهٔپرهزینهتأییدنشد. قدمبعدِهنوزاجرانشدهبایدبازبینیطراحیداده/تمایزموتورومبنایمدلبابودجهواقعیباشد؛تکرارتمپلیت/epochبیشتربدونپروتکلجدیدنه. بهترینامتیازهایپیشینهمقبلاًگیتکیفیتراپاسنکرده‌اندوجایگزینقابل‌انتشارنیستند.

مرحلههمچناناصلاحفاز۵/آموزشفاز۶است؛محصولنهایی،DPO/challenger/داور/حافظه/۳۲بیتوactualsearchتأییدنشدند. مبدأ/Golden/schema/وزنbaseدست‌نخورده؛هیچآموزشجدیدیاmerge/export/publish/runفعالدرپایاننیست. مرجعفعالیتdocs/ACTIVITY-AND-CHECKPOINT-fa.mdتکمیلشد.

منابع:
https://docs.pytorch.org/docs/main/notes/autograd.html
https://scikit-learn.org/stable/common_pitfalls.html
https://arxiv.org/html/2107.00753
https://arxiv.org/html/2410.10796v2
https://docs.github.com/en/rest/releases/assets
