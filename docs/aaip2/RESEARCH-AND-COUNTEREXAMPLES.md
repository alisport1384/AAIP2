<!-- AAIP2-CURRENT-CONTRACT -->
> **شرایط جاری:** Qwen3-0.6B، آموزش فقط CPU و کاملِ چندمهارته، بدون پایلوت/آزمون تازه به‌عنوان شرط ادامه؛ خروجی هدف Q4 هسته + نقاد LoRA rank4. [قرارداد جاری](../16-current-training-contract-fa.md) بر دستورهای قدیمی متعارض این سند اولویت دارد. ادعاهای تکمیل، کیفیت، حجم و RAM تاریخی، تأیید اجرای جاری نیستند.

# AAIP2 — پژوهش، مثال نقض و اجرای اصلاحات

## محدودهٔ نوشتن
تمام اصلاحات و خروجی‌های جدید فقط در `alisport1384/AAIP2` هستند.
کپی اولیهٔ کامل: commit `da519cf`، از snapshot اصلی `3af5daf`.
مخزن اصلی برای دریافت کد، لاگ و artifact خوانده شده و تغییر نکرده است.

## شواهد مستقیم از لاگ احرازشده
- source run 20 (`47283644993`): آموزش `110/110`، زمان `5611.6979 s`، `train_loss=1.3562812209`؛ بعد از آموزش، gate با `certified=False` شکست خورد.
- source run 19: `TypeError: train() got unexpected keyword arguments: max_steps.`
- source runs 16/17: مرحلهٔ آموزش کامل و سپس چند ارزیابی ناقص با certification=false.
- fixture کنترل ضبط‌شده ۷/۱۰ **صدور فراخوانی** دارد، اما هر هفت فراخوانی ابزار یا engine اشتباه دارند: **دقت انتخاب ابزار ۰/۱۰**. عدد emission جای accuracy نیست.

## جستجوی رسمی قبل از اصلاح
1. Trainer 4.57: `max_steps` در TrainingArguments، نه train؛ resume کامل شامل optimizer/scheduler/RNG:
   https://huggingface.co/docs/transformers/v4.57.1/en/main_classes/trainer
2. مستند Trainer و checkpoint:
   https://huggingface.co/docs/transformers/v4.57.1/trainer
3. GGUF در Transformers از Qwen2 پشتیبانی می‌کند و امکان بارگذاری برای آموزش دارد:
   https://huggingface.co/docs/transformers/gguf
4. قالب native و Jinja در llama.cpp:
   https://github.com/ggml-org/llama.cpp/blob/master/docs/function-calling.md
5. draft release فقط برای کاربران دارای push access فهرست می‌شود؛ هیچ مرحله‌ای آن را منتشر نمی‌کند:
   https://docs.github.com/en/rest/releases/releases
6. assets release و محدودیت زیر 2 GiB هر فایل:
   https://docs.github.com/en/rest/releases/assets
7. secrets با sealed box ثبت می‌شوند، مقدارشان از API قابل بازیابی نیست:
   https://docs.github.com/en/rest/actions/secrets

## مثال نقض‌ها و پاسخ اجرایی
| ادعا/خطر | مثال نقض | محافظت جدید |
|---|---|---|
| ابزار معتبر یعنی انتخاب درست | kb_list_categories برای arxiv/pubmed/bash | تطبیق expected_tool و expected_engine_group |
| هر tool call یعنی پاسخ استدلالی صحیح | ابزار ثابت بدون پاسخ نهایی | عدم پذیرش ابزار تنها در bucket استدلالی |
| پاسخ باید حروف فارسی داشته باشد | Au و JSON صحیح | rubric ویژهٔ نماد/JSON |
| subset باید release-certified شود | یک پاسخ صحیح از ۲۵۰ | diagnostic_passed جدا، certification فقط کامل |
| flag تعریف شده پس وصل است | --ids/--no-cache در argparse بدون forwarding | تست مرز main→stage→subprocess |
| report قبلی معتبر است | evaluator exit17 و گزارش کهنه | حذف report پیشین، کنترل exit و وجود گزارش تازه |
| snapshot وزن یعنی resume دقیق | optimizer/RNG غایب | checkpoint کامل، تست برابری bitwise پس از resume |
| ذخیره روی دیسک runner پایدار است | runner از دست برود | آپلود هر ۱۰ step به draft release جدید |
| load موفق GGUF یعنی بازیابی درست | tensor مفقود/جابه‌جا | مقایسهٔ تمام تنسورهای F16/F32 منبع با HF بازیابی‌شده |
| وزن Q4 برای ادامه برابر F16 است | افت ناشی از کوانتیزه | ادامه فقط از F16 واقعی منبع؛ Q4 رد می‌شود |
| بیشینهٔ step را در هر chunk عوض کنیم | schedule و LR متفاوت می‌شوند | یک schedule ثابت ۱۱۰گامی، توقف callback در ۴۰/۸۰/۱۱۰ |
| artifact ناقص قابل ادامه است | upload archive بدون checksum | پذیرش checkpoint فقط با archive + SHA256 |

## برنامهٔ واقعی آموزش
- base: وزن merged F16 اجرای ۲۰ که فاز فارسی قبلی را دارد؛ **ادامهٔ آموزش** است، نه exact optimizer-resume از اجرای قدیمی.
- توکن خصوصی HF از API قابل انتقال نیست؛ با base عمومی جایگزین نشده است. replay خصوصی در دسترس نیست؛ دادهٔ داخلی سازنده استفاده می‌شود و در manifest ثبت شده است.
- ادامهٔ optimizer در خود AAIP2 بین سه قطعه exact است و optimizer/scheduler/RNG ذخیره می‌شوند.
- ۱۱۰ optimizer step با batch1/accum4؛ LR ادامه 6e-5؛ ذخیرهٔ پایدار هر۱۰گام.
- Transformers 4.57.6، PEFT0.18.1، Torch2.8 CPU و سایر نسخه‌های مستقیم در requirements-ci-cpu.txt ثابت‌اند.
- tokenizer revision و llama.cpp commit ثابت و در اسکریپت ثبت شده‌اند.
- train، export و ارزیابی ۲۵۰تایی جدا هستند. شکست کیفیت، آموزش کامل‌شده را پاک نمی‌کند یا دوباره از صفر اجرا نمی‌کند.
- معیارها و promptهای قفل‌شده عوض نشده‌اند؛ آستانهٔ۷۵٪ پایین نیامده؛ انتخاب ابزار دقیق‌تر سنجیده می‌شود.
- پذیرش ساختاری ابزار و ارزیابی marker-based هنوز اثبات جامع درستی معنایی همهٔ پاسخ‌ها نیست؛ گزارش نسخهٔ scorer را ثبت می‌کند. هیچ ادعای قبولی مدل پیش از نتیجهٔ واقعی مطرح نمی‌شود.

## تست
تست‌های قدیمی‌ای که هر ابزار را به‌عنوان پاسخ درست می‌پذیرفتند با معنای درست emission/selection اصلاح شده‌اند؛ fixture تاریخی دستکاری نشده است.
۲۰۲ تست محلی پاس شدند، شامل آموزش CPU واقعی با توقف و resume و مقایسهٔ دقیق وزن نهایی. همین suite در Python3.11 روی GitHub پیش از کار پرهزینه اجرا می‌شود.
