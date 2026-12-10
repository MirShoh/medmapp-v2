"""Seven more leading Indian hospitals (with _regional_data: 20 in India). Same rules: unverified catalogue entries.

Facts come only from each hospital's official website, read on 2026-12-10 (address, accreditations, beds and
founding year only where the site states them). Every hospital stays "not verified" until MedMapp staff confirm it.
"""
from ._regional_data import PRIV, U, h

CITIES = {
    "hyderabad": ("india", ("Haydarobod", "Хайдарабад", "Hyderabad")),
    "kochi": ("india", ("Kochi", "Кочи", "Kochi")),
}

HOSPITALS = [
    # fortishealthcare.com/location/fortis-escorts-heart-institute-new-delhi: Okhla Road, 310 beds, NABH, cardiac sciences
    h("fortis-escorts-heart-institute-new-delhi", "Fortis Escorts Heart Institute, New Delhi", "delhi", PRIV, None,
      ["cardiology", "transplantation", "pediatrics"],
      ["cabg", "heart-valve-replacement", "cardiovascular-surgery", "pediatric-cardiac-surgery", "kidney-transplant", "liver-transplant"],
      ["NABH"],
      ("Okhla Road'dagi 310 o‘rinli shifoxona; 37 yildan ortiq kardiologiya markazi, yurak, jigar va buyrak transplantatsiyasi.",
       "Больница на Okhla Road на 310 коек; более 37 лет — центр кардиологии, трансплантация сердца, печени и почки.",
       "A 310-bed hospital on Okhla Road: a cardiac centre for over 37 years, with heart, liver and kidney transplants."),
      "https://www.fortishealthcare.com/location/fortis-escorts-heart-institute-new-delhi"),
    # apollohospitals.com/hospitals/apollo-health-city-jubilee-hills: Road No 72, Film Nagar, Jubilee Hills, Hyderabad 500033
    h("apollo-health-city-jubilee-hills-hyderabad", "Apollo Health City, Jubilee Hills, Hyderabad", "hyderabad", PRIV, None,
      ["cardiology", "oncology", "transplantation", "orthopedics", "neurosurgery", "gastroenterology"],
      ["liver-transplant", "kidney-transplant", "cabg", "joint-replacement", "advanced-cancer-treatment"], [],
      ("Haydarobodning Jubilee Hills tumanidagi Apollo guruhining yirik ko‘p tarmoqli shifoxonasi.",
       "Крупная многопрофильная больница группы Apollo в районе Jubilee Hills, Хайдарабад.",
       "A large multi-specialty Apollo hospital in Jubilee Hills, Hyderabad."),
      "https://www.apollohospitals.com/hospitals/apollo-health-city-jubilee-hills"),
    # aighospitals.com/gachibowli: Mindspace Road, Gachibowli; JCI, NABH, NABL logos on the homepage
    h("aig-hospitals-gachibowli-hyderabad", "AIG Hospitals (Asian Institute of Gastroenterology), Gachibowli", "hyderabad", PRIV, None,
      ["gastroenterology", "transplantation", "oncology", "neurosurgery", "general-surgery"],
      ["liver-transplant", "kidney-transplant", "advanced-cancer-treatment", "robotic-surgery"], ["JCI", "NABH"],
      ("Gastroenterologiya va jigar transplantatsiyasi bo‘yicha tanilgan Haydarobod shifoxonasi (JCI, NABH).",
       "Больница в Хайдарабаде, известная гастроэнтерологией и трансплантацией печени (JCI, NABH).",
       "A Hyderabad hospital known for gastroenterology and liver transplantation (JCI, NABH)."),
      "https://www.aighospitals.com/"),
    # hindujahospital.com: SVS Rd, Mahim West, Mumbai 400016; NABH; centres for cancer, cardiac, neuro, orthopaedic care
    h("pd-hinduja-hospital-mumbai", "P. D. Hinduja Hospital and Medical Research Centre, Mahim", "mumbai", PRIV, None,
      ["oncology", "cardiology", "neurosurgery", "orthopedics"],
      ["cabg", "heart-valve-replacement", "joint-replacement", "advanced-cancer-treatment", "brain-surgery"], ["NABH"],
      ("Mumbaydagi (Mahim) ko‘p tarmoqli shifoxona: saraton, yurak, nevrologiya va ortopediya markazlari.",
       "Многопрофильная больница в Мумбаи (Махим): центры онкологии, кардиологии, неврологии и ортопедии.",
       "A multi-specialty hospital in Mahim, Mumbai, with centres for cancer, cardiac, neuro and orthopaedic care."),
      "https://www.hindujahospital.com/"),
    # lilavatihospital.com: A-791 Bandra Reclamation, Bandra (W), Mumbai 400050; JCI, NABH
    h("lilavati-hospital-mumbai", "Lilavati Hospital and Research Centre, Bandra", "mumbai", PRIV, None,
      ["transplantation", "cardiology", "neurosurgery", "orthopedics", "oncology", "gastroenterology"],
      ["liver-transplant", "cabg", "brain-surgery", "joint-replacement", "advanced-cancer-treatment"], ["JCI", "NABH"],
      ("Mumbay, Bandra'dagi ko‘p tarmoqli shifoxona (JCI, NABH): jigar transplantatsiyasi, kardiologiya, neyroxirurgiya.",
       "Многопрофильная больница в Бандре, Мумбаи (JCI, NABH): трансплантация печени, кардиология, нейрохирургия.",
       "A multi-specialty hospital in Bandra, Mumbai (JCI, NABH): liver transplant, cardiology and neurosurgery."),
      "https://www.lilavatihospital.com/"),
    # mgmhealthcare.in: Nelson Manickam Road, Aminjikarai, Chennai 600029; 400 beds; JCI, NABH
    h("mgm-healthcare-chennai", "MGM Healthcare, Chennai", "chennai", PRIV, None,
      ["cardiology", "transplantation", "gastroenterology", "orthopedics", "neurosurgery", "oncology"],
      ["cardiovascular-surgery", "liver-transplant", "kidney-transplant", "joint-replacement", "advanced-cancer-treatment"],
      ["JCI", "NABH"],
      ("Chennaydagi 400 o‘rinli kvaternar darajali shifoxona; yurak va o‘pka transplantatsiyasi instituti (JCI, NABH).",
       "Больница четвертичного уровня на 400 коек в Ченнаи; институт трансплантации сердца и лёгких (JCI, NABH).",
       "A 400-bed quaternary-care hospital in Chennai with an institute of heart and lung transplantation (JCI, NABH)."),
      "https://www.mgmhealthcare.in/"),
    # amritahospitals.org/kochi: Ponekkara, AIMS P.O., Kochi 682041; opened 1998; first university teaching hospital with NABH
    h("amrita-hospital-kochi", "Amrita Hospital, Kochi", "kochi", U, 1998,
      ["cardiology", "oncology", "transplantation", "orthopedics", "neurosurgery", "gastroenterology"],
      ["cardiovascular-surgery", "heart-valve-replacement", "liver-transplant", "kidney-transplant", "joint-replacement"],
      ["NABH"],
      ("Kochidagi universitet o‘quv shifoxonasi (1998); NABH akkreditatsiyasini olgan Hindistondagi ilk o‘quv shifoxonasi.",
       "Университетская больница в Кочи (1998); первая учебная больница Индии с аккредитацией NABH.",
       "A university teaching hospital in Kochi (1998), the first teaching hospital in India accredited by NABH."),
      "https://www.amritahospitals.org/kochi"),
]
