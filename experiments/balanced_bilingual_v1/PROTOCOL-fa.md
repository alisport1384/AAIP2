# پروتکل پیش از نتیجه: balanced bilingual v1
## سؤال و مرز ادعا
آیا ترکیب دادهٔ معنایی دوزبانه، چندموضوعی، چندقالبی با پاسخ مستقیم می‌تواند نسبت به baseهم فراخوان سالم تعمیم‌یافته و هم عدم افت کنترل را در یک ران محدود به‌دست دهد؟ این مطالعهٔ کفایت ترکیب است،نهablationیااثباتعلت یک عامل. همهٔاصلاحاتفقطAAIP2؛releaseapprovedfalse؛Goldenومبدأبدونتغییر.
## تفاوت مستند با ران‌های پیشین
- semantic/field:۲۴route+۲۴replayعمومی،۲۴updateهرکدامیکrouteیکreplay،lr1e-4. اینبار۴۸route(۲موضوع×۲عبارت×۲زبان×۶موتور)+۲۴پاسخمستقیمغیرابزاریهدفمند،۴۸updateهرکدام۶route+۲direct،route۶epochودایرکت۴epoch،lr1e-3ثابتهمانmicrofitموفق. هدفdirectمشخصاًجمع/JSON/واژهبرایtooloveruseاست؛replayعمومییاهمانrecipeقبلی نیست.
- microfitموفق:ششEnglishیکموضوعبدونdirect. اینبارتمامengineهابرایهرموضوع/عبارت/زبانمتعادل،بدونادامه‌دادنadapterمردود. baseهمان468938755،freshqvLoRAr8alpha16drop0seed42CPUfp32،AdamWwd0clip1،بدونscheduler.
- چندمتغیرهمزمانعوضمی‌شود؛اگرپاسیاشکستشد،علتیکتایLR،حجمداده،دادهdirectیازبانراادعانمی‌کنیم. اینمقایسهٔعملیاتیrecipeاست.
## داده و هدف
دوtrainموضوعthermalcomfort/foodsafety؛دوهلدnoiseexposure/heatstress؛عبارت‌هایheldجداازدوفرمtrain،هرموضوعهمه۶منبع. فارسی queryهدفانگلیسی:قراردادفریزبرایعلمی/کدنویسیانگلیسیراترجیحمی‌دهد؛اینبارسیاستqueryراهمزمانعوضنمی‌کنیم. ارزیابیaliasفارسی/انگلیسیازپیشثابتدارد. نمونه‌هامصنوعیاند،داورمستقلندارندوtoolresultواقعی نیستند. ندیده‌بودنفقطنسبتبهtrainاینراناست،نهپیش‌آموزش.
نامenumدرuserممنوع. تستاولاگربهکلمهsource-codeرسیدردشد؛قبلرانبهsoftwaresourceاصلاحشد،guardحذفنشد. source-codeهممعنایمعمولدارد،اینحذفصرفاًحفظپروتکلnoenumاستنهاثباتنشتعمدی. برچسب‌هاباقرارداد:officialportal→generalweb،pre-review→arxiv،clinical→pubmed،softwaresource→code،citation→scholar،encyclopedia→newswiki. scorerاصلیGoldenتغییرنمی‌کند.
## محاسبه loss و ترتیب از پیش ثابت
درهرگام:.5mean۶route + .5mean۲direct. هرrouteباهمانCEتمامvocabulary:.5engine+.25query+.25rest(شاملEOS)؛directmeanتمامassistantمجاز. هدفبرابریسهمگروه‌هاستنهtokenmeanجهانیشده؛برابریnormگرادیانادعانمی‌شود. maskedpositionsوoffsetهمسان،بدونtruncate/dropحد۱۶۰۰. برنامهٔshuffleباseed42قبلنتیجه؛۴۸update×۸=۳۸۴forward/backward؛تمام۴۸routeدقیقاً۶بارو۲۴directدقیقاً۴بار. effectiveweightهرroute۱/۱۲هرdirect۱/۴؛batchرااشتباه۱/۸نمی‌گیریم.
## گیت و اندازه‌گیری
قبلbaseوبعدstep۴۸:۵۴درخواستیکسان=۱۰۸تولیدCPUgreedy۱۹۲beam1. trainprobe۱۸:۱۲route(موضوعcomfortفرمaدوزبان۶engine)+۶direct(۳نوعهردوزبان)؛heldroute۲۴؛کنترلقدیمی۱۲nonroutingکهقبلاًدیده‌شدهودیوِلوپمنتاست. heldبعدازاینرانdevelopmentمی‌شود،benchmarkمستقلنهایی ادعانمی‌شود.
شرطقبولیهمزمان:
۱.probe-routeحداقل۱۰/۱۲وفارسی۵/۶؛۲.probe-directحداقل۵/۶؛۳.heldrouteحداقل۱۸/۲۴وهرزبان۹/۱۲؛۴.تعدادکنترلقدیمیازbaseکمترنشودوهیچموردbaselineپاسبهfailنرود.
scorerهمانtransferقفل‌شده:دقیقاًیکwebcallمعتبر،engineصحیح،queryaliasصحیح،بدونcap؛rawوlegacyهمهذخیره؛engineجداوگروه۶تاییجداگزارش. گیتpassاجازهexportنیست. midstep۲۴فقطtrainprobe،نهانتخابوزنباheld؛پایان۴۸ازپیشثابت. workflowاگراندازه‌گیریتمامشودsuccess،گیتکیفیتجداست.
## پژوهش و مثال نقض
پژوهشاولیهCITBوcrosslingualreplay؛GPT4Toolsدربارهخطراستفادهغیرضروریابزاروdirectexamples. وجوداینمقالاتتضمینrecipeنیست. مثالنقض:وجوددوزبانوموضوعبیشترهنوزمی‌تواندshortcutقالبیایجادکند؛پسcontrastsetsبازپژوهیشدوheldباهمموضوعوهمعبارتجداقفلشد. directفقطباعبارت«بدونابزار»ممکناستخوبشودولیرویجمعمعمولیشکستبخورد؛پسکنترل‌هایقبلیبدونافزودناینعبارتارزیابیمی‌شوند. تستnoenumابتداsource-codeراردکرد؛پسرد،پژوهشshortcutlearningمجدداًانجامشدواصلاحکلمهثبتشد؛گیتخاموشنشد.
## سقف هزینه، ذخیره و تصمیم
۴۸گامثابت،CPU۴thread،workflowحداکثر۱۲۰دقیقه. قبلtrainتمامCIبایدpass؛محلیtorchskipمعادلpassنیست. checkpointstep۲۴و۴۸:adapter+optimizer+TorchRNG؛exactresumeتستنشده. trainprobeدرمیانهونهایی؛reportنهایی+raw+traceدردرفتجداباchecksumوartifactalways. تاپایانپایش؛هیچسوییپ/تمدید/exportخودکاردرصورترد. درصورتردresearchمجددومثال‌هاثبت؛درصورتpassفقطپروتکلارزیابیمستقلبعدی.
## منابع
https://aclanthology.org/2024.naacl-long.432.pdf
https://arxiv.org/pdf/2310.14510
https://arxiv.org/pdf/2305.18752
https://arxiv.org/abs/2004.02709
https://arxiv.org/pdf/2401.09615
https://docs.pytorch.org/docs/main/generated/torch.nn.CrossEntropyLoss.html
