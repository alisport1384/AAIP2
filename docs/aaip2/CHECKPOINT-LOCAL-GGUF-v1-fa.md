# checkpoint — بارگذاری GGUF از فایل دستگاه
شناسه: `aaip2-local-gguf-v1`

درخواست کاربر: آیا می‌شود مدل را از دو فایل ذخیره‌شدهٔ دستگاه بارگذاری کرد و دانلود نکرد؟ گزینهٔ پیشفرض به local تغییر کرد. هر دو فایل کامل core396704608bytes وcritic2309728bytes لازم‌اند؛ فایلpartیاSHAجایگزینGGUFنیست. tokenizer/configدرGGUFهستند و فایل مدل اضافی لازم نیست.

URLهمان https://aaip2-research.mkm-agent.workers.dev است. Cloudflareversion=e100cffd-f00a-4ec3-ac66-a9c8c64677c9 . شاخهٔlocalازFileAPI وengine.loadModel([coreFile]) وLoRAblobاستفاده می‌کند؛ نهOPFSکپی و نهupload/fallbackdownloadوزن. درصورتنبودفایلخطایواضحمی‌دهد. اندازه/GGUFheaderهردو وSHA256کاملcriticبررسی می‌شوند؛ SHAکامل400MBcoreدرمرورگر محاسبه نمی‌شود. اینترنتبرایruntimeاولیه و جست‌وجوهنوزلازماست؛وعدهٔofflineکاملنداریم. فایل‌هاپسازrefreshممکن استنیازبهانتخابمجددداشتهباشند.

تستواقعیChromiumازoriginعمومیباFileهایواقعیانجامشد. تمامدرخواست‌هایHF/GGUFمسدودبودند؛هیچدرخواستیبرایوزنثبتنشد. coreRuns=1وcriticRuns=1،storageMode=local-files-no-network؛تنهاPOSTشبکه/api/searchباJSONکوچکبود،نهuploadفایل. نبودفایلهمبدونnetworkfallbackتستشد. صفرpageerrorوعدمoverflowدرعرض390پیکسل. 12unitTestپاسشد. کیفیتخودمدلهنوزتأییدنشده؛درنمونهٔlocal،draftردشدونقلمنابعنمایشدادهشد. تغییرمحلخواندنوزن،کیفیترااصلاحنکرده است.

شواهد: experiments/cloudflare_browser/local-files-browser.json و local-unit-tests.txt و تصاویرlocal-files. کد: deploy/cloudflare-browser/local-files.js،main.js،index.html وtest_local_browser.py. تستnetworkقبلیصریحاًmode=networkراانتخابمی‌کندتاغلطادچارdefaultجدیدنشود. هیچآموزش،خریدیاحذفشواهدانجامنشد. اسنادودادهٔخصوصی/کلیدهادرGitواردنمی‌شوند.
