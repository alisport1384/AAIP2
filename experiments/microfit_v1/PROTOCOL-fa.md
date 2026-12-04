# پیش‌ثبت microfit v1 — آزمون تشخیصی، نه کاندید انتشار

## درخواست و تصمیم
کاربر خواسته ادامه دهیم، با پژوهش پیش از هر مرحله، مثال نقض و پژوهش مجدد در صورت رد، ثبت همهٔ مراحل و علت‌ها در همان گزارش موجود پس از خواندن آن، و پایش تا پایان. گزارش مرکزی و تصمیم آخر ابتدا خوانده شد. آخرین پایلوت field-balanced روی trainموتور۵/۲۴ و کنترلstrict۲/۲۴ ماند؛ پس مسیر بعد، sanitycheck فیت کوچک است، نه تمدید آن recipe.

## پژوهش و تلاش برای رد
- CS231n: تلاش برای overfit یک زیرمجموعهٔ کوچک با حذف regularization، قبل از آموزش بزرگ؛ اما این تضمین صحت داده یا تعمیم نیست.
- ضد مثالِ ادعای قوی «microfit موفق پس محصول درست»: می‌توان برچسب غلطِ ثابت را هم حفظ کرد؛ همچنین فیت شش سؤال انگلیسی دقت فارسی را نشان نمی‌دهد. این ادعا رد شد. پژوهش مجدد contrastsets نشان می‌دهد آزمون‌های محدود نمی‌توانند تمام مرز تصمیم را تأیید کنند. بنابراین این آزمایش فقط sanity است.
- مستندات PEFT: A تصادفی و B صفر است؛ در اولین backward ممکن است گرادیان Aصفر باشد، درحالی‌که Bگرادیان دارد. تست صریح این مورد اضافه شد تا صفر اول Aرا خطای جریان گرادیان نخوانیم.
- ضد مثال TFکافی نیست: gate با نمونهٔ TFکامل ولی queryغلط در generation باید رد شود؛ تست قبل از اجرا ثبت شد.

## دامنه و دادهٔ قفل‌شده
شش ردیف موجود از semantic-v1: topic_group=air_pollution وlanguage=en، هر ششengine دقیقاً یک‌بار؛ userفاقدنامenum،queryهدف برای همه airpollution و نوع منبع در userمتفاوت است. این داده trainِ عمداً تکرارشونده است و هیچ holdout/تعمیم ادعا نمی‌شود. دادهٔ کنترل جدید برای انتخاب recipe به کار نمی‌رود.

## recipe تشخیصیِ محدود
پایه اصلی468938755، نه adapterمردود. CPUfp32،۴thread،seed42،LoRAq/v r8alpha16dropout0. فقط CEتمامواژگان برتوکن‌های مقدارengine. query/ساختار در این آزمایش loss ندارند، لذا وزن خروجی **قابل انتشار نیست**. همهٔ شش نمونه در هر گام، با گرادیان میانگین per-example، قبل از یک optimizerstepمصرف می‌شوند.

حد ثابت۴۸گام full-batch-six،AdamWlr1e-3ثابت،weightdecay0،بدونscheduler/replay،clip1. انتخاب این LR/حد، recipeازپیش‌ثبت‌شده برای sanity است، نه مقدار بهینهٔ اثبات‌شده. چند عامل عمداً از pipelineمحصول حذف شده‌اند؛ از نتیجه علت یکتای شکست قبلی را استنتاج نمی‌کنیم. اگر finitegradient/updateنباشد فوراً توقف؛ اگر در۴۸گام فیت نشود، خودکار تمدید یا sweepنمی‌شود.

## ثبت و ارزیابی
پیش از آموزش: ChatML/tokenizer/maskواقعی، اعتبار توکن‌های فیلد،۶ردیف به همراه beforeTF/beforefree وplan درdraftمجزا. در هر گام: lossشش‌نمونه،globalgradnormقبلclip،گرادیان A/B،تعدادtensorsغیرصفر،updateL2،weightL2،ratio(برایBصفرمقدارnull)،deltafrominit. آستانهٔgradientfinite/nonzeroوupdateغیرصفراجباری.
TFباqueryصحیح درگام‌های۰/۸/۱۶/۲۴/۳۲/۴۰/۴۸؛marginفقط اولینتوکن۶گزینه است،نه probabilityکاملenum. تولیدآزادقبلوگام۴۸؛greedybeam1،schemaقبلی،سقف۱۹۲. حداکثر۱۲تولیدآزاد،۴۲forwardTFثبت‌شده،۲۸۸forward/backwardآموزشی. داده یا گیت بر اساس snapshotتغییر نمی‌کند.

## معیارها، قبل از نتیجه
- conditional_fit: میانگین NLLفیلدengine≤۰٫۱ وfirst-token-correct۶/۶ درگام۴۸.
- free_fit: شش نمونه،engineدرست۶/۶ وstrictquery۶/۶ وبدونcap-hit.
- sanity_passed فقطاگرهردو برقرارند. TFموفق/freeناموفق شاهدلزومبررسیپیشوندتولیداست،نهاثباتعلتیکتایexposurebias.
- حتی sanity_passed=true => release_approved=false. هیچ گیت قبلی محصول/Golden تغییر نمی‌کند. شکستsanity،کمبودظرفیتذاتییاخرابیقطعیpipelineرا ثابت نمی‌کند؛حدگام/LR/فضایadapterمحدود بوده‌اند.

## ذخیره و ایمنی دامنه
draftجدا؛checkpointگام۲۴دارایadapter،optimizer،TorchRNG؛exactresumeآزموده نمی‌شود. گزارش/trace/adapterنهایی درdraft،artifactalways برای خطا/رد/پاس. وزن اصلی وdraftهایقبلی دست‌نخورده؛مخزنمبدأتغییرنمی‌کند؛export/publishاجرا نمی‌شود. زمانreport با نام train_and_tf_snapshot_secondsشاملsnapshotهایTFوآپلودمیانه است،نه صرفاًزمان خالص training.

## منابع
https://github.com/cs231n/cs231n.github.io/blob/master/neural-networks-3.md
https://huggingface.co/docs/peft/en/developer_guides/lora
https://arxiv.org/abs/2004.02709
