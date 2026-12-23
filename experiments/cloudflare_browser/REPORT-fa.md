# استقرار Cloudflare رایگان + اجرای واقعی مدل در مرورگر

## درخواست و نتیجه
کاربر پس از قطع backendموقت گفت «خب انجامش بده» و credentialکلادفلر فرستاد؛ اجرای معماری پیشنهادشدهٔ UI/جست‌وجو رویCloudflare و مدل در مرورگر مجاز شد. آدرس:

https://aaip2-research.mkm-agent.workers.dev

CloudflareWorker و staticassets وKVباهمان حساب ساخته شدند؛ هیچ خرید، ارتقای پلن، Container،GPU یا آموزش تازه انجام نشد. این **اجرای مدل روی سرور رایگان Cloudflare نیست**؛ inferenceواقعاً روی دستگاه بازدیدکننده انجام می‌شود. وابستگی به سرور موقت/tunnel حذف شد. وزن‌ها ازHFبارگیری می‌شوند؛ بنابراین دسترسی شبکه بهHFهنوز لازم است.

## تحقیق پیش از اجرا
- https://developers.cloudflare.com/workers/platform/limits/ — حافظه وCPUWorkerبرایLLMمحلی کافی نیست؛ assetفردی25MiBمحدودیت دارد.
- https://developers.cloudflare.com/containers/pricing/ — ContainersرویFreeارائه نمی‌شود؛ انتخاب نشد.
- https://developers.cloudflare.com/workers-ai/features/fine-tunes/loras/ — LoRAفقطبرایپایه‌هایپشتیبانی‌شده است؛ برایGGUFفعلیمسیرجایگزین انتخاب نشد.
- https://github.com/ngxson/wllama — مرورگرWASM/CPU،LoRAوcompatbuild؛ نسخهٔnpm4.1.0واقعاًنصب و APItypes/کدآن بررسی شد.

## پیاده‌سازی
- UIفارسیresponsive،progressدانلود،لغودانلود،unload،cacheاختیاری و خطای واضح برای فضای ناکافی.
- هستهٔQ4حدود396.7MBوLoRAنقاد2.3MBازrevisionثابتHFبارگیری می‌شوند. SHA256آداپترقبل ازبارگذاری باWebCryptoمقایسه می‌شود؛ نسخهٔهسته باrevisionثابت و شواهدSHAقبلی تثبیت شده است.
- wllamaوcompatWASMهمانoriginسرو می‌شوند؛ به‌ترتیب10.1و16.8MB،هرکدامزیر25MiB.
- COOP=same-origin وCOEP=require-corp؛تستcrossOriginIsolated=trueوCPU/WASM2thread. n_gpu_layers=0؛GPUکاربر هم اجباری نیست.
- هرپیام POSTبه/api/search؛EdgeSearchاول،Tavilyفقطخطا/نتیجهٔخالی. سپسLoRAنقادscale1برایrelevance،coreباscale0برایdraft. نبودevidenceمانعgenerationاست.
- کنترلcitation/repetitionفقطقالب است؛ صحت‌سنجی معنایی نیست. خروجی ردشده بانقل مستقیم منابع و برچسب روشن جایگزین می‌شود.
- هیچ shell/vault-write یا اجرای فرمان از متن مدل وجود ندارد.
- کلیدTavilyفقطCloudflareWorkerSecretاست؛credentialکلادفلر درenvخصوصی ابزار استقرار بوده و واردsource/HTMLنشده است.
- KVفقطشمارندهٔتاریخ/تعدادTavily،بدونمتن سؤال. سقف30روزانهbest-effortاست،نهضمانتقطعیbilling،چونKVeventuallyconsistentاست. محدودیت10درخواست/دقیقه/IPنیزper-isolateاست. observabilityدرconfigخاموشاست. درخواست‌هاازquotaرایگانWorker/KVوquotaموتورهایجست‌وجومصرفمی‌کنند.

## آزمون‌های موفق واقعی
1. URLعمومیHTTP200؛healthدارایinference=browser-only،tavily_configured=trueوquota_storage=true.
2. EdgeSearchواقعیازWorkerمنتشرشدهHTTP200ومنابعقابلاستفاده برگرداند.
3. درتستJSهمانتابعsearch،فقطخطایEdgeشبیه‌سازی شد وTavilyواقعاًازشبکه فراخوانی شد؛4منبعبرگشت. `real-tavily-fallback.json`. اینراقطعیواقعیEdgeننامیدیم.
4. انگلیسی: مرورگرواقعیChromiumباprofileمعمولی/cache،هستهونقاد رابارگذاریواجراکرد؛coreRuns=1وcriticRuns=1،review=critic_adapter_executed،searchHTTP200؛زمانیکنمونه31.4ثانیه. JSON:browser-english-success.json.
5. فارسی،رویdeploymentنهایی55ff73ab-d0a2-4adf-9301-688f6d246e22:cacheمجددبارگذاریشد؛coreRuns=1وcriticRuns=1،Edgeموفق،زمانیکنمونه71.5ثانیه؛پاسخ فارسیازgateردشد وsource_excerpts_fallbackنمایشدادهشد. JSON:browser-persian-success.json. اینسرعتbenchجامعنیست.
6. page_errors=[]وموبایل390پیکسلhorizontaloverflow=false. بارگذاری کش‌شده درتستبعدیواقعاًکارکرد،نهصرفوجودفایل.
7. هشتunit‌testدرNodeموفق:ترتیبجست‌وجو،fallbackخطاوempty،نبودکلید،سقفKV،URLامن،Origin،think/citation. buildproductionموفق.

## شکست‌ها و مثال‌های نقض حفظ‌شده
- اولینتستخصوصیOPFSخطایQuotaExceededداد. حتیestimateدهGiBهممثالنقضداشتوwriteواقعیشکستخورد؛صرفestimateراهحلنبود.
- مسیرBlobبدونcacheدرمحیط1.9GiBباعثcrashRendererشد. یکattemptاولیهٔpersistentهمقبل ازاجرایکاملcrashکرد. هیچادعایسازگاریعمومیدستگاه2GBنداریم.
- درنهایتprofileمعمولیرویدیسکباcacheصریحاًفعال،همبارگذاریوهمinferenceانگلیسیوفارسیراگذرانید. cacheپیشفرضفعالوmemory-onlyاختیاریبااخطارمصرفRAMاست. اگرcachequotaشکستبخوردبه‌طورپنهانیبهمسیرپرحافظهمنتقلنمی‌شویم؛خطایراهنماداده می‌شود.
- healthبلافاصلهپسازثبتSecretلحظهایتنظیم‌نشدهویکPOST404دیدهشد؛درخواست‌هایبعدپسازانتشارپیکربندیhealthtrueوPOST200شدند. وضعیتنهاییجداگانهثبتشد.

## کیفیت: هنوز رد/تأییدنشده
پاسخانگلیسیباوجودcitationادعاهایغلطمانندپایتخت‌بودنفقطتا1930ویامرتبط‌کردنشهرباپایتختاتحادیهاروپاداشت. پاسخخامفارسیعبارت‌هایبی‌ربطوتکراریداشت. gateقالبفارسیراگرفتولیgateمعناییجامعنداریم. **مشکلاستقراررفعشد؛مشکلکیفیتخودمدلرفعنشده است.**نقادهمتضمینکیفیندارد. هیچآموزشجدیدیاتغییرrecipeانجامنشد.

## راهنمای مصرف‌کننده
درChrome/Edgeجدید،پنجرهٔمعمولی،باRAMوفضایآزادکافی:
۱. URLجدیدرابازکن. ۲.cacheرافعالبگذار. ۳.«بارگذاریمدلرویدستگاه»رابزنودانلوداولیهحدود400MBرابهپایانبرسان. ۴.بعدازآماده‌شدن،پرسشبفرست. تولیدبهCPUدستگاهوابستهاستوممکناستبیشازیکدقیقهطولبکشد. کیفیتپاسخهارابامنبعبررسیکن.

ARMv7،تلفن2GB،حالتخصوصی،Safariومسیرmemory-onlyدستگاهکم‌حافظهتأییدنشده‌اند. سازگاریوuptimeنامحدودوعدهدادهنمی‌شود؛نسخهٔنهاییبهزنده‌بودنمحیطArenaوابستهنیست.
