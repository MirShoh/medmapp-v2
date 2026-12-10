"""Import the rest of MedMapp's partner network and the doctors of the Indian catalogue hospitals.

- China: Shanghai General Hospital (MediConnex) and ChinaMed Waypoint's six partner hospitals, with their doctors,
  plus 18 more MediConnex doctors at hospitals created by `import_partners`.
- India: senior doctors of the 20 hospitals created by `import_regional`.
- The "official partners" page (/p/official-partners): MediConnex, ChinaMed Waypoint and Dr.Galen.

Idempotent (matched by slug). Run after `import_partners` and `import_regional`:

    python manage.py import_network
"""
import re
from datetime import date

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Accreditation, Treatment, TreatmentPrice
from clinics.models import Hospital
from cms.models import Page
from core.models import City, Country, Specialty
from doctors.models import Doctor

from . import _doctor_data_india as IN
from . import _partner_data_china as CN

LANGS = ("uz", "ru", "en")
TITLE = re.compile(r"^(?:(?:Prof\.|Dr\.|\(Col\))\s*)+")


def tr(obj, field, values, only_empty=False):
    """Set field_uz/_ru/_en from a (uz, ru, en) tuple; the base field mirrors Uzbek (default language)."""
    for lang, v in zip(LANGS, values, strict=False):
        if only_empty and getattr(obj, f"{field}_{lang}", ""):
            continue
        setattr(obj, f"{field}_{lang}", v)
    if not only_empty or not getattr(obj, field, ""):
        setattr(obj, field, values[0])


def lines(values):
    return tuple("\n".join(v) for v in values)


def clean_name(name):
    """Catalogue names carry no titles ("Dr.", "Prof.", "(Col)"), like the other partner doctors."""
    return TITLE.sub("", name).strip()


def auto_bio(name, hospital, position, years):
    uz = f"{name} — {hospital.name_uz}: {position[0]}."
    ru = f"{name} — {hospital.name_ru}: {position[1]}."
    en = f"{name}: {position[2]}, {hospital.name_en}."
    if years:
        uz += f" Tajribasi {years} yildan ortiq."
        ru += f" Опыт работы — более {years} лет."
        en += f" More than {years} years of experience."
    return uz, ru, en


class Command(BaseCommand):
    help = "Import ChinaMed Waypoint / extra MediConnex hospitals and doctors, Indian doctors and the partners page."

    @transaction.atomic
    def handle(self, *args, **opts):
        countries = {c.slug: c for c in Country.objects.filter(slug__in={"china", "india"})}
        if len(countries) < 2:
            raise SystemExit("Run `python manage.py seed_reference` first (china/india missing).")

        cities = {}
        for key, (country_slug, names) in CN.CITIES.items():
            country = countries[country_slug]
            city = (City.objects.filter(country=country, name_en=names[2]).first()
                    or City.objects.filter(country=country, name__in=names).first() or City(country=country))
            tr(city, "name", names)
            city.save()
            cities[key] = city

        specialties = {s.slug: s for s in Specialty.objects.all()}
        treatments = {t.slug: t for t in Treatment.objects.all()}
        accreditations = {a.code: a for a in Accreditation.objects.all()}

        new_hospitals = 0
        for h in CN.HOSPITALS:
            obj = Hospital.objects.filter(slug=h["slug"]).first()
            if obj is None:
                obj, new_hospitals = Hospital(slug=h["slug"], is_verified=True), new_hospitals + 1
            tr(obj, "name", (h["name"],) * 3)
            tr(obj, "short_description", h["short"])
            tr(obj, "description", h["desc"])
            tr(obj, "meta_description", h["short"])
            tr(obj, "facilities", lines(h["facilities"]))
            obj.city = cities[h["city"]]
            if h["founded"]:
                obj.founded_year = h["founded"]
            if h["beds"]:
                obj.bed_count = h["beds"]
            obj.hospital_type = h["type"]
            if h.get("website") and not obj.website:
                obj.website = h["website"]
            obj.is_active = True
            obj.is_popular = True
            obj.save()
            obj.specialties.set([specialties[s] for s in h["specialties"] if s in specialties])
            obj.treatments.set([treatments[t] for t in h["treatments"] if t in treatments])
            obj.accreditations.set([accreditations[a] for a in h["accreditations"] if a in accreditations])

        doctors = [(d, CN.DEPT, CN.E) for d in CN.DOCTORS] + [(d, IN.DEPT, IN.EXP) for d in IN.DOCTORS]
        wanted = {d["hospital"] for d, _, _ in doctors}
        hospitals = {h.slug: h for h in Hospital.objects.filter(slug__in=wanted)}
        missing = wanted - set(hospitals)
        if missing:
            raise SystemExit("Run `import_partners` and `import_regional` first (missing hospitals: "
                             + ", ".join(sorted(missing)) + ")")

        new_doctors = 0
        for x, dept, exp in doctors:
            hospital = hospitals[x["hospital"]]
            name = clean_name(x["name"])
            d = Doctor.objects.filter(slug=x["slug"]).first()
            if d is None:
                d, new_doctors = Doctor(slug=x["slug"]), new_doctors + 1
            tr(d, "full_name", (name,) * 3)
            tr(d, "specialty_title", dept[x["dept"]])
            tr(d, "position", x["position"])
            tr(d, "expertise", tuple("\n".join(exp[k][i] for k in x["expertise"]) for i in range(3)))
            bio = x.get("bio")
            base = auto_bio(name, hospital, x["position"], x["years"])
            bio = tuple(f"{a} {b}" for a, b in zip(base, bio, strict=True)) if bio else base
            tr(d, "biography", bio)
            tr(d, "meta_description", bio)
            tr(d, "education", ("\n".join(x["education"]),) * 3)
            if x["languages"] and not d.languages:
                d.languages = x["languages"]
            d.specialty = specialties.get(x["specialty"]) if x["specialty"] else None
            d.experience_years = x["years"]
            d.is_active = True
            d.is_popular = x["years"] >= 30
            d.save()
            d.hospitals.set([hospital])

        china = countries["china"]
        source = f"{CN.CHINAMED_SOURCE} — indicative band, not a quotation"
        for t_slug, lo, hi in CN.PRICES:
            if t_slug in treatments:
                TreatmentPrice.objects.update_or_create(
                    treatment=treatments[t_slug], country=china, hospital=None, source=source,
                    defaults={"price_from": lo, "price_to": hi, "currency": "USD",
                              "updated_on": date.fromisoformat(CN.CHINAMED_DATE)})

        p = CN.PARTNERS_PAGE
        page = Page.objects.filter(slug=p["slug"]).first() or Page(slug=p["slug"], kind="page")
        tr(page, "title", p["title"])
        tr(page, "subtitle", p["subtitle"])
        tr(page, "body", p["body"])
        tr(page, "meta_description", p["subtitle"])
        page.source_note = p["source_note"]
        page.is_published = True
        page.save()

        self.stdout.write(self.style.SUCCESS(
            f"Network imported: {len(CN.HOSPITALS)} hospitals ({new_hospitals} new), "
            f"{len(CN.DOCTORS)} China + {len(IN.DOCTORS)} India doctors ({new_doctors} new), partners page /p/{p['slug']}"))
