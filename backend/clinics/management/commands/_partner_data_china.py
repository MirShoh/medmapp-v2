"""More partner data: the rest of the MediConnex network, ChinaMed Waypoint's partner hospitals, and the page that
introduces MedMapp's official partners (MediConnex, ChinaMed Waypoint, Dr.Galen).

Sources:
- MediConnex: https://mediconnex.com.cn/hospitals/ (hospital pages, read 2026-12-10) and the MediConnex partner pack.
- ChinaMed Waypoint: "Adult Hematology-Oncology Service Manual" and "Pediatric Hematology-Oncology Service Manual"
  (ChinaMed Waypoint, 2026); https://chinamedwaypoint.com/ names no hospitals itself.
- Dr.Galen: https://drgalen.org/ (online consultation platform; no hospitals or doctors are imported).
Only facts stated there are used; texts are our own summaries. Names keep their official Latin spelling.
"""

CHINAMED_SOURCE = "ChinaMed Waypoint — Hematology-Oncology Service Manuals (2026)"
CHINAMED_DATE = "2026-07-01"

# Cities: key -> (country slug, (uz, ru, en))
CITIES = {
    "shanghai": ("china", ("Shanxay", "Шанхай", "Shanghai")),
    "beijing": ("china", ("Pekin", "Пекин", "Beijing")),
    "yanjiao": ("china", ("Yanszyao (Xebey)", "Яньцзяо (Хэбэй)", "Yanjiao (Hebei)")),
    "tianjin": ("china", ("Tyanszin", "Тяньцзинь", "Tianjin")),
}

NO_FACILITIES = ([], [], [])

HOSPITALS = [
    # ------------------------------------------------------------------ MediConnex (mediconnex.com.cn/hospitals/shanghai-general/)
    {
        "slug": "shanghai-general-hospital", "name": "Shanghai General Hospital, Shanghai Jiao Tong University School of Medicine",
        "city": "shanghai", "founded": 1864, "beds": 0, "type": "university", "partner": "mediconnex",
        "specialties": ["ophthalmology", "urology", "ent", "general-surgery", "cardiology", "gastroenterology", "orthopedics", "rehabilitation"],
        "treatments": ["robotic-surgery", "advanced-cancer-treatment"],
        "accreditations": ["GRADE-3A"],
        "short": ("1864-yilda tashkil topgan 3A darajali shifoxona: oftalmologiya va urologiya bo‘yicha kuchli.",
                  "Больница категории 3A, основана в 1864 году: сильные офтальмология и урология.",
                  "A Grade 3A hospital founded in 1864, strong in ophthalmology and urology."),
        "desc": ("Shanxay Jiao Tong universiteti tibbiyot maktabining o‘quv shifoxonasi; 1992-yilda 3A darajasini olgan. Ikki kampus: Hongkou (Haining Road, 100) va Songjiang (New Songjiang Road, 650). Oftalmologiya (to‘r parda, katarakta, glaukoma, shox parda), urologiya (prostata, uro-onkologiya, tosh kasalligi), LOR, umumiy jarrohlik, kardiologiya, gastroenterologiya, ortopediya va reabilitatsiya. Xalqaro tibbiy yordam markazi bor.",
                 "Учебная больница медицинской школы Шанхайского университета Цзяо Тун; категория 3A с 1992 года. Два кампуса: Хункоу (Haining Road, 100) и Сунцзян (New Songjiang Road, 650). Офтальмология (сетчатка, катаракта, глаукома, роговица), урология (простата, онкоурология, мочекаменная болезнь), ЛОР, общая хирургия, кардиология, гастроэнтерология, ортопедия и реабилитация. Есть международный медицинский центр.",
                 "A teaching hospital of Shanghai Jiao Tong University School of Medicine, rated Grade 3A since 1992, with campuses in Hongkou (100 Haining Road) and Songjiang (650 New Songjiang Road). Ophthalmology (retina, cataract, glaucoma, cornea), urology (prostate, uro-oncology, stones), ENT, general surgery, cardiology, gastroenterology, orthopaedics and rehabilitation. It has an International Medical Care Center."),
        "facilities": NO_FACILITIES,
        "website": "https://mediconnex.com.cn/hospitals/shanghai-general/",
    },
    # ------------------------------------------------------------------ ChinaMed Waypoint (service manuals, section 5)
    {
        "slug": "hebei-yanda-lu-daopei-hospital", "name": "Hebei Yanda Lu Daopei Hospital",
        "city": "yanjiao", "founded": None, "beds": 800, "type": "specialty", "partner": "chinamed",
        "specialties": ["hematology", "transplantation", "oncology"],
        "treatments": ["bone-marrow-transplant", "advanced-cancer-treatment"],
        "accreditations": [],
        "short": ("Lu Daopei guruhining eng yirik ildiz hujayra transplantatsiyasi markazi: 800 o‘rin, 72 steril xona.",
                  "Крупнейший центр трансплантации стволовых клеток группы Lu Daopei: 800 коек, 72 стерильных бокса.",
                  "The Lu Daopei group's busiest stem-cell transplant campus: 800 beds and 72 sterile laminar-flow rooms."),
        "desc": ("Faqat gematologiya bilan shug‘ullanadigan Lu Daopei tibbiyot guruhining (2012) bosh kampusi; 2025-yil iyunidan Yanszyao (Xebey)dagi yangi binoda. 2025-yilda guruh bo‘yicha 1 662 ta gemopoetik ildiz hujayra transplantatsiyasining 854 tasi shu yerda bajarilgan; bemorlarning 67,5 foizi kattalar. Gaploidentik transplantatsiya, limfoma va mieloma markazi, 2015-yildan beri 1 000 dan ortiq bemorda CAR-T terapiyasi.",
                 "Главный кампус гематологической группы Lu Daopei (2012); с июня 2025 года — в новом здании в Яньцзяо (Хэбэй). В 2025 году здесь выполнено 854 из 1 662 трансплантаций гемопоэтических стволовых клеток группы; 67,5% пациентов — взрослые. Гаплоидентичная трансплантация, центр лимфом и миеломы, CAR-T-терапия более чем у 1 000 пациентов с 2015 года.",
                 "Flagship campus of the haematology-only Lu Daopei Medical Group (2012), in a new building in Yanjiao, Hebei since June 2025. In 2025 it performed 854 of the group's 1,662 haematopoietic stem-cell transplants; 67.5% of patients are adults. Haploidentical transplantation, a lymphoma & myeloma centre and CAR-T therapy for more than 1,000 patients since 2015."),
        "facilities": (["800 o‘rin", "72 ta 100-sinf laminar oqimli steril xona", "To‘qqizta transplantatsiya klinik jamoasi"],
                       ["800 коек", "72 стерильных бокса класса 100 с ламинарным потоком", "Девять клинических команд трансплантации"],
                       ["800 beds", "72 Class-100 laminar-flow sterile rooms", "Nine dedicated transplant teams"]),
        "website": "https://chinamedwaypoint.com/",
    },
    {
        "slug": "beijing-gobroad-hospital", "name": "Beijing GoBroad Hospital",
        "city": "beijing", "founded": 2023, "beds": 0, "type": "private", "partner": "chinamed",
        "specialties": ["hematology", "oncology", "transplantation", "pediatrics"],
        "treatments": ["bone-marrow-transplant", "advanced-cancer-treatment"],
        "accreditations": [],
        "short": ("Pekindagi CAR-T va yangi dori-darmonlar bo‘yicha yetakchi shifoxona (2023): limfoma, mieloma, transplantatsiya.",
                  "Пекинская больница-лидер по CAR-T и новым препаратам (2023): лимфомы, миелома, трансплантация.",
                  "A Beijing leader in CAR-T and new drugs (opened 2023): lymphoma, myeloma and transplantation."),
        "desc": ("GoBroad Healthcare guruhining bosh shifoxonasi; 2023-yil avgustida Changping tumanida ochilgan. Taxminan 100 000 m² hudud, 500 ta rejalashtirilgan o‘rin (shundan 100 tasi I bosqich klinik tadqiqotlar uchun). Limfoma va mieloma, CAR-T terapiyasi, ildiz hujayra transplantatsiyasi, bolalar CAR-T dasturi va oshqozon-ichak onkologiyasi. Massachusetts General Hospital va Mayo Clinic bilan ilmiy hamkorlik.",
                 "Флагманская больница группы GoBroad Healthcare; открыта в августе 2023 года в районе Чанпин. Около 100 000 м², 500 планируемых коек (из них 100 — для клинических исследований I фазы). Лимфомы и миелома, CAR-T-терапия, трансплантация стволовых клеток, детская программа CAR-T и онкология ЖКТ. Научное сотрудничество с Massachusetts General Hospital и Mayo Clinic.",
                 "Flagship hospital of GoBroad Healthcare Group, opened in August 2023 in Changping District: about 100,000 m² with 500 planned beds, 100 of them for phase I trials. Lymphoma and myeloma, CAR-T therapy, stem-cell transplantation, a paediatric CAR-T programme and GI oncology. Research collaborations with Massachusetts General Hospital and Mayo Clinic."),
        "facilities": (["I bosqich klinik tadqiqotlar bo‘limi (100 o‘rin)", "CAR-T hujayra terapiyasi"],
                       ["Отделение клинических исследований I фазы (100 коек)", "CAR-T-клеточная терапия"],
                       ["Phase I clinical trial unit (100 beds)", "CAR-T cell therapy"]),
        "website": "https://chinamedwaypoint.com/",
    },
    {
        "slug": "beijing-arion-cancer-center", "name": "Beijing Arion Cancer Center",
        "city": "beijing", "founded": 2021, "beds": 400, "type": "specialty", "partner": "chinamed",
        "specialties": ["oncology", "hematology"],
        "treatments": ["advanced-cancer-treatment", "radiation-oncology"],
        "accreditations": [],
        "short": ("Pekindagi III darajali onkologiya shifoxonasi (400 o‘rin); 2026-yildan Mayo Clinic Care Network a’zosi.",
                  "Онкологическая больница III уровня в Пекине (400 коек); с 2026 года — член Mayo Clinic Care Network.",
                  "A Grade III cancer hospital in Beijing (about 400 beds), a Mayo Clinic Care Network member since 2026."),
        "desc": ("2021-yil yanvarida Pekin sog‘liqni saqlash qo‘mitasi tasdiqlagan, faqat onkologiya bilan shug‘ullanadigan III (uchinchi) darajali shifoxona. Limfoma markazi, hujayra terapiyasi markazi, neyro-onkologiya, nur terapiyasi va interventsion onkologiya. Har bir bemorga ko‘p tarmoqli jamoa (MDT) va case-menejer; murakkab holatlar uchun tashqi ekspertlar jalb qilinadi. 2026-yil mayidan Mayo Clinic Care Network a’zosi; UPMC bilan akademik hamkorlik.",
                 "Онкологическая больница III уровня, утверждена Комитетом здравоохранения Пекина в январе 2021 года. Центр лимфом, центр клеточной терапии, нейроонкология, лучевая и интервенционная онкология. Каждому пациенту — мультидисциплинарная команда и кейс-менеджер; для сложных случаев привлекаются внешние эксперты. С мая 2026 года — член Mayo Clinic Care Network; академическое сотрудничество с UPMC.",
                 "A Grade III single-specialty cancer hospital approved by the Beijing Municipal Health Commission in January 2021. Lymphoma centre, cell therapy centre, neuro-oncology, radiotherapy and interventional oncology. Every patient has a multidisciplinary team and a case manager, and outside experts are brought in for complex cases. Member of the Mayo Clinic Care Network since May 2026; academic collaboration with UPMC."),
        "facilities": NO_FACILITIES,
        "website": "https://chinamedwaypoint.com/",
    },
    {
        "slug": "shanghai-jiahui-international-hospital", "name": "Shanghai Jiahui International Hospital",
        "city": "shanghai", "founded": 2017, "beds": 500, "type": "private", "partner": "chinamed",
        "specialties": ["oncology", "hematology", "orthopedics", "gynecology"],
        "treatments": ["advanced-cancer-treatment", "radiation-oncology", "bone-marrow-transplant"],
        "accreditations": [],
        "short": ("Xitoyning ilk xalqaro qo‘shma III darajali shifoxonasi (2017); Massachusetts General Hospital bilan saraton markazi.",
                  "Первая в Китае совместная международная больница III уровня (2017); онкоцентр с Massachusetts General Hospital.",
                  "China's first Sino-foreign joint-venture Grade III hospital (2017), with a cancer centre partnered with Massachusetts General Hospital."),
        "desc": ("Shanxayning Xuhui tumanida 2017-yil oktyabrda ochilgan, xalqaro standartlarda qurilgan III darajali ko‘p tarmoqli shifoxona: taxminan 500 o‘rin, 30 dan ortiq klinik bo‘lim, 1 500+ xodim. Jiahui xalqaro saraton markazi Massachusetts General Hospital bilan har hafta qo‘shma o‘sma kengashi o‘tkazadi. Gemato-onkologiya: limfoma, mieloma, leykemiya; CAR-T izolyatsiya palatalari va autolog ildiz hujayra transplantatsiyasi.",
                 "Многопрофильная больница III уровня, построенная по международным стандартам; открыта в октябре 2017 года в районе Сюйхуэй, Шанхай: около 500 коек, более 30 клинических отделений, 1 500+ сотрудников. Международный онкоцентр Jiahui еженедельно проводит совместный онкоконсилиум с Massachusetts General Hospital. Гемато-онкология: лимфомы, миелома, лейкозы; изоляторы для CAR-T и аутологичная трансплантация стволовых клеток.",
                 "A Grade III general hospital built to international standards, opened in October 2017 in Xuhui District, Shanghai: about 500 beds, 30+ clinical departments and 1,500+ staff. The Jiahui International Cancer Center holds a weekly joint tumour board with Massachusetts General Hospital. Haemato-oncology for lymphoma, myeloma and leukaemia, with CAR-T isolation wards and autologous stem-cell transplantation."),
        "facilities": (["CAR-T izolyatsiya palatalari (laminar oqim)", "Spectra Optia ildiz hujayra yig‘ish tizimi", "MGH bilan haftalik o‘sma kengashi"],
                       ["Изоляторы для CAR-T с ламинарным потоком", "Система сбора стволовых клеток Spectra Optia", "Еженедельный онкоконсилиум с MGH"],
                       ["Laminar-flow CAR-T isolation wards", "Spectra Optia stem-cell collection system", "Weekly tumour board with MGH"]),
        "website": "https://chinamedwaypoint.com/",
    },
    {
        "slug": "perennial-general-hospital-tianjin", "name": "Perennial General Hospital Tianjin",
        "city": "tianjin", "founded": 2025, "beds": 0, "type": "private", "partner": "chinamed",
        "specialties": ["oncology", "diagnostics"],
        "treatments": ["advanced-cancer-treatment", "radiation-oncology"],
        "accreditations": [],
        "short": ("Xitoyning to‘liq xorijiy kapitalli ilk III darajali shifoxonasi (2025): solid o‘smalar onkologiyasi.",
                  "Первая в Китае больница III уровня со 100% иностранным капиталом (2025): онкология солидных опухолей.",
                  "China's first wholly foreign-owned Grade III hospital (2025), focused on solid-tumour oncology."),
        "desc": ("Tyanszinning Xiqing tumanida 2025-yil fevralida ochilgan (Singapurdagi Perennial Holdings), 500 ta rejalashtirilgan o‘rin. Onkologiya markazi: ko‘p tarmoqli jamoa, kam invaziv interventsion jarrohlik, nur terapiyasi, maqsadli terapiya, o‘pka tugunlarini krioablatsiya va jigar saratonida Y90-SIRT. Gematologiya bo‘limi va CAR-T yo‘q: qon saratonlari ChinaMed Waypoint’ning boshqa hamkor shifoxonalariga yo‘naltiriladi.",
                 "Открыта в феврале 2025 года в районе Сицин, Тяньцзинь (Perennial Holdings, Сингапур), 500 планируемых коек. Онкоцентр: мультидисциплинарная команда, малоинвазивная интервенционная хирургия, лучевая и таргетная терапия, криоабляция узлов лёгкого и Y90-SIRT при раке печени. Гематологического отделения и CAR-T нет: пациенты с опухолями крови направляются в другие партнёрские больницы ChinaMed Waypoint.",
                 "Opened in February 2025 in Xiqing District, Tianjin, by Singapore-based Perennial Holdings, with 500 planned beds. Oncology centre with a multidisciplinary team, minimally invasive interventional surgery, radiotherapy, targeted therapy, lung-nodule cryoablation and Y90-SIRT for liver cancer. It has no haematology department or CAR-T: blood cancers go to ChinaMed Waypoint's other partner hospitals."),
        "facilities": (["Y90-SIRT (jigar saratoni)", "O‘pka tugunlarini krioablatsiya", "GE Healthcare bilan aniq skrining markazi"],
                       ["Y90-SIRT (рак печени)", "Криоабляция узлов лёгкого", "Центр точной диагностики с GE Healthcare"],
                       ["Y90-SIRT for liver cancer", "Lung-nodule cryoablation", "Precision screening centre with GE Healthcare"]),
        "website": "https://chinamedwaypoint.com/",
    },
    {
        "slug": "beijing-jingdu-childrens-hospital", "name": "Beijing Jingdu Children's Hospital",
        "city": "beijing", "founded": 2015, "beds": 0, "type": "private", "partner": "chinamed",
        "specialties": ["pediatrics", "hematology", "oncology", "transplantation"],
        "treatments": ["bone-marrow-transplant", "advanced-cancer-treatment"],
        "accreditations": ["JCI"],
        "short": ("Pekindagi xususiy III darajali bolalar shifoxonasi; 2020-yilda JCI akkreditatsiyasi. Bolalar gemato-onkologiyasi.",
                  "Частная детская больница III уровня в Пекине; аккредитация JCI в 2020 году. Детская гемато-онкология.",
                  "A private Grade III children's hospital in Beijing, JCI-accredited in 2020, specialising in paediatric haemato-oncology."),
        "desc": ("2013-yilda tasdiqlangan, 2015-yilda ochilgan; 2020-yil iyulida JCI akkreditatsiyasidan o‘tgan Xitoydagi ilk III darajali bolalar ixtisoslashgan shifoxonasi. Gemato-onkologiya markazi: 150 o‘rin va 19 ta laminar oqimli steril xona; 2015-yildan beri 1 000 dan ortiq ildiz hujayra transplantatsiyasi. Leykemiya, gemofagotsitar limfogistiotsitoz (HLH), irsiy qon va immunitet kasalliklari; yiliga taxminan 1 200 nafar solid o‘smali bola.",
                 "Утверждена в 2013 году, открыта в 2015 году; в июле 2020 года стала первой в Китае специализированной детской больницей III уровня с аккредитацией JCI. Центр гемато-онкологии: 150 коек и 19 стерильных боксов с ламинарным потоком; более 1 000 трансплантаций стволовых клеток с 2015 года. Лейкозы, гемофагоцитарный лимфогистиоцитоз (ГЛГ), наследственные болезни крови и иммунитета; около 1 200 детей с солидными опухолями в год.",
                 "Approved in 2013 and opened in 2015; in July 2020 it became China's first Grade III paediatric specialty hospital to gain JCI accreditation. Its haemato-oncology centre has 150 beds and 19 laminar-flow sterile rooms and has done more than 1,000 stem-cell transplants since 2015. Leukaemia, HLH, inherited blood and immune disorders, and about 1,200 children with solid tumours a year."),
        "facilities": (["Gemato-onkologiya markazi: 150 o‘rin", "19 ta laminar oqimli steril xona"],
                       ["Центр гемато-онкологии: 150 коек", "19 стерильных боксов с ламинарным потоком"],
                       ["Haemato-oncology centre with 150 beds", "19 laminar-flow sterile rooms"]),
        "website": "https://chinamedwaypoint.com/",
    },
]

# Department titles: key -> (uz, ru, en)
DEPT = {
    "anaes": ("Anesteziologiya", "Анестезиология", "Anaesthesiology"),
    "nuc": ("Yadro tibbiyoti", "Ядерная медицина", "Nuclear medicine"),
    "pedsurg": ("Bolalar jarrohligi", "Детская хирургия", "Paediatric surgery"),
    "rare": ("Noyob (orfan) kasalliklar", "Редкие (орфанные) заболевания", "Rare diseases"),
    "burns": ("Kuyish va rekonstruktiv jarrohlik", "Комбустиология и реконструктивная хирургия", "Burns & reconstructive surgery"),
    "radio": ("Radiologiya", "Радиология", "Radiology"),
    "gp": ("Umumiy amaliyot", "Общая врачебная практика", "General practice"),
    "rehab": ("Reabilitatsiya tibbiyoti", "Реабилитационная медицина", "Rehabilitation medicine"),
    "sports": ("Sport tibbiyoti va artroskopiya", "Спортивная медицина и артроскопия", "Sports medicine & arthroscopy"),
    "ent": ("LOR va bosh-bo‘yin jarrohligi", "ЛОР и хирургия головы и шеи", "ENT and head & neck surgery"),
    "ophth": ("Oftalmologiya", "Офтальмология", "Ophthalmology"),
    "uro": ("Urologiya", "Урология", "Urology"),
    "hema": ("Gematologiya", "Гематология", "Haematology"),
    "hemonc": ("Gemato-onkologiya", "Гемато-онкология", "Haemato-oncology"),
    "bmt": ("Ildiz hujayra transplantatsiyasi", "Трансплантация стволовых клеток", "Stem-cell transplantation"),
    "cart": ("CAR-T hujayra terapiyasi", "CAR-T-клеточная терапия", "CAR-T cell therapy"),
    "pedcart": ("Bolalar CAR-T terapiyasi", "Детская CAR-T-терапия", "Paediatric CAR-T therapy"),
    "pedhemonc": ("Bolalar gemato-onkologiyasi", "Детская гемато-онкология", "Paediatric haemato-oncology"),
    "monc": ("Tibbiy onkologiya", "Медицинская онкология", "Medical oncology"),
    "gionc": ("Oshqozon-ichak onkologiyasi", "Онкология ЖКТ", "Gastrointestinal oncology"),
    "lymph": ("Limfomalar", "Лимфомы", "Lymphoma"),
    "onc": ("Onkologiya", "Онкология", "Oncology"),
}

E = {  # areas of work: key -> (uz, ru, en)
    "retina": ("To‘r parda va shishasimon tana kasalliklari", "Болезни сетчатки и стекловидного тела", "Vitreoretinal disease"),
    "neovasc": ("Ko‘zning neovaskulyar kasalliklari", "Неоваскулярные болезни глаза", "Ocular neovascular disease"),
    "uveitis": ("Ko‘z yallig‘lanishi", "Воспалительные болезни глаза", "Ocular inflammation"),
    "detach": ("To‘r parda ko‘chishi", "Отслойка сетчатки", "Retinal detachment"),
    "dr": ("Diabetik retinopatiya", "Диабетическая ретинопатия", "Diabetic retinopathy"),
    "amd": ("Yoshga bog‘liq makula degeneratsiyasi", "Возрастная макулярная дегенерация", "Age-related macular degeneration"),
    "uro_tumour": ("Siydik yo‘llari o‘smalari", "Опухоли мочевыводящих путей", "Urinary-tract tumours"),
    "stones": ("Siydik tosh kasalligi", "Мочекаменная болезнь", "Urinary stones"),
    "prostate": ("Prostata kasalliklari va saratoni", "Болезни и рак предстательной железы", "Prostate disease and cancer"),
    "mis": ("Kam invaziv jarrohlik", "Малоинвазивная хирургия", "Minimally invasive surgery"),
    "periop": ("Operatsiyadan oldingi va keyingi anesteziya yordami", "Периоперационная анестезиология", "Perioperative anaesthesia care"),
    "petct": ("PET/KT orqali o‘smalarni aniqlash va bosqichlash", "ПЭТ/КТ-диагностика и стадирование опухолей", "PET/CT tumour diagnosis and staging"),
    "pet": ("PET molekulyar tasvirlash", "ПЭТ-молекулярная визуализация", "PET molecular imaging"),
    "radionuclide": ("Maqsadli radionuklid terapiya", "Таргетная радионуклидная терапия", "Targeted radionuclide therapy"),
    "pedsurg": ("Murakkab bolalar jarrohligi", "Сложная детская хирургия", "Complex paediatric surgery"),
    "nbs": ("Yangi tug‘ilganlar skriningi", "Неонатальный скрининг", "Newborn screening"),
    "metabolic": ("Irsiy metabolik kasalliklar", "Наследственные болезни обмена", "Inherited metabolic disease"),
    "moldx": ("Molekulyar diagnostika", "Молекулярная диагностика", "Molecular diagnosis"),
    "repair": ("Jarohatlarni tiklash va rekonstruksiya", "Восстановление после травм и реконструкция", "Trauma repair and reconstruction"),
    "neuroimg": ("Neyrodegenerativ kasalliklar tasviri", "Визуализация нейродегенеративных болезней", "Neurodegenerative-disease imaging"),
    "spectral": ("Spektral KT va multimodal MRT", "Спектральная КТ и мультимодальная МРТ", "Spectral CT and multimodal MRI"),
    "gp": ("Surunkali kasalliklar profilaktikasi va skrining", "Профилактика хронических болезней и скрининг", "Chronic-disease prevention and screening"),
    "internal": ("Kompleks ichki kasalliklar", "Комплексная терапия внутренних болезней", "Comprehensive internal medicine"),
    "stroke_rehab": ("Insult va bosh miya jarohatidan keyingi reabilitatsiya", "Реабилитация после инсульта и травмы мозга", "Stroke and brain-injury rehabilitation"),
    "shoulder_knee": ("Yelka va tizza artroskopiyasi va rekonstruksiyasi", "Артроскопия и реконструкция плеча и колена", "Shoulder and knee arthroscopy and reconstruction"),
    "neurotology": ("Neyrootologiya", "Отоневрология", "Neurotology"),
    "cochlear": ("Koxlear implantatsiya va eshitishni tiklash", "Кохлеарная имплантация и восстановление слуха", "Cochlear implantation and hearing restoration"),
    "otology": ("Otologiya", "Отология", "Otology"),
    "hearing": ("Karlik profilaktikasi va eshitishni tiklash", "Профилактика глухоты и восстановление слуха", "Deafness prevention and hearing restoration"),
    "lymphoma": ("Limfomalar", "Лимфомы", "Lymphoma"),
    "myeloma": ("Ko‘p mielomasi", "Множественная миелома", "Multiple myeloma"),
    "cart": ("CAR-T hujayra terapiyasi", "CAR-T-клеточная терапия", "CAR-T cell therapy"),
    "haplo": ("Gaploidentik ildiz hujayra transplantatsiyasi", "Гаплоидентичная трансплантация стволовых клеток", "Haploidentical stem-cell transplantation"),
    "gvhd": ("Og‘ir “transplantat xo‘jayinga qarshi” kasalligi", "Тяжёлая реакция «трансплантат против хозяина»", "Severe graft-versus-host disease"),
    "elderly_tx": ("Keksa bemorlarda transplantatsiya", "Трансплантация у пожилых пациентов", "Transplantation in older adults"),
    "cns_lymphoma": ("Markaziy nerv tizimi limfomasi", "Лимфома центральной нервной системы", "Central nervous system lymphoma"),
    "nk_t": ("Ekstranodal NK/T-hujayrali limfoma", "Экстранодальная NK/T-клеточная лимфома", "Extranodal NK/T-cell lymphoma"),
    "malt": ("Ko‘z adneksasi MALT limfomasi", "MALT-лимфома придатков глаза", "Ocular adnexal MALT lymphoma"),
    "gi_onc": ("Oshqozon-ichak saratoni", "Рак ЖКТ", "Gastrointestinal cancer"),
    "mdt": ("Ko‘p tarmoqli saraton davolash (MDT)", "Мультидисциплинарное лечение рака (MDT)", "Multidisciplinary cancer care (MDT)"),
    "cll": ("Surunkali limfoleykoz", "Хронический лимфолейкоз", "Chronic lymphocytic leukaemia"),
    "mpn_mds": ("Mieloproliferativ neoplaziyalar va MDS", "Миелопролиферативные неоплазии и МДС", "Myeloproliferative neoplasms and MDS"),
    "ped_bmt": ("Bolalarda ildiz hujayra transplantatsiyasi", "Трансплантация стволовых клеток у детей", "Paediatric stem-cell transplantation"),
    "hlh": ("HLH va CAEBV", "ГЛГ и ХАЭБВ", "HLH and CAEBV"),
    "aplastic": ("Aplastik anemiya", "Апластическая анемия", "Aplastic anaemia"),
    "ped_all": ("Bolalarda B-hujayrali o‘tkir limfoblast leykemiya", "B-клеточный ОЛЛ у детей", "Paediatric B-cell ALL"),
}

PS = {  # position phrases: key -> (uz, ru, en)
    "prof": ("Professor", "Профессор", "Professor"),
    "chief": ("bosh shifokor", "главный врач", "Chief Physician"),
    "phd": ("PhD ilmiy rahbari", "научный руководитель PhD", "PhD supervisor"),
    "masters": ("magistratura ilmiy rahbari", "научный руководитель магистратуры", "master's supervisor"),
    "director": ("bo‘lim direktori", "директор отделения", "department director"),
    "deputy": ("bo‘lim direktori o‘rinbosari", "заместитель директора отделения", "deputy director"),
    "lvl2": ("II darajali professor", "профессор II уровня", "Level II Professor"),
    "assoc": ("Dotsent", "Доцент", "Associate Professor"),
    "president": ("shifoxona prezidenti", "президент больницы", "hospital President"),
    "md": ("tibbiyot fanlari doktori", "доктор медицины", "MD"),
}


def pos(*keys):
    return tuple(", ".join(PS[k][i] for k in keys) for i in range(3))


def doc(slug, name, hosp, spec, dept, position, years, education, expertise, bio=None):
    return {"slug": slug, "name": name, "hospital": hosp, "specialty": spec, "dept": dept, "position": position,
            "years": years, "education": education, "expertise": expertise, "bio": bio, "languages": ""}


T = lambda uz, ru, en: (uz, ru, en)  # noqa: E731  (readability for literal (uz, ru, en) texts)

DOCTORS = [
    # ------------------------------------------------ MediConnex: Shanghai General Hospital (eng.shgh.cn profiles)
    doc("xu-xun", "Xu Xun", "shanghai-general-hospital", "ophthalmology", "ophth", pos("prof", "chief", "phd"), 0, [],
        ["retina", "neovasc", "uveitis"]),
    doc("sun-xiaodong", "Sun Xiaodong", "shanghai-general-hospital", "ophthalmology", "ophth", pos("prof", "chief", "phd"), 0, [],
        ["detach", "dr", "amd"]),
    doc("xia-shujie", "Xia Shujie", "shanghai-general-hospital", "urology", "uro", pos("prof", "chief", "phd"), 0, [],
        ["uro_tumour", "stones", "prostate", "mis"]),
    doc("han-bangmin", "Han Bangmin", "shanghai-general-hospital", "urology", "uro", pos("chief", "md", "phd"), 0, [],
        ["prostate", "uro_tumour"]),
    # ------------------------------------------------ MediConnex: other Shanghai partner hospitals (mediconnex.com.cn/hospitals/*)
    doc("xiao-jie", "Xiao Jie", "renji-hospital-shanghai", None, "anaes", pos("chief", "masters", "deputy"), 0,
        ["Visiting scholar — University of Pennsylvania", "AHA Basic Life Support instructor trainer"], ["periop"]),
    doc("liu-jianjun", "Liu Jianjun", "renji-hospital-shanghai", "diagnostics", "nuc", pos("prof", "chief", "phd", "director"), 0, [],
        ["petct"]),
    doc("wu-yeming", "Wu Yeming", "xinhua-hospital-shanghai", "pediatrics", "pedsurg", pos("md", "chief", "phd"), 40,
        ["Training — Schneider Children's Medical Center of Israel",
         "Training — children's hospitals of the University of Chicago and the University of Michigan"], ["pedsurg"]),
    doc("gu-xuefan", "Gu Xuefan", "xinhua-hospital-shanghai", "pediatrics", "rare", pos("lvl2", "chief", "phd"), 0,
        ["Doctorate — Pierre and Marie Curie University, Paris"], ["nbs", "metabolic", "moldx"]),
    doc("liu-yan", "Liu Yan", "ruijin-hospital-shanghai", "cosmetic-surgery", "burns", pos("assoc"), 30, [], ["repair"]),
    doc("yan-fuhua", "Yan Fuhua", "ruijin-hospital-shanghai", "diagnostics", "radio", pos("prof", "director"), 35, [],
        ["neuroimg", "spectral"]),
    doc("pan-zhigang", "Pan Zhigang", "zhongshan-hospital-fudan", None, "gp", pos("chief", "phd", "director"), 0, [], ["gp"]),
    doc("zhu-shanzhu", "Zhu Shanzhu", "zhongshan-hospital-fudan", None, "gp", pos("prof", "chief", "phd"), 55, [], ["internal"]),
    doc("shi-hongcheng", "Shi Hongcheng", "zhongshan-hospital-fudan", "diagnostics", "nuc", pos("prof", "director"), 30, [],
        ["pet", "radionuclide"]),
    doc("wu-yi", "Wu Yi", "huashan-hospital-fudan", "rehabilitation", "rehab", pos("prof", "chief", "phd", "director"), 40, [],
        ["stroke_rehab"]),
    doc("he-yaohua", "He Yaohua", "shanghai-sixth-peoples-hospital", "orthopedics", "sports", pos("prof", "chief", "director"), 0, [],
        ["shoulder_knee"]),
    doc("yin-shankai", "Yin Shankai", "shanghai-sixth-peoples-hospital", "ent", "ent", pos("lvl2", "chief"), 0,
        ["Training — House Ear Institute (USA)", "Training — Gruppo Otologico (Italy)"], ["neurotology"]),
    doc("shi-haibo", "Shi Haibo", "shanghai-sixth-peoples-hospital", "ent", "ent", pos("prof", "chief", "phd", "director"), 0,
        ["Doctor of Medicine — Kyushu University, Japan"], ["otology", "cochlear"]),
    doc("wu-hao", "Wu Hao", "shanghai-ninth-peoples-hospital", "ent", "ent", pos("prof", "chief", "president"), 0, [],
        ["hearing", "cochlear"]),

    # ------------------------------------------------ ChinaMed Waypoint (service manuals, section 5)
    doc("peihua-lu", "Dr. Peihua Lu", "hebei-yanda-lu-daopei-hospital", "hematology", "lymph",
        T("Lu Daopei tibbiyot guruhining tibbiy ijrochi prezidenti, limfoma va mieloma markazi rahbari",
          "Медицинский исполнительный президент группы Lu Daopei, руководитель центра лимфом и миеломы",
          "Medical Executive President of Lu Daopei Medical Group; head of the Lymphoma & Myeloma Center"),
        0, ["US medical licence; practised haematology-oncology in the United States"], ["lymphoma", "myeloma", "cart"],
        T("AQShda gemato-onkolog bo‘lib ishlagan va AQSh tibbiy litsenziyasiga ega. U rahbarlik qiladigan markaz Xitoyda multipl mielomada BCMA CAR-T terapiyasini ilk qo‘llaganlardan; 100 dan ortiq bemor davolangan.",
          "Работал(а) гемато-онкологом в США и имеет американскую медицинскую лицензию. Возглавляемый центр одним из первых в Китае применил BCMA CAR-T при множественной миеломе; пролечено более 100 пациентов.",
          "Practised haematology-oncology in the United States and holds a US medical licence. The centre was among China's first to use BCMA CAR-T for multiple myeloma and has treated more than 100 patients.")),
    doc("xian-zhang", "Dr. Xian Zhang", "hebei-yanda-lu-daopei-hospital", "hematology", "cart",
        T("Limfoma va mieloma markazi shifokori", "Врач центра лимфом и миеломы", "Physician, Lymphoma & Myeloma Center"),
        0, [], ["myeloma", "cart"],
        T("2025-yilda Blood Advances jurnalida chop etilgan BCMA nanotanachali CAR-T tadqiqotiga rahbarlik qilgan: murakkab qaytalangan mielomada 3 oylik umumiy javob 100% (27/27).",
          "Руководил(а) исследованием BCMA CAR-T на нанотелах (Blood Advances, 2025): общий ответ через 3 месяца — 100% (27/27) при сложной рецидивирующей миеломе.",
          "Led the 2025 Blood Advances study of a dual-nanobody BCMA CAR-T: a 100% three-month response rate (27/27) in complex relapsed myeloma.")),
    doc("kai-hu", "Dr. Kai Hu", "beijing-gobroad-hospital", "hematology", "lymph",
        T("Gematologiya (limfoma/mieloma) bo‘limi rahbari", "Руководитель отделения гематологии (лимфомы/миелома)", "Head of Hematology (Lymphoma/Myeloma)"),
        0, ["Former deputy director of haematology — Peking University Third Hospital"], ["lymphoma", "myeloma", "cns_lymphoma", "cart"]),
    doc("tong-wu", "Dr. Tong Wu", "beijing-gobroad-hospital", "transplantation", "bmt",
        T("Transplantatsiya dasturi rahbari", "Руководитель программы трансплантации", "Head of the transplant programme"),
        30, ["NIH-trained transplant physician", "Ten years as director of transplantation — Beijing Lu Daopei Hospital"],
        ["haplo", "elderly_tx", "gvhd", "cart"]),
    doc("lugui-qiu", "Dr. Lugui Qiu", "beijing-gobroad-hospital", "hematology", "lymph",
        T("Gemato-onkologiya jamoasi a’zosi; CAMS Gematologiya instituti limfoma markazi direktori",
          "Член гемато-онкологической команды; директор центра лимфом Института гематологии CAMS",
          "Haemato-oncology team member; Director of the Lymphoma Center, Institute of Hematology & Blood Diseases Hospital, CAMS"),
        0, ["Editorial board member — Blood Advances", "Member — International Myeloma Working Group"], ["lymphoma", "myeloma"]),
    doc("chunrong-tong", "Dr. Chunrong Tong", "beijing-gobroad-hospital", "hematology", "cart",
        T("CAR-T terapiyasi bo‘yicha mutaxassis", "Специалист по CAR-T-терапии", "CAR-T specialist"),
        0, [], ["cart", "lymphoma", "myeloma"],
        T("Xitoyda CAR-T bo‘yicha ilk tadqiqotchilardan; jamoasi qaytalangan leykemiya, limfoma va mieloma bilan 4 000 dan ortiq bemorni kamida 11 xil nishon bilan davolagan.",
          "Один из первых исследователей CAR-T в Китае; команда пролечила более 4 000 пациентов с рецидивами лейкозов, лимфом и миеломы, используя не менее 11 мишеней.",
          "One of China's earliest CAR-T investigators; the team has treated more than 4,000 patients with relapsed leukaemia, lymphoma and myeloma across at least 11 targets.")),
    doc("ming-lu", "Dr. Ming Lu", "beijing-gobroad-hospital", "oncology", "gionc",
        T("Oshqozon-ichak onkologiyasi jamoasi rahbari", "Руководитель команды онкологии ЖКТ", "Head of the Gastrointestinal Oncology team"),
        0, [], ["gi_onc", "cart"]),
    doc("pan-jing", "Dr. Pan Jing", "beijing-gobroad-hospital", "pediatrics", "pedcart",
        T("Bolalar CAR-T dasturi direktori", "Директор детской программы CAR-T", "Director of the paediatric CAR-T programme"),
        0, [], ["ped_all", "cart", "ped_bmt"],
        T("Bolalar CAR-T terapiyasi bo‘yicha Xitoyning eng tajribali tadqiqotchilaridan (2015-yildan); ketma-ket CD19/CD22 CAR-T usuli The Lancet Oncology (2023) jurnalida chop etilgan.",
          "Один из самых опытных исследователей детской CAR-T-терапии в Китае (с 2015 года); последовательная схема CD19/CD22 CAR-T опубликована в The Lancet Oncology (2023).",
          "One of China's most experienced paediatric CAR-T investigators (since 2015); the sequential CD19/CD22 CAR-T approach was published in The Lancet Oncology (2023).")),
    doc("jingwen-wang", "Prof. Jingwen Wang", "beijing-arion-cancer-center", "oncology", "lymph",
        T("Professor, limfoma markazi rahbari", "Профессор, руководитель центра лимфом", "Professor, Head of the Lymphoma Center"),
        0, [], ["lymphoma", "nk_t", "malt"]),
    doc("zhonghuang-xu", "Prof. Zhonghuang Xu", "beijing-arion-cancer-center", "oncology", "onc",
        T("Professor, shifoxona prezidenti", "Профессор, президент больницы", "Professor, hospital President"),
        0, [], ["mdt"]),
    doc("linli-xuan", "Dr. Linli Xuan", "shanghai-jiahui-international-hospital", "oncology", "monc",
        T("Jiahui xalqaro saraton markazi tibbiy onkologiya rahbari", "Руководитель медицинской онкологии Международного онкоцентра Jiahui",
          "Chief of Medical Oncology, Jiahui International Cancer Center"),
        30, ["Haematology training — Huashan Hospital, Fudan University",
             "Residency and fellowship in medical oncology and haematology — University Hospitals, Case Western Reserve University, Cleveland",
             "ABIM board certification: internal medicine, medical oncology, haematology", "Member — ASCO"],
        ["myeloma", "lymphoma", "cll", "mpn_mds"],
        T("Xitoy va AQShda 30 yildan ortiq tajriba; AQShda 20 yildan ortiq onkolog-gematolog bo‘lib ishlagan.",
          "Более 30 лет опыта в Китае и США; более 20 лет практиковал(а) онкологию и гематологию в США.",
          "More than 30 years of experience in China and the US, including over two decades of oncology and haematology practice in the United States.")),
    doc("sun-yuan", "Prof. Sun Yuan", "beijing-jingdu-childrens-hospital", "pediatrics", "pedhemonc",
        T("Asoschi prezident, gemato-onkologiya markazi direktori", "Президент-основатель, директор центра гемато-онкологии",
          "Founding President and Director of the Haemato-Oncology Center"),
        0, ["Member — American Society of Hematology", "Member — International Society for Histiocytosis"],
        ["ped_bmt", "hlh", "aplastic"],
        T("Faoliyati davomida 2 000 dan ortiq ildiz hujayra transplantatsiyasini shaxsan bajargan; bolalarda HLH/CAEBV transplantatsiya tizimini yaratgan.",
          "Лично выполнил(а) более 2 000 трансплантаций стволовых клеток; создал(а) систему трансплантации при ГЛГ/ХАЭБВ у детей.",
          "Has personally performed more than 2,000 stem-cell transplants and built the paediatric HLH/CAEBV transplant programme.")),
]

# Indicative prices from the ChinaMed Waypoint manuals (USD): treatment slug, from, to
PRICES = [("bone-marrow-transplant", 150000, 200000)]

# ------------------------------------------------------------------ "Official partners" page (/p/official-partners)
PARTNERS_PAGE = {
    "slug": "official-partners",
    "title": ("Rasmiy hamkorlarimiz", "Наши официальные партнёры", "Our official partners"),
    "subtitle": ("MedMapp bemorlarni shu kompaniyalar va ularning hamkor shifoxonalari bilan bog‘laydi.",
                 "MedMapp связывает пациентов с этими компаниями и их клиниками-партнёрами.",
                 "MedMapp connects patients with these companies and their partner hospitals."),
    "body": (
        "<h2>MediConnex</h2>"
        "<p>Xitoyda davolanishni tashkil qiluvchi kompaniya (MediConnex HongKong Limited). Shanxaydagi yetakchi 3A darajali "
        "shifoxonalar bilan ishlaydi: Renji, Ruijin, Zhongshan, Huashan, Shanxay oltinchi va to‘qqizinchi xalq shifoxonalari, "
        "Xinhua, Shanxay umumiy shifoxonasi, Fudan ko‘z va LOR shifoxonasi, Red House va boshqalar. Konsultatsiya, yozma smeta, "
        "safar rejasi, davolanish va hujjatlarni topshirishgacha hamrohlik.</p>"
        "<p><a href=\"https://mediconnex.com.cn/\" target=\"_blank\" rel=\"noopener\">mediconnex.com.cn</a> · "
        "<a href=\"/hospitals?country=china\">Shifoxonalar ro‘yxati</a></p>"
        "<h2>ChinaMed Waypoint</h2>"
        "<p>Xitoyda gemato-onkologiya (leykemiya, limfoma, mieloma), ildiz hujayra transplantatsiyasi va CAR-T terapiyasini "
        "tashkil qiluvchi kompaniya. Hamkor shifoxonalar: Hebei Yanda Lu Daopei, Beijing GoBroad, Beijing Arion Cancer Center, "
        "Shanghai Jiahui International, Perennial General Hospital Tianjin va Beijing Jingdu bolalar shifoxonasi. Ish tartibi: "
        "hujjatlarni ko‘rib chiqish, mos shifoxona va mutaxassisni tanlash, yozma davolash rejasi va smeta, viza, kasalxonaga "
        "tezkor yotqizish va davolanishdan keyingi kuzatuv.</p>"
        "<p><a href=\"https://chinamedwaypoint.com/\" target=\"_blank\" rel=\"noopener\">chinamedwaypoint.com</a></p>"
        "<h2>Dr.Galen</h2>"
        "<p>Onlayn tibbiy konsultatsiya platformasi (Dr.Galen Pte Ltd, 2018-yildan). Bemor uydan turib shifokor bilan masofaviy "
        "maslahatlashishi va ikkinchi fikr olishi mumkin.</p>"
        "<p><a href=\"https://drgalen.org/\" target=\"_blank\" rel=\"noopener\">drgalen.org</a></p>",

        "<h2>MediConnex</h2>"
        "<p>Компания, организующая лечение в Китае (MediConnex HongKong Limited). Работает с ведущими больницами категории 3A "
        "в Шанхае: Renji, Ruijin, Zhongshan, Huashan, Шестая и Девятая народные больницы Шанхая, Xinhua, Shanghai General "
        "Hospital, Глазная и ЛОР-больница Фудань, Red House и другими. Сопровождение от консультации, письменной сметы и плана "
        "поездки до лечения и передачи медицинских документов.</p>"
        "<p><a href=\"https://mediconnex.com.cn/\" target=\"_blank\" rel=\"noopener\">mediconnex.com.cn</a> · "
        "<a href=\"/ru/hospitals?country=china\">Список клиник</a></p>"
        "<h2>ChinaMed Waypoint</h2>"
        "<p>Компания, организующая в Китае лечение гемато-онкологических заболеваний (лейкозы, лимфомы, миелома), "
        "трансплантацию стволовых клеток и CAR-T-терапию. Больницы-партнёры: Hebei Yanda Lu Daopei, Beijing GoBroad, Beijing "
        "Arion Cancer Center, Shanghai Jiahui International, Perennial General Hospital Tianjin и детская больница Beijing "
        "Jingdu. Порядок работы: анализ документов, выбор больницы и специалиста, письменный план лечения и смета, виза, "
        "ускоренная госпитализация и наблюдение после лечения.</p>"
        "<p><a href=\"https://chinamedwaypoint.com/\" target=\"_blank\" rel=\"noopener\">chinamedwaypoint.com</a></p>"
        "<h2>Dr.Galen</h2>"
        "<p>Платформа онлайн-консультаций с врачами (Dr.Galen Pte Ltd, с 2018 года). Пациент может дистанционно "
        "проконсультироваться с врачом и получить второе мнение, не выходя из дома.</p>"
        "<p><a href=\"https://drgalen.org/\" target=\"_blank\" rel=\"noopener\">drgalen.org</a></p>",

        "<h2>MediConnex</h2>"
        "<p>A company that arranges treatment in China (MediConnex HongKong Limited). It works with leading Grade 3A hospitals "
        "in Shanghai: Renji, Ruijin, Zhongshan, Huashan, Shanghai Sixth and Ninth People's Hospitals, Xinhua, Shanghai General "
        "Hospital, the Fudan Eye & ENT Hospital, Red House and others, with support from the first consultation, written "
        "estimate and travel plan through treatment and the handover of medical records.</p>"
        "<p><a href=\"https://mediconnex.com.cn/\" target=\"_blank\" rel=\"noopener\">mediconnex.com.cn</a> · "
        "<a href=\"/en/hospitals?country=china\">Hospital list</a></p>"
        "<h2>ChinaMed Waypoint</h2>"
        "<p>A company that arranges haemato-oncology care in China (leukaemia, lymphoma, myeloma), stem-cell transplantation "
        "and CAR-T therapy. Partner hospitals: Hebei Yanda Lu Daopei, Beijing GoBroad, Beijing Arion Cancer Center, Shanghai "
        "Jiahui International, Perennial General Hospital Tianjin and Beijing Jingdu Children's Hospital. The process: case "
        "review, matching to a hospital and specialist, a written treatment plan and estimate, visa support, fast-track "
        "admission and follow-up after treatment.</p>"
        "<p><a href=\"https://chinamedwaypoint.com/\" target=\"_blank\" rel=\"noopener\">chinamedwaypoint.com</a></p>"
        "<h2>Dr.Galen</h2>"
        "<p>An online medical consultation platform (Dr.Galen Pte Ltd, since 2018). Patients can consult a doctor remotely and "
        "get a second opinion from home.</p>"
        "<p><a href=\"https://drgalen.org/\" target=\"_blank\" rel=\"noopener\">drgalen.org</a></p>",
    ),
    "source_note": "mediconnex.com.cn; ChinaMed Waypoint service manuals (2026); drgalen.org",
}
