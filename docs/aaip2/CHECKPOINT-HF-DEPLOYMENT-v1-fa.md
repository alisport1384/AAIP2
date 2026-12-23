# چکپوینت قابل ادامه — پایان آموزش و انتشار آزمایشی Hugging Face

شناسه: `aaip2-hf-deployment-checkpoint-v1`

## آخرین خواستهٔ کاربر
«تمام تغییرات و اسناد و کدها تا اینجا پوش کن و چکپوینت رو ثبت و پوش کن». پیش از آن، انتشار عمومی مدل و رابط چت، اتصال EdgeSearch با fallback به Tavily و تست واقعی را خواست. عمومی‌بودن مدل و UI را تأیید کرد. خرید سرویس یا آموزش تازه در این فعالیت انجام نشد.

## وضعیت آموزش و وزن‌ها
- CPU-only؛ پایهٔ رسمی Qwen/Qwen3-0.6B با revision ثابت قرارداد آموزشی.
- coreSFT4487 → coreDPO3229 → criticSFT840 → criticDPO3229، مجموع۱۱٬۷۸۵update تکمیل شد.
- export50898174032 موفق است. در این ثبت، metadata ران و وجود آخرین checkpointهای جفت‌شدهٔ archive+SHA از API احرازشده دوباره بررسی شد؛ شواهد `experiments/huggingface_deployment/training-completion-api-evidence.json`.
- ریشه470988010با1000asset حفظ شده؛ shardهای481175441و485949222هرکدام900asset و489983502با460asset وجود دارند. هیچ پاکسازی تازه یا حذف checkpoint انجام نشد.
- coreGGUF396704608بایت،SHA256=a94bfd3c6c4080319137266444cf79a68551847176a3bafc8830649a1c591383.
- criticGGUF2309728بایت،SHA256=66868db3e56fed5a9b0f9c557cf82314f75e8bd146984ef49b081b8192f2bb81.
- دانلود و ممیزی بایتی بسته و هر دو فایل در بررسی قبلی انجام شده؛ در فعالیت ذخیرهٔ حاضر، آن نتیجه حفظ و inventory تکمیل دوباره بررسی شد، نه ادعای دانلود کامل مجدد.
- وزن‌های بزرگ در Git عادی تکرار نمی‌شوند؛ در HF و draftهای قبلی GitHub موجودند. optimizer/RNG و دادهٔ خام خصوصی، عمومی منتشر نشده‌اند.

## آدرس‌ها
- مدل: https://huggingface.co/AliErfun/AAIP2-Qwen3-0.6B
- Space: https://huggingface.co/spaces/AliErfun/AAIP2-Chat
- رابط مستقیم: https://alierfun-aaip2-chat.static.hf.space
- نمونهٔ backend موقت: https://caught-fighters-dependence-supported.trycloudflare.com
- دانلود GitHub: در release draft با نام AAIP2 Qwen3 — final GGUF download؛ دسترسی draft مستلزم حساب دارای مجوز است.

آخرین تست قبلی هر چهار endpointHTTP200 داشت و CORSبرایstatic.hf.spaceمجازبود. این مشاهده، تضمین زنده‌بودن server در آینده نیست. لینک‌های UI/مدل دائمی‌تر از tunnel هستند؛ پردازش inference مستقل دائمی هنوز فراهم نشده است.

## نقشهٔ کد ثبت‌شده
- `deploy/huggingface/index.html`: UI فارسی راست‌به‌چپ، responsive، تاریخچهٔ درون حافظهٔ صفحه، نمایش منابع و وضعیت، انتخاب backend بدون کلید.
- `deploy/huggingface/server.py`: سرور FastAPI، بارگذاری Q4 و تعویض LoRA نقاد، جست‌وجوی اجباری هر پیام، محدودیت نرخ، عدم generation بدون evidence، کنترل محدود تکرار/citation.
- `deploy/huggingface/Dockerfile` و `requirements.txt`: اجرای مستقل روی میزبان مناسب.
- `deploy/huggingface/test_tools.py`: تست‌های host بدون شبکه یا وزن مدل.
- `deploy/huggingface/model-card/`: متن کارت مدل، manifest و SHA sidecarها؛ نه فایل‌های بزرگ وزن.
- `scripts/aaip2_hf_browser_test.py`: بازتولید آزمون مرورگر؛ نیازمند browser و backend زنده است و API جست‌وجو را مصرف می‌کند.
- `scripts/aaip2_publish_huggingface.py`: انتشار مجدد با HF_TOKEN محیطی؛ فقط static Space می‌سازد و سخت‌افزار پولی درخواست نمی‌کند. TAVILY_API_KEY اختیاری فقط به Secret می‌رود. مسیر مدل با --weights-dir داده می‌شود.
- `experiments/huggingface_deployment/`: خروجی واقعی تست‌ها، خطاهای کیفیت، اسکرین‌شات‌ها و گزارش تطبیق فایل‌ها.
- `configs/ACTIVE-TRAINING.json`: از ادعای قدیمی runفعال3512 به تکمیل واقعی آموزش/export و محدودیت‌های deployment اصلاح شد.

## قرارداد اجرا و داده
برای هر پیام، EdgeSearch واقعاً فراخوانی می‌شود؛ fallback Tavily فقط هنگام خطا/نتیجهٔ خالی است. سپس نقاد relevance را بررسی و core متن می‌سازد. هیچ shell، vault-write یا تغییر فایل از متن مدل اجرا نمی‌شود. شواهد وب untrusted هستند. تاریخچه فقط در حافظهٔ صفحه است؛ پرسش برای search-provider ارسال می‌شود. کلیدها در محیط خصوصی و HF Secrets هستند؛ هیچ توکنی در Git/HTML/گزارش درج نمی‌شود. سقف پیش‌فرض200chat و30Tavily روزانه، یک درخواست همزمان. این سقف با ارتقای امنیت production برابر نیست.

## نتیجهٔ واقعی تست و موارد ردشده
- بارگذاری و اجرای واقعی هسته و آداپتر نقاد روی CPU موفق.
- EdgeSearch واقعی موفق؛ تست Tavily شامل قطع **شبیه‌سازی‌شدهٔ Edge** و درخواست **واقعی Tavily** بود؛ این تمایز در گزارش حفظ شد.
- فارسی: جمله‌های نامرتبط و تکراری، بدون citation؛ شکست کیفیت. در تست نهایی، fallback به نقل مستقیم منابع با برچسب صریح فعال شد.
- انگلیسی: citation تولید شد ولی ادعای تاریخی بی‌پشتوانه هم دیده شد؛ ارجاع به‌تنهایی صحت را اثبات نمی‌کند.
- UI از Space واقعی در Chromium با پیام end-to-end تست شد؛ صفرخطایJavaScript و بدونhorizontaloverflowدرعرض390پیکسل. زمان نمونه13.75ثانیهٔانگلیسی و24.6ثانیهٔفارسی benchmarkجامع نیست.
- در فعالیت ذخیرهٔ جاری، سه unittest مربوط به لینک امن، حذف think و توقف generation بدون evidence دوباره موفق شدند؛ syntax سرور/ابزار انتشار/تست مرورگر کنترل شد. این فعالیت آموزش یا ادعای benchmark تازه ندارد.
- فرض «Docker Space رایگان برای این حساب قابل ساخت است» با HTTP402 رد شد؛ PRO لازم بود. هیچ پرداختی صورت نگرفت. راه‌حل فعلی static UI با backend موقت است، نه دورزدن محدودیت HF یا ادعای میزبانی دائم.

## تطبیق نسخه‌ها و حفظ سابقه
نسخهٔ اصلی مخزن از main احرازشده دریافت شد. سه فایل محلی با remote اختلاف داشتند: Activity،ACTIVE-TRAINING وSTATUS. تاریخچهٔ remote حفظ و ورودی تکمیلِ محلی که pushنشده بود به Activity افزوده شد؛ headerهای وضعیت جاری بدون حذف تاریخچه اضافه شدند. کدهای آموزشی محلی با remote اختلاف نداشتند. فایل‌های محلی قدیمیِ خام Actions (.zip/.txt) تغییری در کد نیستند و وارد Git عمومی تازه نشدند؛ نام/اندازهٔ آن‌ها در گزارش reconciliation ثبت شده و اصل شواهد پیشین حذف نشده است. فایل‌های credentials،cache،pyc،uploads و dataset خصوصی صریحاً از انتشار کنار گذاشته شدند.

## گام بعد و مرز ادعا
۱. برای میزبانی مستقل پایدار: فراهم‌شدن حساب PRO یا میزبان مجاز؛ سپس استفاده از Dockerfile و تنظیم Secretهای سمت سرور. هزینه بدون مجوز ایجاد نشود.
۲. بررسی و اصلاح کیفیت پاسخ مدل نیازمند برنامهٔ جداگانه و شواهد بیشتر است. انتشار و تکمیل آموزش، تأیید production نیست.
۳. ARMv7/Windows32 و RAM/runtime هنوز اندازه‌گیری نشده‌اند؛ vault همچنان در اختیار arbiter است و این دمو هیچ vault-write ارائه نمی‌کند.
۴. از این checkpoint می‌توان ادامه داد؛ بازآموزی از صفر، حذف شواهد یا تغییر recipe خودکار انجام نشود.

## صحت snapshot
فهرست فایل‌های ثبت‌شده و SHA256 آن‌ها در `experiments/huggingface_deployment/checkpoint-files.json` ذخیره می‌شود. برچسب Git با شناسهٔ بالا به commit snapshot اشاره می‌کند. همگام‌سازی HF و بررسی head/tag پس از push، شاهد نهایی انتشار است؛ صرف وجود این سند به‌تنهایی ادعای موفقیت push نیست.
