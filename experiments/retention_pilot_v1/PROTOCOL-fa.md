# نامزد محدود حفظ دستور همراه routing — پروتکل پیش از نتیجه

این مداخلهٔ عملی روی خلأ مشاهده‌شدهٔ حفظ فارسی است، نه اثبات علیت یک متغیر. فقط AAIP2،CPUfp32چهار thread،بدون export/publish؛baseثابت draft468938755. از adapterهای مردود شروع نمی‌شود.

## فرض و مثال نقض
افزودن دادهٔ حفظ عبارت ممکن است افت را کم کند. **تضمین نیست**: مدل ثابتِ بدون یادگیری هم مهارت پایه را حفظ می‌کند ولی routing را یاد نمی‌گیرد؛بنابراین همزمان گیت routing داریم. حفظ همان موضوع‌های train هم تعمیم نیست؛retentionheldموضوع/قالب جدا دارد. نسبت نمونه با وزن loss برابر نیست؛هر دو صریح‌اند. دادهٔ قبلی۶۴ردیفی replayواقعی از پیش‌آموزش نیست؛supervised instruction augmentationاست.

پژوهش اولیه CLEAR1811.11682درRLنسبت replayرا الهام می‌دهد،نه عدد آماده برایLM. مثالنقضِحفظبدونیادگیریاین‌کهبازتولیدفقطقدیممی‌تواندplasticityراکمکند؛بازپژوهی2605.26097دربارهLMوLR/replayانجامشد. نتایجآننیزاثباتاینrecipeنیستند. انتخابLR/stepsاین‌جاcandidateمهندسیهزینه‌محدوداست،نهپارامتر‌بهینه/مقاله‌تأییدشده.

## داده و آموزش
۴۸routeو۲۴directازnative_queryبدونتغییر؛FAqueryفارسیوENqueryانگلیسی،پذیرشqueryهمانaliasهایازقبلمجازبدونافزودنبعدنتیجه. ۶۴retentiontrainازبستهcommit4b0b89e؛هیچ‌یکاز۲۴ماتریسقبلیtrainنمی‌شوند.

۲۴step،هرstep۱۲نمونهباmicrobatch1:۶routeباوزنکل۰٫۵؛۲directباوزنکل۰٫۲۵؛۴retentionباوزنکل۰٫۲۵. پس۱۴۴مواجههroute=۳epoch،۴۸direct=۲epoch،۹۶retention=۱٫۵epoch. ترتیبseed42،بدونپدینگ/برشپاسخپذیرفته‌نشده. supervisionفقطassistant؛همهtrainهاباTOOLSمحیطعملی؛routefieldweightsengine/query/rest=.5/.25/.25.

LoRAتازهq/v,r8,alpha16,drop0؛AdamWlr.0003,wd0,clip1,seed42. اینrunهمزمانداده/LR/steps/weightsراتغییرمی‌دهد؛مقایسهباnativeراablationخالصreplayنمی‌نامیم. سقفtrain۵۰دقیقه(کنترلپیشهرstep)،workflow۹۰دقیقه؛checkpointدر۱۲و۲۴باoptimizer/TorchRNG،resumeکاملآزمو‌نشده. دراینرانجستجویپارامتر/تکرارخودکارنیست.

## ارزیابی و گیت‌های ثابت
قبلوبعدرویهمان۵۴درخواستقبلی(۱۲trainprobe،۲۴heldroute،۱۲controls،۶directدرهمان۱۲probe)؛به‌علاوه۳۲retentionheldدوزبان×دوتکلیف×دوform×چهارموضوع،هریکباTOOLSوبدونTOOLS=۶۴درخواست. مجموع۲۳۶generation. retentiongreedymax64،route/directgreedymax192؛scorerهایثابتقبلیبدونتغییر. exactاصلی؛containsثانویه. حدتوکنexactرافیل‌می‌کند.

گیت‌هاهمزمان:
- trainroute≥۱۰/۱۲وفارسی≥۵/۶؛traindirect≥۵/۶؛
- heldroute≥۱۸/۲۴وهرزبان≥۹/۱۲؛
- controlsهیچپاسپایه‌ایازدستنرودوامتیازکلکم‌نشود؛
- درهر۸slice retention(TOOLS/noTOOLS×FA/EN×echo/extract)،حداقل۶/۸exact؛هیچپاسپایه‌ایدرهیچشرطازدستنرود.

گیت retentionکامل‌بودنزبانرانمی‌سنجد. داده‌هاخودساخته/تک‌نویسندهوموضوع‌هادرکدمشهودند؛heldازtrainجدابودنامابه‌معنایداوریانسانیمستقلیاارزیابیمحرمانهنیست. تمامheldrouteهاقبلاًdevelopmentشده‌اند. نتیجهقبولیpilotمجوزreleaseنیست؛release_approvedهموارهfalse.

اگرردشد،قواعدتغییرنمی‌کنندوبهافزایشخودکارepochنمی‌رویم؛قبلتصمیمبعدیخروجی‌هاوtradeoffبررسیوبازپژوهیمی‌شوند. Golden/schemaومبدأدست‌نخورده‌اند.

منابع:https://arxiv.org/pdf/1811.11682 ؛ https://arxiv.org/html/2605.26097v1
