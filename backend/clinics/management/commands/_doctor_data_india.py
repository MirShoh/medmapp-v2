"""Senior doctors of the 20 Indian hospitals in the catalogue (3 per hospital; 2 for Tata Memorial, whose site has no
doctor directory).

Source: each hospital's own website (doctor profile or department page), read on 2026-12-10; the profile URL is noted
above every entry. Only what the page states is used: title, department, years of experience ("N+" on the page is
stored as N; 0 = not stated), degrees and languages. Areas of work are listed only where the page names them.
"""

# Department titles: key -> (uz, ru, en)
DEPT = {
    "card": ("Kardiologiya", "Кардиология", "Cardiology"),
    "icard": ("Interventsion kardiologiya", "Интервенционная кардиология", "Interventional cardiology"),
    "ep": ("Kardiologiya va elektrofiziologiya", "Кардиология и электрофизиология", "Cardiology & electrophysiology"),
    "csurg": ("Kardiojarrohlik", "Кардиохирургия", "Cardiac surgery"),
    "pcsurg": ("Bolalar va tug‘ma yurak nuqsonlari jarrohligi", "Детская и врождённая кардиохирургия", "Paediatric & congenital heart surgery"),
    "htx": ("Yurak va o‘pka transplantatsiyasi", "Трансплантация сердца и лёгких", "Heart & lung transplantation"),
    "ltx": ("Jigar transplantatsiyasi va gepatobiliar jarrohlik", "Трансплантация печени и гепатобилиарная хирургия", "Liver transplant & HPB surgery"),
    "sonc": ("Jarrohlik onkologiyasi", "Хирургическая онкология", "Surgical oncology"),
    "monc": ("Tibbiy onkologiya", "Медицинская онкология", "Medical oncology"),
    "onc": ("Onkologiya", "Онкология", "Oncology"),
    "hemonc": ("Gemato-onkologiya va ilik transplantatsiyasi", "Гемато-онкология и трансплантация костного мозга", "Haemato-oncology & BMT"),
    "ortho": ("Ortopediya va bo‘g‘imlarni almashtirish", "Ортопедия и эндопротезирование", "Orthopaedics & joint replacement"),
    "spine": ("Umurtqa jarrohligi", "Хирургия позвоночника", "Spine surgery"),
    "neuro": ("Neyroxirurgiya", "Нейрохирургия", "Neurosurgery"),
    "uro": ("Urologiya va uro-onkologiya", "Урология и онкоурология", "Urology & uro-oncology"),
    "gastro": ("Gastroenterologiya", "Гастроэнтерология", "Gastroenterology"),
    "gisurg": ("Oshqozon-ichak jarrohligi", "Хирургия ЖКТ", "Gastrointestinal surgery"),
    "hn": ("Bosh-bo‘yin onkologiyasi va plastik jarrohlik", "Онкология головы и шеи и пластическая хирургия", "Head & neck oncology and plastic surgery"),
}

# Areas of work: key -> (uz, ru, en)
EXP = {
    "pci": ("Koronar angiografiya va angioplastika", "Коронарография и ангиопластика", "Coronary angiography & angioplasty"),
    "tavi": ("TAVI va strukturaviy yurak aralashuvlari", "TAVI и структурные вмешательства на сердце", "TAVI & structural heart interventions"),
    "devices": ("Pacemaker, ICD va CRT o‘rnatish", "Имплантация кардиостимуляторов, ICD и CRT", "Pacemaker, ICD & CRT implantation"),
    "ep": ("Elektrofiziologiya va aritmiyalar", "Электрофизиология и аритмии", "Electrophysiology & arrhythmia"),
    "mitral": ("Mitral klapan aralashuvlari", "Вмешательства на митральном клапане", "Mitral valve interventions"),
    "laa": ("Chap bo‘lmacha quloqchasini yopish", "Закрытие ушка левого предсердия", "Left atrial appendage closure"),
    "device_closure": ("Yurak nuqsonlarini okkluder bilan yopish", "Закрытие дефектов сердца окклюдером", "Device closure of heart defects"),
    "cabg": ("Koronar shuntlash (CABG)", "Аортокоронарное шунтирование (АКШ)", "Coronary bypass (CABG)"),
    "valve": ("Yurak klapanlarini tiklash va almashtirish", "Пластика и протезирование клапанов сердца", "Heart valve repair & replacement"),
    "mics": ("Kam invaziv yurak jarrohligi", "Малоинвазивная кардиохирургия", "Minimally invasive heart surgery"),
    "aorta": ("Aorta kasalliklari jarrohligi", "Хирургия аорты", "Aortic surgery"),
    "pcs": ("Bolalar yurak jarrohligi", "Детская кардиохирургия", "Paediatric cardiac surgery"),
    "vascular": ("Periferik qon tomir jarrohligi", "Периферическая сосудистая хирургия", "Peripheral vascular surgery"),
    "heart_tx": ("Yurak transplantatsiyasi", "Трансплантация сердца", "Heart transplantation"),
    "lung_tx": ("O‘pka transplantatsiyasi", "Трансплантация лёгких", "Lung transplantation"),
    "vad": ("Og‘ir yurak yetishmovchiligi va VAD", "Тяжёлая сердечная недостаточность и VAD", "End-stage heart failure & VAD"),
    "liver_tx": ("Jigar transplantatsiyasi", "Трансплантация печени", "Liver transplantation"),
    "ped_liver_tx": ("Bolalarda jigar transplantatsiyasi", "Трансплантация печени у детей", "Paediatric liver transplantation"),
    "hpb": ("Gepato-pankreato-biliar jarrohlik", "Гепатопанкреатобилиарная хирургия", "Hepato-pancreato-biliary surgery"),
    "kidney_tx": ("Buyrak transplantatsiyasi", "Трансплантация почки", "Kidney transplantation"),
    "surg_onc": ("Saratonni jarrohlik yo‘li bilan davolash", "Хирургическое лечение рака", "Cancer surgery"),
    "breast_onc": ("Sut bezi saratoni jarrohligi", "Хирургия рака молочной железы", "Breast cancer surgery"),
    "hn_onc": ("Bosh-bo‘yin saratoni jarrohligi", "Хирургия опухолей головы и шеи", "Head & neck cancer surgery"),
    "robotic_onc": ("Robotik onkojarrohlik", "Роботическая онкохирургия", "Robotic cancer surgery"),
    "gi_onc": ("Oshqozon-ichak saratoni jarrohligi", "Хирургия рака ЖКТ", "GI cancer surgery"),
    "leukaemia": ("Leykemiya va limfomalar", "Лейкозы и лимфомы", "Leukaemias & lymphomas"),
    "solid": ("Solid o‘smalar kimyoterapiyasi", "Химиотерапия солидных опухолей", "Solid-tumour chemotherapy"),
    "bmt": ("Suyak iligi (ildiz hujayra) transplantatsiyasi", "Трансплантация костного мозга", "Bone marrow transplantation"),
    "cart": ("CAR-T hujayra terapiyasi", "CAR-T-клеточная терапия", "CAR-T cell therapy"),
    "joint": ("Bo‘g‘imlarni almashtirish", "Эндопротезирование суставов", "Joint replacement"),
    "knee": ("Tizza bo‘g‘imini almashtirish", "Эндопротезирование коленного сустава", "Knee replacement"),
    "hip": ("Son-chanoq bo‘g‘imi jarrohligi", "Хирургия тазобедренного сустава", "Hip surgery"),
    "robotic_joint": ("Robotik bo‘g‘im jarrohligi", "Роботическое эндопротезирование", "Robotic joint replacement"),
    "arthroscopy": ("Artroskopiya va sport jarohatlari", "Артроскопия и спортивные травмы", "Arthroscopy & sports injuries"),
    "trauma": ("Travmatologiya va oyoq-qo‘l rekonstruksiyasi", "Травматология и реконструкция конечностей", "Trauma & limb reconstruction"),
    "deformity": ("Deformatsiyalarni tuzatish va suyakni uzaytirish", "Коррекция деформаций и удлинение конечностей", "Deformity correction & limb lengthening"),
    "mis_spine": ("Kam invaziv umurtqa jarrohligi", "Малоинвазивная хирургия позвоночника", "Minimally invasive spine surgery"),
    "scoliosis": ("Skolioz jarrohligi", "Хирургия сколиоза", "Scoliosis surgery"),
    "endo_spine": ("Endoskopik umurtqa jarrohligi", "Эндоскопическая хирургия позвоночника", "Endoscopic spine surgery"),
    "brain_tumour": ("Bosh miya o‘smalari jarrohligi", "Хирургия опухолей головного мозга", "Brain tumour surgery"),
    "endo_brain": ("Endoskopik miya jarrohligi", "Эндоскопическая хирургия мозга", "Endoscopic brain surgery"),
    "skull_base": ("Kalla asosi va kranio-vertebral jarrohlik", "Хирургия основания черепа и краниовертебральной зоны", "Skull-base & craniovertebral surgery"),
    "radiosurgery": ("Stereotaktik radiojarrohlik", "Стереотаксическая радиохирургия", "Stereotactic radiosurgery"),
    "trigeminal": ("Trigeminal nevralgiya jarrohligi", "Хирургия невралгии тройничного нерва", "Trigeminal neuralgia surgery"),
    "ped_neuro": ("Bolalar neyroxirurgiyasi", "Детская нейрохирургия", "Paediatric neurosurgery"),
    "neuro_onc": ("Neyro-onkologiya", "Нейроонкология", "Neuro-oncology"),
    "uro_onc": ("Prostata, buyrak va siydik pufagi saratoni", "Рак простаты, почки и мочевого пузыря", "Prostate, kidney & bladder cancer"),
    "robotic_uro": ("Robotik urologik operatsiyalar", "Роботические урологические операции", "Robotic urological surgery"),
    "endoscopy": ("Terapevtik endoskopiya (ERCP)", "Терапевтическая эндоскопия (ЭРХПГ)", "Therapeutic endoscopy (ERCP)"),
    "lap": ("Laparoskopik va kam invaziv jarrohlik", "Лапароскопическая и малоинвазивная хирургия", "Laparoscopic & minimally invasive surgery"),
    "bariatric": ("Bariatrik va metabolik jarrohlik", "Бариатрическая и метаболическая хирургия", "Bariatric & metabolic surgery"),
    "oesophageal": ("Qizilo‘ngach jarrohligi", "Хирургия пищевода", "Oesophageal surgery"),
    "reconstruction": ("Rekonstruktiv plastik jarrohlik", "Реконструктивная пластическая хирургия", "Reconstructive plastic surgery"),
}

# Position phrases: key -> (uz, ru, en)
POS = {
    "chairman": ("Rais (Chairman)", "Председатель (Chairman)", "Chairman"),
    "director": ("Direktor", "Директор", "Director"),
    "head": ("Bo‘lim rahbari", "Руководитель отделения", "Head of Department"),
    "sr_prof": ("Katta professor", "Старший профессор", "Senior Professor"),
    "prof_head": ("Professor, bo‘lim rahbari", "Профессор, руководитель отделения", "Professor and Head of Department"),
    "pd": ("Bosh direktor (Principal Director)", "Главный директор (Principal Director)", "Principal Director"),
    "sr_cons": ("Katta konsultant", "Старший консультант", "Senior Consultant"),
    "cons": ("Konsultant", "Консультант", "Consultant"),
    "section_head": ("Bo‘lim rahbari (Section Head)", "Руководитель секции (Section Head)", "Section Head"),
    "unit_chief": ("Bo‘linma rahbari", "Руководитель подразделения", "Unit Chief"),
    "cath_chief": ("Kateterizatsiya laboratoriyasi rahbari", "Руководитель катетеризационной лаборатории", "Chief of Cath Lab"),
    "founder": ("Asoschi va rais", "Основатель и председатель", "Founder & Chairman"),
    "ceo": ("Bosh ijrochi direktor va jarrohlik onkologiyasi rahbari", "Генеральный директор и руководитель хирургической онкологии", "CEO & Head of Surgical Oncology"),
    "tmc_dir": ("Tata Memorial Centre direktori", "Директор Tata Memorial Centre", "Director, Tata Memorial Centre"),
    "tmh_dir": ("Tata Memorial Hospital direktori", "Директор Tata Memorial Hospital", "Director, Tata Memorial Hospital"),
    "specialist": ("Mutaxassis shifokor", "Врач-специалист", "Specialist"),
}


def doc(slug, name, hosp, spec, dept, pos, years, education, expertise, languages=""):
    return {"slug": slug, "name": name, "hospital": hosp, "specialty": spec, "dept": dept, "position": POS[pos],
            "years": years, "education": education, "expertise": expertise, "languages": languages}


DOCTORS = [
    # ---------------------------------------------------------- Apollo Hospitals, Greams Road, Chennai
    # apollohospitals.com/doctors/interventional-cardiologist/chennai/dr-y-vijayachandra-reddy
    doc("y-vijayachandra-reddy", "Dr. Y. Vijayachandra Reddy", "apollo-hospitals-chennai", "cardiology", "icard", "specialist", 27,
        ["MD, DM, MRCP (UK), FACC, FCSI, CCDS",
         "British Commonwealth Scholar in Interventional Cardiology — University Hospital of Wales, Cardiff, UK"],
        ["pci"], "English, Hindi, Telugu, Tamil"),
    # apollohospitals.com/doctors/orthopedician/chennai/dr-madan-mohan-reddy
    doc("madan-mohan-reddy", "Dr. Madan Mohan Reddy", "apollo-hospitals-chennai", "orthopedics", "ortho", "specialist", 30,
        ["MBBS, MS (Ortho), MD, FRCS"], ["joint", "robotic_joint"], "English, Telugu, Tamil, Hindi, Bengali"),
    # apollohospitals.com/doctors/cardio-thoracic-surgeon/chennai/dr-kumud-kumar-dhital
    doc("kumud-kumar-dhital", "Dr. Kumud Kumar Dhital", "apollo-hospitals-chennai", "transplantation", "htx", "specialist", 25,
        ["BSc, BM BCh (Oxon)", "FRCS (Eng), FRCS-CTh (UK)", "PhD, FRACS"],
        ["heart_tx", "lung_tx"], "English, Nepali, Italian, Hindi, French"),

    # ---------------------------------------------------------- Indraprastha Apollo Hospitals, New Delhi
    # apollohospitals.com/doctors/surgical-oncologist/delhi/dr-harit-kumar-chaturvedi
    doc("harit-kumar-chaturvedi", "Dr. Harit Kumar Chaturvedi", "indraprastha-apollo-new-delhi", "oncology", "sonc", "ceo", 38,
        ["MBBS", "MS (General Surgery)", "MCh (Surgical Oncology)"], ["surg_onc", "breast_onc", "hn_onc"], "English, Hindi"),
    # apollohospitals.com/doctors/orthopedician/delhi/dr-prof-raju-vaishya
    doc("raju-vaishya", "Prof. Dr. Raju Vaishya", "indraprastha-apollo-new-delhi", "orthopedics", "ortho", "specialist", 40,
        ["MBBS, MS (Orth)", "MCh (Liverpool)", "FRCS (London), FACS (USA)", "PG DHA"], ["joint"], "English, Hindi"),
    # apollohospitals.com/doctors/liver-transplant-surgeon/delhi/dr-neerav-goyal
    doc("neerav-goyal", "Dr. Neerav Goyal", "indraprastha-apollo-new-delhi", "transplantation", "ltx", "specialist", 25,
        ["MBBS, DNB", "Diploma in General Surgery & Surgical Gastroenterology"], ["liver_tx"], "English, Hindi"),

    # ---------------------------------------------------------- Medanta – The Medicity, Gurugram
    # medanta.org/hospitals-near-me/gurugram-hospital/speciality/cardiology/doctor/dr-anil-bhan
    doc("anil-bhan", "Dr. Anil Bhan", "medanta-the-medicity-gurugram", "cardiology", "csurg", "chairman", 0,
        ["MBBS", "MS (General Surgery)", "MCh (CTVS)"], ["aorta", "pcs", "valve", "vascular"]),
    # medanta.org/.../oncology/doctor/dr-ashok-kumar-vaid
    doc("ashok-kumar-vaid", "Dr. Ashok Kumar Vaid", "medanta-the-medicity-gurugram", "oncology", "monc", "chairman", 41,
        ["MBBS", "MD (General Medicine)", "DM (Medical Oncology)"], ["leukaemia", "solid"]),
    # medanta.org/.../orthopaedics/doctor/dr-ashok-rajgopal
    doc("ashok-rajgopal", "Dr. Ashok Rajgopal", "medanta-the-medicity-gurugram", "orthopedics", "ortho", "chairman", 0,
        ["MBBS, MS (Orthopaedics)", "MCh (Orthopaedics)", "FRCS (Orthopaedic Surgery)", "FIMSA"], ["knee", "joint", "arthroscopy", "hip"]),

    # ---------------------------------------------------------- Fortis Memorial Research Institute, Gurugram
    # fortishealthcare.com/doctors/dr-col-manjinder-sandhu-11484
    doc("manjinder-sandhu", "Dr. (Col) Manjinder Sandhu", "fortis-memorial-research-institute-gurugram", "cardiology", "icard", "pd", 35,
        ["MBBS, MD (Medicine)", "DNB, DM (Cardiology)"], ["pci"]),
    # fortishealthcare.com/doctors/dr-prof-amit-javed-11615
    doc("amit-javed", "Prof. Dr. Amit Javed", "fortis-memorial-research-institute-gurugram", "general-surgery", "gisurg", "pd", 0,
        ["MBBS", "MS — PGI, Chandigarh", "MCh — AIIMS, New Delhi", "FACS (USA)"], ["gi_onc", "lap", "bariatric", "robotic_onc"]),
    # fortishealthcare.com/doctors/dr-anil-mandhani-4722
    doc("anil-mandhani", "Dr. Anil Mandhani", "fortis-memorial-research-institute-gurugram", "urology", "uro", "chairman", 35,
        ["MBBS, MS (Surgery)", "MCh (Urology), DNB (Urology)", "Fellowship in robotic surgery"], ["uro_onc", "robotic_uro", "kidney_tx"]),

    # ---------------------------------------------------------- Max Super Speciality Hospital, Saket
    # maxhealthcare.in/doctor/prof-dr-subhash-gupta
    doc("subhash-gupta", "Prof. Dr. Subhash Gupta", "max-super-speciality-hospital-saket", "transplantation", "ltx", "chairman", 37,
        ["All India Institute of Medical Sciences, New Delhi"], ["liver_tx", "hpb"]),
    # maxhealthcare.in/doctor/dr-balbir-singh
    doc("balbir-singh", "Dr. Balbir Singh", "max-super-speciality-hospital-saket", "cardiology", "ep", "chairman", 35,
        ["MBBS — Maulana Azad Medical College, Delhi, 1983", "MD (Internal Medicine) — Maulana Azad Medical College, 1987",
         "DM (Cardiology) — G. B. Pant Hospital, New Delhi, 1992", "FACC, 2005"], ["pci", "ep", "devices"]),
    # maxhealthcare.in/doctor/dr-svs-deo
    doc("svs-deo", "Prof. Dr. S. V. S. Deo", "max-super-speciality-hospital-saket", "oncology", "sonc", "chairman", 35,
        ["Fellowship — American College of Surgeons (FACS), USA, 2003",
         "Honorary Fellowship — Royal College of Surgeons of Edinburgh, 2024"], ["surg_onc"]),

    # ---------------------------------------------------------- Artemis Hospital, Gurugram (profiles list cardiology heads)
    # artemishospitals.com/doctor/profile/dr-d-k-jhamb
    doc("d-k-jhamb", "Dr. D. K. Jhamb", "artemis-hospital-gurugram", "cardiology", "icard", "unit_chief", 30,
        ["MBBS — Maulana Azad Medical College, Delhi University", "MD — Delhi University", "DM (Cardiology) — AIIMS, New Delhi"],
        ["pci", "tavi", "devices", "ep"], "English, Hindi"),
    # artemishospitals.com/doctor/profile/amit-kumar-chaurasia
    doc("amit-kumar-chaurasia", "Dr. Amit Kumar Chaurasia", "artemis-hospital-gurugram", "cardiology", "icard", "cath_chief", 18,
        ["MBBS — JIPMER, Puducherry", "MD (Internal Medicine) — AIIMS, New Delhi", "DM (Cardiology) — SCTIMST, Trivandrum",
         "Fellowship in complex coronary & structural heart disease — GOKI, Budapest"],
        ["tavi", "mitral", "laa", "pci"], "English, Hindi"),
    # artemishospitals.com/doctor/profile/kuldeep-arora
    doc("kuldeep-arora", "Dr. Kuldeep Arora", "artemis-hospital-gurugram", "cardiology", "icard", "cath_chief", 16,
        ["MBBS — Government Medical College, Jabalpur, 1999", "MD (General Medicine) — Gandhi Medical College, Bhopal, 2002",
         "DM (Cardiology) — Sri Jayadeva Institute of Cardiovascular Sciences and Research, Bengaluru, 2007"],
        ["pci", "devices", "device_closure"], "English, Hindi"),

    # ---------------------------------------------------------- Kokilaben Dhirubhai Ambani Hospital, Mumbai
    # kokilabenhospital.com/professionals/abhayakumar.html
    doc("abhaya-kumar", "Dr. Abhaya Kumar", "kokilaben-dhirubhai-ambani-hospital-mumbai", "neurosurgery", "neuro", "head", 20,
        ["MBBS — Bangalore University, 1991", "MS (General Surgery) — University of Goa", "DNB (General Surgery)",
         "FRCS — Royal College of Surgeons of Edinburgh", "FRCS (Neurosurgery) — Intercollegiate Specialty Board, UK"],
        ["brain_tumour", "mis_spine", "trigeminal", "radiosurgery"], "Hindi, English, Marathi, Kannada, Tamil, Konkani"),
    # kokilabenhospital.com/professionals/abhijitpawar.html
    doc("abhijit-pawar", "Dr. Abhijit Pawar", "kokilaben-dhirubhai-ambani-hospital-mumbai", "spine-surgery", "spine", "cons", 15,
        ["MS (Ortho)", "MRCS (UK)", "Spine & scoliosis fellowship — Hospital for Special Surgery, New York, 2011–12"],
        ["mis_spine", "scoliosis", "endo_spine"], "English, Hindi, Marathi"),
    # kokilabenhospital.com/professionals/akashshah.html
    doc("akash-shah", "Dr. Akash Shah", "kokilaben-dhirubhai-ambani-hospital-mumbai", "urology", "uro", "cons", 9,
        ["MBBS — Grant Government Medical College & JJ Hospital, Mumbai", "MS, MCh — B. J. Medical College, Ahmedabad",
         "DrNB (Genitourinary Surgery)", "Fellowship in robotics & uro-oncology"],
        ["uro_onc", "robotic_uro"], "English, Hindi, Marathi, Gujarati"),

    # ---------------------------------------------------------- Narayana Health City, Bengaluru
    # narayanahealth.org/c/bangalore/cardiac-surgery-adult/dr-devi-prasad-shetty
    doc("devi-prasad-shetty", "Dr. Devi Prasad Shetty", "narayana-health-city-bengaluru", "cardiology", "csurg", "founder", 0,
        ["MBBS — Kasturba Medical College, Mangalore, 1979", "MS (General Surgery) — Kasturba Medical College, Mangalore, 1982",
         "FRCS (England)"], ["pcs", "cabg"]),
    # narayanahealth.org/c/bangalore/haematology-adult-haemato-oncology-and-bmt/dr-sharat-damodar
    doc("sharat-damodar", "Dr. Sharat Damodar", "narayana-health-city-bengaluru", "hematology", "hemonc", "director", 0,
        ["MBBS", "DNB (General Medicine), MD (General Medicine)", "DM (Clinical Haematology)"], ["bmt", "cart", "leukaemia"]),
    # narayanahealth.org/c/bangalore/neurosurgery/dr-thimappa-hegde
    doc("thimappa-hegde", "Dr. Thimappa Hegde", "narayana-health-city-bengaluru", "neurosurgery", "neuro", "director", 0,
        ["MBBS", "MCh (Neurosurgery) — NIMHANS residency, Bengaluru"], ["neuro_onc", "brain_tumour"]),

    # ---------------------------------------------------------- Manipal Hospital, Old Airport Road, Bengaluru
    # manipalhospitals.com/oldairportroad/doctors/dr-sunil-g-kini-consultant-orthopedic-arthroscopic-and-joint-replacement-surgery/
    doc("sunil-g-kini", "Dr. Sunil G. Kini", "manipal-hospital-old-airport-road-bengaluru", "orthopedics", "ortho", "head", 22,
        ["MBBS, MS, DNB", "MRCS (Glasgow & Edinburgh)", "MCh, MNAMS", "Dip. SICOT (Belgium)"], ["joint", "robotic_joint", "arthroscopy"]),
    # manipalhospitals.com/oldairportroad/doctors/dr-bopanna-k-m-hod-and-consultant-neurosurgery/
    doc("bopanna-k-m", "Dr. Bopanna K. M.", "manipal-hospital-old-airport-road-bengaluru", "neurosurgery", "neuro", "head", 0,
        ["MBBS — Kasturba Medical College, Mangalore", "DNB (Neurosurgery) — Manipal Hospital, Bengaluru",
         "Fellowship in paediatric neurosurgery — Toronto, Canada", "EMBA"], ["ped_neuro"]),
    # manipalhospitals.com/oldairportroad/doctors/dr-p-padmakumar-consultant-interventional-cardiology/
    doc("p-padmakumar", "Dr. P. Padmakumar", "manipal-hospital-old-airport-road-bengaluru", "cardiology", "icard", "cons", 30,
        ["MBBS — Stanley Medical College, Madras", "MD (General Medicine) — Madras Medical College",
         "DM (Cardiology) — Christian Medical College, Vellore"], ["pci"]),

    # ---------------------------------------------------------- Christian Medical College, Vellore
    # cmch-vellore.edu/dr-anil-thomas-oommen/ (department page lists him as Head, Orthopaedics)
    doc("anil-thomas-oommen", "Dr. Anil Thomas Oommen", "christian-medical-college-vellore", "orthopedics", "ortho", "head", 0,
        ["MBBS, MS (Ortho), DNB (Ortho), MNAMS"], ["joint", "hip"]),
    # cmch-vellore.edu/dr-madhu-andrew-philip/
    doc("madhu-andrew-philip", "Dr. Madhu Andrew Philip", "christian-medical-college-vellore", "cardiology", "csurg", "sr_prof", 0,
        [], ["valve"]),
    # cmch-vellore.edu/dr-oommen-k-george/
    doc("oommen-k-george", "Dr. Oommen K. George", "christian-medical-college-vellore", "cardiology", "card", "sr_prof", 0,
        [], ["pci"]),

    # ---------------------------------------------------------- Tata Memorial Hospital, Mumbai (tmc.gov.in/About, /TMH/About)
    doc("sudeep-gupta", "Dr. Sudeep Gupta", "tata-memorial-hospital-mumbai", "oncology", "onc", "tmc_dir", 0, [], []),
    doc("c-s-pramesh", "Dr. C. S. Pramesh", "tata-memorial-hospital-mumbai", "oncology", "onc", "tmh_dir", 0, [], []),

    # ---------------------------------------------------------- Sir Ganga Ram Hospital, New Delhi
    # sgrh.com/doctor-details/cardiac_surgery/ganesh-shivnani
    doc("ganesh-shivnani", "Dr. Ganesh Shivnani", "sir-ganga-ram-hospital-new-delhi", "cardiology", "csurg", "chairman", 30,
        ["MBBS — SMS Medical College, Jaipur, 1984", "MS (General Surgery) — SMS Medical College, Jaipur, 1988",
         "MCh (Cardiac Surgery) — Christian Medical College, Vellore, 1994"],
        ["cabg", "valve", "mics"], "Hindi, English, Rajasthani, Punjabi"),
    # sgrh.com/doctor-details/orthopaedics/manish-dhawan
    doc("manish-dhawan", "Dr. Manish Dhawan", "sir-ganga-ram-hospital-new-delhi", "orthopedics", "ortho", "sr_cons", 0,
        ["MBBS — Kasturba Medical College, Mangalore", "DNB (Orthopaedics) — Sir Ganga Ram Hospital", "MNAMS"],
        ["trauma", "deformity"]),
    # sgrh.com/doctor-details/neurosurgery/satnam-singh-chhabra
    doc("satnam-singh-chhabra", "Dr. Satnam Singh Chhabra", "sir-ganga-ram-hospital-new-delhi", "neurosurgery", "neuro", "chairman", 0,
        ["MS, MCh"], ["endo_spine", "endo_brain"]),

    # ---------------------------------------------------------- BLK-Max Super Speciality Hospital, New Delhi
    # blkmaxhospital.com/doctor/ts-kler
    doc("t-s-kler", "Dr. T. S. Kler", "blk-max-super-speciality-hospital-new-delhi", "cardiology", "ep", "chairman", 37,
        ["MBBS, MD (Medicine), DM (Cardiology)", "MRCP (UK), FRCP (UK)", "FACC (USA)"], ["ep", "pci", "devices"]),
    # blkmaxhospital.com/doctor/rajesh-kumar-jain
    doc("rajesh-kumar-jain", "Dr. Rajesh Kumar Jain", "blk-max-super-speciality-hospital-new-delhi", "oncology", "sonc", "pd", 0,
        ["MBBS", "MS (General Surgery)", "DNB (Surgical Oncology)"], ["robotic_onc", "hn_onc", "breast_onc"]),
    # blkmaxhospital.com/doctor/puneet-girdhar
    doc("puneet-girdhar", "Dr. Puneet Girdhar", "blk-max-super-speciality-hospital-new-delhi", "spine-surgery", "spine", "chairman", 18,
        ["MBBS, MS, MCh (Ortho)", "Spine fellowship — University Hospital of Wales, Cardiff, UK"], ["mis_spine"]),

    # ---------------------------------------------------------- Fortis Escorts Heart Institute, New Delhi
    # fortishealthcare.com/doctors/dr-ashok-seth-3761
    doc("ashok-seth", "Dr. Ashok Seth", "fortis-escorts-heart-institute-new-delhi", "cardiology", "icard", "chairman", 40,
        ["FRCP (London, Edinburgh, Ireland)", "FACC, FESC, MSCAI, FAPSIC, FIMSA, FCSI"], ["pci", "tavi"]),
    # fortishealthcare.com/doctors/dr-anil-saxena-27
    doc("anil-saxena", "Dr. Anil Saxena", "fortis-escorts-heart-institute-new-delhi", "cardiology", "ep", "chairman", 35,
        ["MBBS, MD, DM"], ["ep", "devices"]),
    # fortishealthcare.com/doctors/dr-krishna-subramony-iyer-1904
    doc("krishna-subramony-iyer", "Dr. Krishna Subramony Iyer", "fortis-escorts-heart-institute-new-delhi", "pediatrics", "pcsurg", "chairman", 40,
        ["MBBS, MS", "MCh — AIIMS, New Delhi"], ["pcs"]),

    # ---------------------------------------------------------- Apollo Health City, Jubilee Hills, Hyderabad
    # apollohospitals.com/doctors/cardiologist/hyderabad/dr-pratap-chandra-rath
    doc("pratap-chandra-rath", "Dr. Pratap Chandra Rath", "apollo-health-city-jubilee-hills-hyderabad", "cardiology", "icard", "specialist", 35,
        ["MBBS, MD, DM (Cardiology)", "FICC, FACC"], ["pci"], "English, Hindi, Telugu, Oriya"),
    # apollohospitals.com/doctors/orthopedician/hyderabad/dr-jairamchander-pingle
    doc("jairam-chandra-pingle", "Dr. Jairam Chandra Pingle", "apollo-health-city-jubilee-hills-hyderabad", "orthopedics", "ortho", "specialist", 50,
        ["MBBS, MS (Ortho), FRCS"], [], "English, Hindi, Telugu, Arabic, Tamil"),
    # apollohospitals.com/doctors/liver-transplant-surgeon/hyderabad/dr-ravichand-siddachari
    doc("ravichand-siddachari", "Dr. Ravichand Siddachari", "apollo-health-city-jubilee-hills-hyderabad", "transplantation", "ltx", "specialist", 26,
        ["MBBS — Minsk, Belarus", "MS — Tata Memorial Hospital, Mumbai", "DNB (General Surgery)",
         "MCh — University College Dublin, Ireland", "MRCSEd (Edinburgh)", "FRCS (HPB, Upper GI), Intercollegiate Board, UK"],
        ["liver_tx", "hpb"], "English, Hindi, Telugu"),

    # ---------------------------------------------------------- AIG Hospitals, Gachibowli, Hyderabad
    # aighospitals.com/doctors/medical-gastroenterology/gachibowli/dr-duvvur-nageshwar-reddy
    doc("d-nageshwar-reddy", "Dr. D. Nageshwar Reddy", "aig-hospitals-gachibowli-hyderabad", "gastroenterology", "gastro", "chairman", 0,
        ["Graduate — Kurnool Medical College", "MD (Internal Medicine) — Madras Medical College", "DM (Gastroenterology) — PGIMER, Chandigarh"],
        ["endoscopy"], "English, Telugu, Hindi"),
    # aighospitals.com/doctors/surgical-gastroenterology/gachibowli/dr-g-v-rao
    doc("g-v-rao", "Dr. G. V. Rao", "aig-hospitals-gachibowli-hyderabad", "general-surgery", "gisurg", "head", 0,
        ["MS — Bangalore Medical College", "GI surgery — Madras Medical College", "MAMS, FRCS",
         "Laparoscopy & GI surgery training — Prince of Wales Hospital (Hong Kong), St Mark's Hospital and King's College (London)"],
        ["hpb", "lap", "oesophageal"]),
    # aighospitals.com/doctors/liver-transplant-heptobiliary-suregry/gachibowli/dr-balachandran-palat
    doc("balachandran-palat", "Dr. Balachandran Palat", "aig-hospitals-gachibowli-hyderabad", "transplantation", "ltx", "director", 0,
        ["MBBS", "MCh (GI Surgery) — SGPGIMS, Lucknow", "PDCC (Vascular Surgery) — Sree Chitra Tirunal, Trivandrum",
         "Liver transplant fellowship — Samsung Hospital, Seoul; Sir Ganga Ram Hospital, Delhi"], ["liver_tx", "hpb"]),

    # ---------------------------------------------------------- P. D. Hinduja Hospital, Mahim, Mumbai (centre listing pages)
    # hindujahospital.com/doctors/deepak-naphade/
    doc("deepak-naphade", "Dr. Deepak Naphade", "pd-hinduja-hospital-mumbai", "cardiology", "csurg", "section_head", 34,
        ["MBBS, MS, MCh, FIACS", "Fellowship in heart surgery — New Zealand and Australia"], ["cabg", "valve"]),
    # hindujahospital.com/doctors/sanjay-agarwala/
    doc("sanjay-agarwala", "Dr. Sanjay Agarwala", "pd-hinduja-hospital-mumbai", "orthopedics", "ortho", "section_head", 0,
        ["MBBS, MCPS, D.Ortho", "MS (Orth)", "MCh (Orth) (England)"], []),
    # hindujahospital.com/doctors/c-k-ponde/
    doc("c-k-ponde", "Dr. C. K. Ponde", "pd-hinduja-hospital-mumbai", "cardiology", "card", "section_head", 0,
        ["MD (General Medicine)", "DM (Cardiology), DNB (Cardiology)", "FACC (USA), FSCAI (USA), FCSI, FISE, FICC, FIAE"], ["pci"]),

    # ---------------------------------------------------------- Lilavati Hospital, Bandra, Mumbai
    # lilavatihospital.com/find-a-doctor/dr-vibha-varma
    doc("vibha-varma", "Dr. Vibha Varma", "lilavati-hospital-mumbai", "transplantation", "ltx", "specialist", 25,
        ["MBBS, MS (General Surgery), DNB (General Surgery)", "DNB (Surgical Gastroenterology), MRCSEd (UK)",
         "Fellowship in multi-organ transplant (liver, small bowel, pancreas)"],
        ["liver_tx", "ped_liver_tx", "hpb"]),
    # lilavatihospital.com/find-a-doctor/dr-atul-goel
    doc("atul-goel", "Dr. Atul Goel", "lilavati-hospital-mumbai", "neurosurgery", "neuro", "specialist", 0,
        ["MCh (Neurosurgery) — Bombay University, 1987"], ["skull_base"]),
    # lilavatihospital.com/find-a-doctor/dr-vijay-bang
    doc("vijay-bang", "Dr. Vijay Bang", "lilavati-hospital-mumbai", "cardiology", "icard", "specialist", 32,
        ["MD, DM", "FCSI, FESC, FSCAI, FACC (USA)"], ["pci", "devices", "device_closure"]),

    # ---------------------------------------------------------- MGM Healthcare, Chennai
    # mgmhealthcare.in/all_doctor/dr-k-r-balakrishnan/
    doc("k-r-balakrishnan", "Dr. K. R. Balakrishnan", "mgm-healthcare-chennai", "transplantation", "htx", "chairman", 0,
        ["MBBS — JIPMER, Puducherry, 1976", "MS (General Surgery) — AIIMS, New Delhi, 1980",
         "MCh (Cardiothoracic Surgery) — KEM Hospital, Mumbai, 1982"],
        ["heart_tx", "lung_tx", "vad", "pcs"]),
    # mgmhealthcare.in/all_doctor/dr-thiagarajan-srinivasan/
    doc("thiagarajan-srinivasan", "Dr. Thiagarajan Srinivasan", "mgm-healthcare-chennai", "transplantation", "ltx", "director", 15,
        ["MBBS — Thanjavur Medical College, 2001", "MS (General Surgery) — PGIMER, Chandigarh, 2006",
         "DNB (Surgical Gastroenterology & Liver Transplantation) — Sir Ganga Ram Hospital",
         "Senior liver transplant fellowship — Medanta, 2013"],
        ["liver_tx", "ped_liver_tx", "hpb"]),
    # mgmhealthcare.in/all_doctor/dr-govindaraj-ab/
    doc("govindaraj-ab", "Dr. Govindaraj A. B.", "mgm-healthcare-chennai", "orthopedics", "ortho", "director", 35,
        ["MBBS — University of Madras, 1981", "FRCS — Royal College of Physicians & Surgeons, Glasgow, 1985"], ["knee", "joint"]),

    # ---------------------------------------------------------- Amrita Hospital, Kochi
    # amritahospitals.org/kochi/doctor/praveen-varma
    doc("praveen-varma", "Dr. Praveen Varma", "amrita-hospital-kochi", "cardiology", "csurg", "prof_head", 0,
        ["MBBS, 1992", "MS (General Surgery), 1996", "MCh (CVTS)"], ["aorta", "valve", "heart_tx", "lung_tx"]),
    # amritahospitals.org/kochi/doctor/subramania-iyer
    doc("subramania-iyer", "Dr. Subramania Iyer", "amrita-hospital-kochi", "oncology", "hn", "chairman", 40,
        ["MS (Otorhinolaryngology)", "MCh (Plastic Surgery)", "FRCS"], ["hn_onc", "reconstruction", "robotic_onc"]),
    # amritahospitals.org/kochi/doctor/jai-thilak
    doc("jai-thilak", "Dr. Jai Thilak", "amrita-hospital-kochi", "orthopedics", "ortho", "prof_head", 30,
        ["MBBS, D'Ortho, MS (Ortho)", "MCh Ortho (UK)", "FRCS (Glasgow)"], ["joint", "robotic_joint"]),
]
