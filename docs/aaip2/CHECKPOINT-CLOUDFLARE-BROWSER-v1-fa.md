# Checkpoint — Cloudflare + browser inference v1

شناسهٔ snapshot: `aaip2-cloudflare-browser-v1`

## درخواست کاربر و تصمیم
کاربر قطع پاسخ‌گویی را گزارش کرد، تحقیق دربارهٔ Cloudflare رایگان خواست و سپس با «خب انجامش بده» و credential پیوست، اجرای معماری پیشنهادی را مجاز کرد. هیچ خرید، ارتقای پلن، آموزش تازه یا تعویض وزن انجام نشد. مخزن قدیمی AAIP/Drive دست‌نخورده است.

## آدرس فعال و معنای «اجرا»
**https://aaip2-research.mkm-agent.workers.dev**

UI، فایل‌های WASM و API جست‌وجو روی Cloudflare Worker/static assets قرار گرفتند. **مدل در مرورگر دستگاه بازدیدکننده اجرا می‌شود، نه روی CPU/GPU سرور رایگان Cloudflare.** backendموقتArenaوtunnelاز مسیر جدید حذف شدند. دسترسی بهHFبرای دانلود اولیه و به سرویس‌های جست‌وجو هنوز لازم است. این آدرس به زنده‌بودن processمحیط وابسته نیست، ولی مشمول quotaهای سرویس‌هاست.

Cloudflare version: `55ff73ab-d0a2-4adf-9301-688f6d246e22`؛Worker:`aaip2-research`. KVnamespace برای شمارندهٔ مصرف ساخته و Tavily در WorkerSecret ذخیره شد. هیچ کلید واقعی در code/HTML/report/Git درج نشده است.

## وزن و آموزش، بدون تغییر
Qwen3-0.6B؛coreSFT4487/coreDPO3229/criticSFT840/criticDPO3229،مجموع11785update؛export50898174032 قبلاً تکمیل و ثبت شده است. هیچ آموزش جدیدی در این فعالیت انجام نشد.

هسته396704608بایت و critic2309728بایت همان فایل‌های قبلی هستند. هر دو ازrevisionثابتHF `bfdee657eb654fe0c521b06792a03b6c22cb9b9a` بارگیری می‌شوند؛ SHAآداپتر در مرورگر کنترل می‌شود. مدل:
https://huggingface.co/AliErfun/AAIP2-Qwen3-0.6B

## قرارداد اجرای پیام
برای هر پیام: EdgeSearch واقعی → فقط هنگام خطا/نبود نتیجه Tavily → LoRAنقادscale1برایrelevance → هستهscale0برایdraft → کنترل محدودcitation/repetition. در نبودevidenceمدل جواب محتوایی نمی‌دهد. خروجی ردشده با برچسب صریح به نقل مستقیم منابع تبدیل می‌شود. مدل هیچshell/vault-write ندارد و متن وب صرفاًدادهٔنامطمئن است.

CPU/WASM با wllama4.1.0 و compatهماننسخه؛n_gpu_layers=0. هدرهایCOOP/COEPدرoriginاصلی،crossOriginIsolated=true و2threadدر تست تأیید شد. UIدرHFباید لینک ورود به Cloudflareدرtabجدید بدهد؛ اجرای آن داخلiframeممکن استcross-origin isolationراازبینببرد.

## تست واقعی نهایی
- buildVite6.4.6و8unit‌testNodeموفق.
- EdgeازWorkerعمومیHTTP200؛Tavilyکلیددار وKVمتصل درhealthتأییدشدند.
- تستfallbackهمانتابعJS:قطعیEdgeفقطشبیه‌سازی شد،ولیفراخوانیTavilyواقعی بود و4منبع داد. تستقطعی واقعیEdgeیاحملهباسرویسراادعانمی‌کند.
- ChromiumمعمولیباOPFS:انگلیسیcoreRuns=1وcriticRuns=1،زماننمونه31.4ثانیه؛فارسیرویdeploymentنهاییcoreRuns=1وcriticRuns=1،زماننمونه71.5ثانیه. بارگذاری مجددازcacheهمواقعاًموفق بود.
- فارسیازgateقالبردشد وsource_excerpts_fallbackنمایشدادهشد. انگلیسیباوجودcitationادعایغلطداشت؛مشکلکیفیتهمچنانواقعی‌است.
- page_errors=[]؛عرض390پیکسل بدونhorizontaloverflow. فایل‌هایJSONوصورتشکست‌ها و تصاویر در `experiments/cloudflare_browser/` هستند.

## شکست‌ها و اصلاحات
private/incognitoباQuotaExceededشکستخورد؛estimateدهGiBازعملکردواقعیwriteپیش‌بینی‌درستنکرد. حالتin-memoryدرمحیط1.9GiBrendererراcrashکرد؛یکattemptاولیهٔpersistentنیزقبل ازاجرایکاملcrashداشت. موفقیتبعدیفقطدربرنامهٔعادیباcacheصریحاًفعالاثباتشد. بنابراینcacheپیشفرضفعالوmemory-onlyاختیاریواخطارRAMدارد. اگرcacheنوشتنراپذیرفت،progressوراهنمایواضحارائه‌می‌شود؛اگرquotaشکستخورد،به‌طورپنهانیبهمسیرپرحافظهمنتقلنمی‌شویم. ARMv7،موبایل2GB،Safariوحالتخصوصیتأییدنشده‌اند.

## حریم خصوصی و هزینه
متنqueryتا300نویسه برایsearchارسال می‌شود؛اطلاعات محرمانه نوشته نشود. generationوتاریخچهرویصفحه است. cacheاختیاری فقط وزن‌هاست. appکدprompt/keyرالگنمی‌کند وobservabilityWorkerخاموش است. limiterدهدرخواست/دقیقه/IP،per-isolateاست؛KVروزانه30Tavily،best-effortاست وبه‌علتeventualconsistencyضمانتقطعیbillingنیست. quotaرایگانWorker/KVوموتورهایجست‌وجومعتبرمی‌مانند؛نامحدودبودنوعدهداده نمی‌شود.

## نقشهٔ کد
- `deploy/cloudflare-browser/`:UI،main.js،quality.js،worker.js،package-lock،wrangler،headers،تست‌هایoffline/شبکه/مرورگر،راهنماولندینگHF.
- `experiments/cloudflare_browser/`:گزارش‌ها،دلیلردفرض‌ها،شواهدواقعیوشکست‌ها.
- `scripts/aaip2_publish_huggingface.py`:به‌روزرسانیشدتاSpaceرابه‌جایbackendقدیمیبهلندینگنسخهٔCloudflareهمگامکند.
- `deploy/huggingface/`:پیاده‌سازیقبلیبااعلامsupersededبرایحفظتاریخچه؛کدقدیمیسرورموقترااستقرارفعالفرضنکنید.
- `configs/ACTIVE-TRAINING.json`:تکمیلآموزشهمچنانtrue؛میزبانیازtemporary-sessionبهCloudflare+browserتغییرکرد،qualityapprovedهمچنانfalse.
- Activityودرختسابقهپیشازappendخوانده وحفظشدند. credentialها/cache/node_modules/dist/uploads/دادهٔخامخصوصیدرGitنمی‌روند. WASMازpackage-lockساختهومی‌شودورویCFمنتشراست؛GGUFازHFمی‌آید.

## گام بعد
کاربرآدرسجدیدرادرChrome/Edgeبه‌روزخارجازحالتخصوصیبازکند،cacheرافعالبگذارد،بارگذاریحدود400MBرابهپایانبرساند،سپسپیامبفرستد. اگرقصدسازگاریدستگاهخاصیوجوددارد،نیازبهتستهماندستگاهاست. رفعکیفیتخودمدلنیازبهبرنامهٔجداگانه‌دارد؛تغییرمیزبانبه‌خودی‌خودآنرارفعنکرده است. هیچآموزشازصفریاحذفcheckpointهایقبلیخودکارانجامنشود.

نتیجهٔpush/tagپسازذخیرهباheadدوردستبررسیشود؛صرفنوشتناینفایلادعایموفقیتpushنیست.
