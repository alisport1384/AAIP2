# آموزش مشترک موضوع/نوع منبع/فراخوان — پروتکل پیش از نتیجه

## چرا این مداخله؟
نامزدقبلیechoفارسیباTOOLSرا۸/۸کردولیextract۱/۸وheldrouteفارسی۰/۱۲ماند. پسکپیبه‌تنهاییفهمموضوعیاانتخابموتورنیست. اینبارسهخروجیآموزشیجداازهر۹۶درخواستساختهشد:فراخوانکامل،عبارتکاملموضوع،برچسبنوعمنبع. پاسخ‌هاکوتاه‌اند؛زنجیرهٔاستدلالخصوصییاشرحساختگیاضافهنشد.

پژوهشپیشعملGenTool2502.18990بود؛نتیجهآنرویچندمدلبزرگتر،اثباتاینrecipeکوچکنیست. مثالنقض«تنوعفقطبانامتازهکافیاست»الگویواحدباentityswapاست؛پیشساخت2601.17829دربارهتنوعlinguistic/argumentبازپژوهیشد. این‌جاچهارآرایشجملهودومجموعهتعبیرمنبعبه‌طورچرخشیبین۸موضوعو۶موتورتوزیعشد؛اینهنوزتمپلیتدست‌نویساست،نهتنوعمستقل/جامع.

## محدوده و دادهٔ ثابت
فقطAAIP2،CPUfp32چهارthread؛شروعازbase468938755،نهadapterردشده. نهتغییرschema/Goldenنهexport/publish. data/manifest/planدرهمینپوشهقبلرانقفلشدند.
-۹۶route=۸موضوع×دوزبان×۶موتور؛همه۶موتوربرایهرموضوع/زبان،FAqueryفارسیوENqueryانگلیسی.
-۹۶extractهماندرخواست‌هابادستورصریح«فقطموضوع،جستجونکن»؛goldعینعبارتدرمتناست.
-۹۶intentهماندرخواست‌هاباپرسش«کدامبرچسبنوعمنبع،جستجونکن»؛labelیکیاز۶engineاست.
-۲۴directقدیمیبدونتغییر؛۳۲echoازtrainبستهretentionقبلی،نهheld.
مجموع۳۴۴ردیف. نمونه‌هایauxباrouteپرسشیکسانندارند؛هدفآموزشتفکیکخواستکاربراست. همهtrainهاTOOLSدارند،assistant-onlymaskوtokenizer/templateverificationفعالاست. مقصدانگلیسی/فارسیqueryهمانسیاستnativeاست،scoreraliasقدیمیبدونتغییر.

اینپرسش‌هابههدفنمایشنوعمنبعساختهشده‌اند،نهاثباتوجودمقاله/مخزنواقعیبرایهرترکیبموضوعومنبع. actualsearchدراینپایلوتاجرانمی‌شود. دوheldموضوعurbanheatislands/pollenmonitoringپرسشوtopicphraseازtrainاینرانجدااندولیازنظرمعناییباگرما/هوادرآزمون‌هایقدیمیمرتبط‌اند؛ادعایموضوعکاملاًندیدهدرکلپروژهیامدلندارند.

## recipe و سقف هزینه
۴۸step×۱۲microexampleباbatch1:
-۴route،وزنکل۰٫۴؛۱۹۲مواجهه=۲epoch؛
-۲extract،وزن۰٫۲؛۹۶مواجهه=۱epoch؛
-۲intent،وزن۰٫۱؛۹۶مواجهه=۱epoch؛
-۲direct،وزن۰٫۱۵؛۹۶مواجهه=۴epoch؛
-۲echo،وزن۰٫۱۵؛۹۶مواجهه=۳epoch.
برنامهseed42درplan.json؛drop/truncateممنوع. routefieldCEengine/query/rest=.5/.25/.25؛باقیassistantmeanCE. AdamWlr.0003,wd0,clip1؛freshqvLoRAr8alpha16drop0؛seed42. checkpoint۲۴و۴۸باoptimizer/TorchRNG؛resumeکاملتستنشده. سقفtrain۵۵دقیقهپیشهرstepوworkflow۱۲۰دقیقه؛هزینهٔحدسیCPUازرویپایلوتقبلیاستنهتضمینزمان. تفاوتداده،وزن،stepsومواجههچندعاملند؛ablationخالصauxنامیدهنمی‌شود.

## ارزیابی و گیت‌های پیش از نتیجه
قبلوبعدbaselineتازه،greedybeam1؛۱۹۰generationهرمرحله،کل۳۸۰:
۱.۵۴main:۱۲trainrouteprobeهمانموضوعhandدرهردوزبان،۶directprobe،۲۴heldrouteجدید،۱۲controlsقبلی. caps۱۹۲.
۲.۲۴legacyheldrouteقبلیباهمانprompt/scorer؛developmentاست،نهvalidationتازه. caps۱۹۲.
۳.۳۲heldretentionقبلیباوبدونTOOLS=۶۴،cap۶۴. مجموعهٔقبلیاکنونdevelopment/رگرسیوناستومحرمانه/بکرنیست.
۴.۴۸auxheldجدید=۲۴درخواستheld×دوتکلیفextract/intent؛باTOOLS،cap۶۴؛۴sliceزبان/تکلیفهرکدام۱۲. دستورauxهمانآموزشاستولیجملهٔمنبع/موضوعجدابود؛تعمیمقالبauxآزمودهنمی‌شود.

گیت‌هاهمزمان:
- trainroute≥۱۰/۱۲وFA≥۵/۶؛traindirect≥۵/۶؛
- mainheldroute≥۱۸/۲۴وFA/ENهرکدام≥۹/۱۲؛
- legacyheldrouteنیز≥۱۸/۲۴وهرزبان≥۹/۱۲؛
- controlsهیچپاسbaselineازدستنرودوامتیازکلکم‌نشود؛
- هر۸sliceقدیمیretentionحداقل۶/۸،وهیچپاسbaselineازدستنرود؛
- هر۴sliceauxحداقل۹/۱۲exact.

exactاصلی،containsثانویهبرایaux/retention؛توکنcapexactرافیل‌می‌کند. scorerهایقبلیبدونافزودنaliasیاrescoringپسنتیجه. مجموعقابل‌اجرامعتبرجایانتخابengine/موضوعدرستنمی‌نشیند. حتیقبولیهمهگیت‌هاrelease_approvedرانمی‌کند؛نیازبهارزیابیوسیع/انسانیمستقلوترکیبمحصولباقیاست.

اگرردشد،epochیاLRبه‌طورخودکارسوییپنمی‌شود؛خروجی‌ها،مواجههوگیت‌هاخواندهوپژوهشمجددثبتشدهوتصمیمبعدیجداگرفتهشود.

منابع:https://arxiv.org/html/2502.18990 ؛ https://arxiv.org/html/2601.17829v2
