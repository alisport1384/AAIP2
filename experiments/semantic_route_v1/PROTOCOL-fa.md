# پروتکل پیش از اجرا — semantic-source v1
درخواست: ادامه به نتیجهٔ واقعی، آموزشCPUفقطدرAAIP2،ثبتهمهتصمیم‌هاوپایشکامل.

فرض قابل‌آزمون: پایلوتِ یادگیری انتخاب نوع منبع، با موضوع مشترک بین۶موتور و سؤال‌های معنایی بدونenum، نسبت به پایه روی موضوع‌های جدا بهتر عمل می‌کند. این آزمایش اثبات علّی نقش داده به‌تنهایی نیست:LR1e-4و۲۴گام باپایلوت قبلی متفاوت‌اند.

۲۴نمونهجدید:۲موضوع(airpollution/sleeptracking)×۶گروه×۲زبان. ۲۴replayازمبدأباhashorderوتکرارصفر:۲برایهرگروهweb،bash3,kbquery2,kblist1,readweb2,refutation2,optimization2. هیچtoolresultواقعیادعانمی‌شود؛هدف‌هاصرفاًintendedcallsمصنوعی‌اند.

۲۴کنترلتازهبا۲موضوعجدا(hearingaids/urbancycling)وپرسش‌هایجداگانه‌نوشته‌شده؛بلوکموضوع/بازنویسیفارسیوانگلیسیهرکدامدرهمانsplit. این مجموعه توسط همان دستیار ساخته شده، نه داور مستقل؛ استقلال آماری کامل/پوشش زبان نامحدود ادعا نمی‌شود. واژه‌های ذاتی نوع منبع مثل clinical/preprint بینsplitمشترک‌اند؛ ادعای «تمامtemplateهاکاملاًمستقل» نمی‌کنیم.

طراحیضدمثالنقض:ثابت‌ماندنموضوعو‌تغییرنوعمنبعبایدengineرا عوضکند؛پسفقطتطبیقموضوعکافینیست. دادهجدیدنامenumدرuserندارد. ارزیابیهرگروه۶تاییباfullconsistencyعلاوهبرaggregate. نامengineدرqueryوکیفیتجستجویواقعیبایددرrawجداگانهبازبینی‌شوند؛scorerواژه‌ایقاضی‌معنایینیست.

پیش‌نیازها:تستکاملCI،قراردادمعتبر،noexactpromptoverlapباgolden/dev/control،maskrealQwenبدونtruncate/dropوسقف۱۶۰۰. درصورتشکستپیش‌نیازهیچtrainingنشود. پایه468938755،نهadapterمردودقبلی.

recipeقفل‌شده:۲۴گامCPUfp32،LoRAq/vr8alpha16dropout0؛AdamWlr1e-4wd.01linearwarmup2clip1seed42. هرگامیکnewویکreplay؛دوmeanlossباوزن۰٫۵جداbackward. اینضرایببرابریnormگرادیانراتضمیننمی‌کند. checkpointگام۱۲باoptimizer/scheduler/RNGذخیره؛resumeاینrecipeآزموده‌نشده.

ارزیابیقبل/بعدباgreedybeam1وسقف۱۹۲برایهمه؛گیتپایلوتقدیمی/Goldenبدونتغییر. گیتجدیدقبلنتیجه:strictcontrol>=max(12,before)،حداقل۴پاسدرهرزبان،حداقل۱گروه۶تاییکامل،عدم‌افتdevFA/EN/routing۲۰تایی. قبولیپایلوتانتشارنیست؛فقطاجازهبررسیمستقلبعدی. رد=>عدم‌گسترشخودکار. بعدازمشاهدهاینکنترل‌هاdevelopmentمی‌شوند؛هرگزبهعنوانholdoutبکرrecipeبعدینامیده‌نشوند.

پایش:قبلازtrainشواهدممیزیوبیس‌لایندرdraftجدا؛midpoint؛درپایانadapterوrawreportدرهمانdraft. artifactalways برایموفقیت/رد/خطا؛هیچpublish/replacementوزناصلی. آموزش/exportطولانیفقطبعدازکیفیتواقعی.

منابع پژوهش پیش از ساخت و اجرا:
https://ar5iv.labs.arxiv.org/html/2004.02709
https://arxiv.org/abs/2401.05605
https://huggingface.co/docs/peft/en/package_reference/lora
https://huggingface.co/docs/transformers/v4.49.0/generation_strategies
