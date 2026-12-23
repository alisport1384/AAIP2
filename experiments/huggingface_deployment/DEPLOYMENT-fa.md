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
