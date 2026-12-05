# تمایز خواسته/نفی‌شدهٔ نوع منبع — پروتکل پیش از نتیجه

## فرض محدود و مثال نقض
رانقبلheldجدید۲۱queryصحیحاما۱۳queryصحیح/engineغلطداشت. ایننامزددادهٔجفتیباtopicثابتودوعبارتمنبعیکساناضافهمی‌کند؛درهرجفتفقطمنبعخواستهونخواستهجابه‌جامی‌شوند. هرجفتbag-of-wordsبرابرولیengineمتفاوتدارد؛موفقیتیکطرفکافینیست.

پژوهشپیشعمل2610.31483ابزارگزینیو2603.25722دربارهریسکhardnegativeبود؛دومیvisionاستواستناددرمانLMنیست. مثالنقض«counterfactualهموارهتعمیممی‌دهد»یادگیریصرفجایگاه/کلمهٔنفیبود؛قبلساخت2107.00753دربارهشکستCADوبازپژوهی2310.12803خواندهشدند. آموزشمتوازنبه‌تنهاییضمانتتعمیمیاعدمartifactنیست؛نوعمنبع/جایگاه/ترکیب‌هایندیدهبایدسنچیدهشوند.

## ساخت و ممیزی داده
فقطAAIP2،baseثابت468938755؛CPUfp32چهارthread؛وزنbase/مبدأ/Golden/schemaتغییرنمی‌کنند. نهcontinuationازadapterمردودونهgrammar/fallbackدستیاضافهشده.
-۹۶routeعادیازtrainرانpairedsemanticبدونتغییرحفظمی‌شود؛
-۹۶routeجفتی=۸topicقبلی×دوزبان×۳جفتengine×۲سو:general_web/news_wiki،arxiv/pubmed،code/scholar؛
-۹۶extractو۹۶intentازهمان۹۶جفتیدستورصریحبدونجستجو؛
-۲۴directو۳۲echoازtrainقبلی،بدونheld؛کل۴۴۰ردیف.
چهارصورتجملهبین۸موضوعچرخیده،یکصورتدرهردوسویهرجفتثابتاست. دوتعبیرمنبعازtrainقبلیاستفادهمی‌شوند. درممیزیپیشاجرانفی‌هایداخلیعبارتقدیم(مثل«پیش‌چاپ،نهبالینی»)قبلاضافهکردننفیبیرونیحذفشدندتابهزبانتودر‌تووبدتعریفنرسیم. testتعدادنفیEnglishوبربریwordbagهردوسوورابطهlabel/rejectedراچکمی‌کند.

اینsyntheticdataباgoldمتادیتایصریحاست،نهجستجویواقعییاداوریانسانیمستقل. جفت‌هافقطسهتقابلخاصهستندونمی‌توانازآنجمیع۳۰جهتengineیاپایداریهمهٔنفی‌هاپیش‌بینیکرد. فقطbalancedبودنتعدادکلاسبراینبودshortcutکافینیست.

## recipe و مواجهه
freshqvLoRAr8alpha16drop0،AdamWlr.0003wd0clip1seed42؛همهtrainهاTOOLSوassistant-onlymaskوتطبیقtemplate/tokenizer. maxlen1600،نمونهبریده/دراپ‌شدهپذیرفتهنیست. ۴۸step×۱۲microexample=۵۷۶مواجهه،microbatch1:
۶routeباوزنکل.45=۲۸۸مواجهه(۱٫۵epochروی۱۹۲ردیف)؛۲extractبا.15=۹۶(۱epoch)؛۲intentبا.2=۹۶(۱epoch)؛۱directبا.1=۴۸(۲epoch)؛۱echoبا.1=۴۸(۱٫۵epoch).
routefieldCEengine/query/rest=.5/.25/.25؛باقیassistantCE. planseed42/hashقبلrunثبتاست. اینمقایسهتغییرداده/وزن‌دهی/مواجهه‌است،نهاثرمستقلcontrast. steps/lrهمانرانقبلی‌استولیگروه‌هایtrainومواجهه‌هاعوضشده‌اند.
سقفtrain۶۰دقیقهپیشهرstep،workflow۱۲۰دقیقه؛checkpoint۲۴و۴۸باoptimizer/TorchRNG؛resumeکاملتستنشده. افزایشخودکارsteps/LRسوییپبعدردممنوعاست.

## ارزیابی قبل/بعد: ۴۲۸generation
۱.۵۴main:۱۲trainrouteprobeازhandجفتی،۶direct،۲۴heldrouteجفتیازدوtopicجدیدwaterdisinfection/hearingprotectionودوزبان،۱۲controls. cap۱۹۲.
۲.۲۴legacyheldrouteقدیمی+۲۴heldrouteرانpairedsemantic؛هردوdevelopmentقبلاًدیده‌شده‌اند،نهvalidationبکر. cap۱۹۲.
۳.۶۴retentionقدیمی(۳۲×باوبدونTOOLS)،development؛cap۶۴.
۴.۴۸auxheldجدیدهمان۲۴mainheldبادودستورextract/intent،TOOLS،cap۶۴؛هرزبان/task۱۲.
موضوعهایheldازtrainاینرانجداهستندولیمثلاًشنواییبارویاروییصداوربطمعناییدارد؛ندیدهٔمطلقادعانمی‌شود. عبارت‌هایمنبعوآرایشجملهheldازtrainجدااندولیهمهخودساختهومرئی‌اند.

## گیت‌های همزمان، ثابت قبل اجرا
trainroute≥۱۰/۱۲وFA≥۵/۶؛traindirect≥۵/۶؛mainheldroute≥۱۸/۲۴وهرزبان≥۹/۱۲؛هرکدامازدوlegacysetنیز≥۱۸/۲۴وهرزبان≥۹/۱۲.
controlsهیچپاسپایه‌ایازدستنرودوامتیازکلکم‌نشود. retentionهر۸sliceحداقل۶/۸وهیچپاسپایه‌ایازدستنرود. auxهر۴sliceحداقل۹/۱۲. **حداقل۹از۱۲جفتheldبایددرهردوسودرستباشند**؛aggregateنمی‌تواندشکستیکسو رابپوشاند.
exact/scorer/aliasهمانقبل؛capexactرافیل‌می‌کند. هیچscorerنجاتپسینیاافزودنaliasنداریم. حتیقبولیpilotهمrelease_approved=Falseدارد؛محصولسرتاسری/actualsearch/DPO/challenger/۳۲بیتتکمیلتأییدنشده‌اند. heldاینرانپسازمشاهدهdevelopmentمی‌شود،نهخوراکtrainوبرچسبآزمونبکر.

منابع:https://arxiv.org/html/2610.31483v1 ؛ https://arxiv.org/html/2603.25722v1 ؛ https://arxiv.org/html/2107.00753 ؛ https://arxiv.org/abs/2310.12803
