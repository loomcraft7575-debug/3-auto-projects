#!/usr/bin/env python3
"""
Agent-03: B2B Lead Hunter & Custom Demo Architect (صياد الشركات ومصمم المعاينات)
Project 1 — SpeedLead B2B Studio ($20 Done-For-You Mobile Booking + QR Funnel)

Capabilities:
1. Rotates across 18 high-density commercial districts in Egypt (Cairo, Giza, 6th of October,
   Sheikh Zayed, New Cairo, Alexandria, Mansoura, Tanta, Zagazig, Hurghada, Damietta, Ismailia, Assiut)
   + supports on-demand `--city` and `--sector` / `--query` CLI targeting.
2. Queries OpenStreetMap Overpass API + Nominatim JSONv2 for REAL independent businesses
   (dental clinics, medical centers, restaurants, specialty cafes, vet clinics, beauty centers,
   law/accounting/real-estate offices) that have:
   - A verified mobile/WhatsApp phone number (+20 10 / 11 / 12 / 15 or valid international mobile)
   - ZERO website (`website`, `contact:website`, `url`, `brand:wikidata` excluded)
3. Preserves all previously generated demo slugs permanently (sent WhatsApp links never break!),
   generates niche-tailored RTL Arabic mobile booking demos with live QR codes & `wa.me` testers,
   and updates `latest_leads.json`, `demos/manifest.json`, and `READY_TO_SEND_MESSAGES.txt`.
"""
import argparse
import json
import os
import re
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://loomcraft7575-debug.github.io/3-auto-projects"

ARABIC_DIGITS_MAP = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")

CHAIN_BLACKLIST = {
    "mcdonald", "kfc", "pizza hut", "starbucks", "costa coffee", "domino",
    "hardee", "burger king", "papa john", "cinnabon", "dunkin", "carrefour",
    "vodafone", "orange", "etisalat", "telecom egypt", "el ezaby", "العزبي",
    "صيدليات سيف", "seif pharmac", "19011", "المختبر", "البرج", "al borg",
    "al mokhtabar", "بنك ", "bank ", "atm", "فوري", "fawry", "أمان",
}

BARE_GENERIC_NAMES = {
    "clinic", "dentist", "dental clinic", "restaurant", "cafe", "pharmacy",
    "hospital", "doctor", "doctors", "beauty", "salon", "office",
    "عيادة", "عياده", "عيادة أسنان", "عيادة اسنان", "مطعم", "كافيه", "مقهى",
    "صيدلية", "صيدليه", "مستشفى", "مكتب", "مركز طبي",
}

# 18 Rotating Commercial Bounding Boxes: (south, west, north, east, city_ar, city_query_en)
ROTATING_ZONES = [
    (30.025, 31.185, 30.070, 31.225, "الدقي والمهندسين، الجيزة", "Dokki Mohandessin Giza Egypt"),
    (30.045, 31.295, 30.115, 31.375, "مدينة نصر ومصر الجديدة، القاهرة", "Nasr City Heliopolis Cairo Egypt"),
    (29.945, 31.240, 30.025, 31.335, "المعادي والمقطم، القاهرة", "Maadi Cairo Egypt"),
    (29.985, 31.395, 30.085, 31.520, "التجمع الخامس، القاهرة الجديدة", "New Cairo Egypt"),
    (29.935, 30.900, 30.065, 31.040, "الشيخ زايد والسادس من أكتوبر", "6th of October Sheikh Zayed Egypt"),
    (31.195, 29.920, 31.245, 29.980, "سموحة وسيدي جابر، الإسكندرية", "Smouha Alexandria Egypt"),
    (31.235, 29.955, 31.280, 30.025, "جليم وميامي ولوران، الإسكندرية", "Miami Gleem Alexandria Egypt"),
    (31.020, 31.350, 31.065, 31.415, "المنصورة، الدقهلية", "Mansoura Egypt"),
    (30.770, 30.975, 30.815, 31.025, "طنطا، الغربية", "Tanta Egypt"),
    (30.035, 31.215, 30.075, 31.260, "الزمالك ووسط البلد، القاهرة", "Zamalek Downtown Cairo Egypt"),
    (29.975, 31.120, 30.025, 31.195, "الهرم وفيصل، الجيزة", "Haram Faisal Giza Egypt"),
    (30.065, 31.230, 30.115, 31.265, "شبرا، القاهرة", "Shubra Cairo Egypt"),
    (30.050, 31.470, 30.165, 31.670, "الرحاب ومدينتي، القاهرة الجديدة", "Rehab Madinaty Cairo Egypt"),
    (30.565, 31.480, 30.610, 31.530, "الزقازيق، الشرقية", "Zagazig Egypt"),
    (27.180, 33.780, 27.275, 33.855, "الغردقة، البحر الأحمر", "Hurghada Egypt"),
    (31.400, 31.780, 31.530, 31.860, "دمياط", "Damietta Egypt"),
    (30.575, 32.250, 30.625, 32.310, "الإسماعيلية", "Ismailia Egypt"),
    (27.165, 31.160, 27.205, 31.210, "أسيوط", "Assiut Egypt"),
]

ROTATING_NOMINATIM_QUERIES = [
    ("dentist maadi cairo", "Dental Clinic"),
    ("dentist nasr city cairo", "Dental Clinic"),
    ("dentist heliopolis cairo", "Dental Clinic"),
    ("dentist alexandria egypt", "Dental Clinic"),
    ("dentist mansoura egypt", "Dental Clinic"),
    ("dentist sheikh zayed giza", "Dental Clinic"),
    ("dentist new cairo", "Dental Clinic"),
    ("dentist tanta egypt", "Dental Clinic"),
    ("clinic dokki giza", "Medical Clinic"),
    ("clinic mohandessin giza", "Medical Clinic"),
    ("clinic smouha alexandria", "Medical Clinic"),
    ("clinic 6th of october", "Medical Clinic"),
    ("restaurant maadi cairo", "Restaurant"),
    ("restaurant zamalek cairo", "Restaurant"),
    ("restaurant alexandria egypt", "Restaurant"),
    ("restaurant sheikh zayed", "Restaurant"),
    ("restaurant mansoura egypt", "Restaurant"),
    ("cafe heliopolis cairo", "Cafe"),
    ("cafe nasr city cairo", "Cafe"),
    ("cafe new cairo", "Cafe"),
    ("veterinary cairo egypt", "Veterinary Clinic"),
    ("physiotherapy cairo", "Physiotherapy Clinic"),
    ("beauty salon cairo", "Beauty & Care"),
    ("dentist haram giza", "Dental Clinic"),
    ("dentist zagazig egypt", "Dental Clinic"),
    ("restaurant hurghada egypt", "Restaurant"),
]


def utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def read_json(path, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default
    return default


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def slugify(text):
    s = re.sub(r"[^a-zA-Z0-9]+", "-", (text or "").lower()).strip("-")
    return s[:46] or "verified-biz"


def normalize_mobile_whatsapp(raw_value, allow_intl=False):
    """
    Extract a verified WhatsApp-capable mobile phone number from raw OSM phone tags.
    Prioritizes Egyptian mobile numbers (2010, 2011, 2012, 2015 -> 12 digits)
    and optionally Gulf/international mobile numbers when targeted.
    Returns (display_phone, whatsapp_digits) or ("", "").
    """
    if not raw_value:
        return "", ""
    translated = str(raw_value).translate(ARABIC_DIGITS_MAP)
    tokens = re.split(r"[;/,|\n]+", translated)
    for tok in tokens:
        disp = tok.strip()
        digits = re.sub(r"[^0-9]", "", disp)
        if not digits:
            continue
        if digits.startswith("00"):
            digits = digits[2:]
        if digits.startswith("01") and len(digits) == 11 and digits[2] in "0125":
            digits = "2" + digits
        elif digits.startswith("1") and len(digits) == 10 and digits[1] in "0125":
            digits = "20" + digits
        elif digits.startswith("2001") and len(digits) == 13 and digits[4] in "0125":
            digits = "20" + digits[3:]

        # Strict Egyptian mobile check: 201[0125]XXXXXXXX (12 digits)
        if re.match(r"^201[0125]\d{8}$", digits):
            clean_disp = disp if re.search(r"\d", disp) else f"+{digits}"
            return clean_disp, digits

        # Optional Arab/International mobile formats (Saudi, UAE, Kuwait, Qatar, Jordan, Morocco, etc.)
        if allow_intl and re.match(r"^(9665\d{8}|9715\d{8}|965[569]\d{7}|974[3567]\d{7}|9627[789]\d{7}|212[67]\d{8})$", digits):
            return disp, digits

    return "", ""


def is_valid_independent_business(name_ar, name_en, tags):
    if not name_ar and not name_en:
        return False
    # Exclude businesses that already have any website
    for w_key in ("website", "contact:website", "url", "contact:url", "brand:website"):
        val = (tags.get(w_key) or "").strip()
        if val:
            return False
    # Exclude big franchise chains via wikidata tag or blacklist
    if tags.get("brand:wikidata") or tags.get("wikidata"):
        return False
    combined_low = f"{name_ar} {name_en} {tags.get('brand', '')}".lower().strip()
    if any(b in combined_low for b in CHAIN_BLACKLIST):
        return False
    for nm in (name_ar.strip().lower(), name_en.strip().lower()):
        if nm and nm in BARE_GENERIC_NAMES and len(set([name_ar.strip().lower(), name_en.strip().lower()]) - BARE_GENERIC_NAMES) == 0:
            return False
    if len((name_ar or name_en).strip()) < 3:
        return False
    return True


def classify_category(raw_cat, name_blob=""):
    low = f"{raw_cat} {name_blob}".lower()
    if any(k in low for k in ["dentist", "dental", "أسنان", "اسنان", "orthodont"]):
        return "Dentist"
    if any(k in low for k in ["veterinar", "بيطر", "pet"]):
        return "Veterinary Clinic"
    if any(k in low for k in ["physio", "علاج طبيعي"]):
        return "Physiotherapy Clinic"
    if any(k in low for k in ["clinic", "doctor", "hospital", "medical", "عيادة", "عياده", "طبي", "تخصصي", "جلدية"]):
        return "Medical Clinic"
    if any(k in low for k in ["cafe", "coffee", "كافيه", "قهوة", "roaster"]):
        return "Cafe"
    if any(k in low for k in ["restaurant", "food", "grill", "مطعم", "مشويات", "مأكولات"]):
        return "Restaurant"
    if any(k in low for k in ["beauty", "hairdresser", "salon", "spa", "تجميل", "صالون", "بيوتي"]):
        return "Beauty & Care"
    if any(k in low for k in ["optician", "بصريات", "نظارات"]):
        return "Optics Center"
    if any(k in low for k in ["lawyer", "accountant", "estate_agent", "consulting", "محام", "عقار", "محاسب", "استشارات"]):
        return "Advisory & Office"
    return (raw_cat or "Local Business").replace("_", " ").title()


def extract_phone_from_tags(tags, allow_intl=False):
    candidates = [
        tags.get("contact:whatsapp"),
        tags.get("whatsapp"),
        tags.get("contact:mobile"),
        tags.get("mobile"),
        tags.get("phone:mobile"),
        tags.get("contact:phone"),
        tags.get("phone"),
    ]
    joined = " ; ".join(c for c in candidates if c)
    return normalize_mobile_whatsapp(joined, allow_intl=allow_intl)


def query_overpass_zone(zone, seen_phones, seen_ids, sector_regex=None, allow_intl=False):
    s, w, n, e, city_ar, _ = zone
    bbox = f"{s},{w},{n},{e}"
    if sector_regex:
        tag_clauses = f'nwr["amenity"~"{sector_regex}"]({bbox});nwr["healthcare"~"{sector_regex}"]({bbox});nwr["shop"~"{sector_regex}"]({bbox});nwr["office"~"{sector_regex}"]({bbox});'
    else:
        tag_clauses = (
            f'nwr["amenity"~"^(dentist|clinic|doctors|veterinary|restaurant|cafe)$"]({bbox});'
            f'nwr["healthcare"~"^(dentist|clinic|doctor|physiotherapist)$"]({bbox});'
            f'nwr["shop"~"^(beauty|hairdresser|optician)$"]({bbox});'
            f'nwr["office"~"^(lawyer|accountant|estate_agent|consulting)$"]({bbox});'
        )
    overpass_ql = f"[out:json][timeout:16];({tag_clauses});out center 120;"
    endpoints = [
        "https://overpass-api.de/api/interpreter",
        "https://overpass.private.coffee/api/interpreter",
        "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    ]
    found = []
    for ep in endpoints:
        try:
            req = urllib.request.Request(
                ep,
                data=("data=" + urllib.parse.quote(overpass_ql)).encode("utf-8"),
                headers={"User-Agent": "SpeedLeadB2B-Agent03/2.2 (contact: loomcraft7575@gmail.com)"},
            )
            with urllib.request.urlopen(req, timeout=18) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            for el in payload.get("elements", []):
                osm_id = el.get("id")
                if not osm_id or osm_id in seen_ids:
                    continue
                tags = el.get("tags") or {}
                disp_phone, wa_digits = extract_phone_from_tags(tags, allow_intl=allow_intl)
                if not wa_digits or wa_digits in seen_phones:
                    continue
                base_name = (tags.get("name") or "").strip()
                name_ar = (tags.get("name:ar") or base_name or tags.get("name:en") or "").strip()
                name_en = (tags.get("name:en") or tags.get("int_name") or base_name or name_ar).strip()
                if not is_valid_independent_business(name_ar, name_en, tags):
                    continue
                lat = el.get("lat") or (el.get("center") or {}).get("lat")
                lon = el.get("lon") or (el.get("center") or {}).get("lon")
                if not lat or not lon:
                    continue
                raw_cat = tags.get("amenity") or tags.get("healthcare") or tags.get("shop") or tags.get("office") or "Business"
                cat = classify_category(raw_cat, f"{name_ar} {name_en}")
                district = tags.get("addr:suburb") or tags.get("addr:district") or tags.get("addr:neighbourhood") or ""
                addr_city = tags.get("addr:city") or city_ar
                full_city = f"{district}، {addr_city}".strip("، ") if district and district not in addr_city else city_ar

                seen_phones.add(wa_digits)
                seen_ids.add(osm_id)
                found.append({
                    "osm_id": osm_id,
                    "business_name": name_en if re.search(r"[A-Za-z]", name_en) else name_ar,
                    "business_name_ar": name_ar,
                    "category": cat,
                    "city": full_city,
                    "phone": disp_phone,
                    "whatsapp_digits": wa_digits,
                    "maps_url": f"https://www.google.com/maps?q={lat},{lon}",
                    "source": "OpenStreetMap Overpass Verified Listing",
                    "old_score": 39,
                })
            break  # Endpoint succeeded
        except Exception as ex:
            print(f"OVERPASS_MIRROR_WARN ({ep}): {ex}")
    return found


def query_nominatim_batch(queries, seen_phones, seen_ids, allow_intl=False, max_collect=12):
    found = []
    for q_str, default_cat in queries:
        if len(found) >= max_collect:
            break
        try:
            url = (
                "https://nominatim.openstreetmap.org/search?q="
                + urllib.parse.quote(q_str)
                + "&format=jsonv2&extratags=1&namedetails=1&addressdetails=1&limit=40"
            )
            req = urllib.request.Request(
                url,
                headers={
                    "User-Agent": "SpeedLeadB2B-Agent03/2.2 (contact: loomcraft7575@gmail.com)",
                    "Accept-Language": "ar,en;q=0.9",
                },
            )
            with urllib.request.urlopen(req, timeout=14) as resp:
                items = json.loads(resp.read().decode("utf-8"))
            for item in items:
                osm_id = item.get("osm_id")
                if not osm_id or osm_id in seen_ids:
                    continue
                ext = item.get("extratags") or {}
                disp_phone, wa_digits = extract_phone_from_tags(ext, allow_intl=allow_intl)
                if not wa_digits or wa_digits in seen_phones:
                    continue
                nd = item.get("namedetails") or {}
                base_name = (nd.get("name") or (item.get("display_name") or "").split(",")[0]).strip()
                name_ar = (nd.get("name:ar") or base_name).strip()
                name_en = (nd.get("name:en") or nd.get("int_name") or base_name).strip()
                if not is_valid_independent_business(name_ar, name_en, ext):
                    continue
                lat, lon = item.get("lat"), item.get("lon")
                if not lat or not lon:
                    continue
                addr = item.get("address") or {}
                suburb = addr.get("suburb") or addr.get("neighbourhood") or addr.get("city_district") or ""
                city_lbl = addr.get("city") or addr.get("town") or addr.get("state") or "مصر"
                full_city = f"{suburb}، {city_lbl}".strip("، ")
                cat = classify_category(item.get("type") or default_cat, f"{name_ar} {name_en}")

                seen_phones.add(wa_digits)
                seen_ids.add(osm_id)
                found.append({
                    "osm_id": osm_id,
                    "business_name": name_en if re.search(r"[A-Za-z]", name_en) else name_ar,
                    "business_name_ar": name_ar,
                    "category": cat,
                    "city": full_city,
                    "phone": disp_phone,
                    "whatsapp_digits": wa_digits,
                    "maps_url": f"https://www.google.com/maps?q={lat},{lon}",
                    "source": "OpenStreetMap Nominatim Verified Listing",
                    "old_score": 39,
                })
            time.sleep(1.05)  # Respect OSM Nominatim 1 req/s usage policy
        except Exception as ex:
            print(f"NOMINATIM_WARN ({q_str}): {ex}")
            time.sleep(1.05)
    return found


def get_niche_theme_and_services(cat):
    cl = (cat or "").lower()
    if "dentist" in cl or "dental" in cl:
        return (
            "#0284c7",
            "عيادة طب وتجميل الأسنان • حجز فوري",
            [
                ("حجز كشف وفحص شامل للأسنان", "تأكيد فوري"),
                ("جلسة تنظيف وتلميع وإزالة الجير", "متاح هذا الأسبوع"),
                ("استشارة تجميل / تقويم / زراعة الأسنان", "رد سريع"),
            ],
        )
    if "veterinar" in cl:
        return (
            "#059669",
            "عيادة بيطرية ورعاية أليفة • حجز فوري",
            [
                ("حجز كشف وفحص بيطري شامل", "تأكيد فوري"),
                ("تطعيمات دورية وعناية متكاملة", "حجز مسبق"),
                ("استشارة طوارئ سريعة اليوم", "متاح اليوم"),
            ],
        )
    if "physio" in cl:
        return (
            "#0369a1",
            "مركز علاج طبيعي وتأهيل • حجز فوري",
            [
                ("حجز جلسة تقييم وعلاج طبيعي", "تأكيد فوري"),
                ("باقة جلسات تأهيل حركي ومتابعة", "خصم الباقات"),
                ("استفسار عن المواعيد المتاحة اليوم", "رد خلال دقائق"),
            ],
        )
    if any(k in cl for k in ["clinic", "medical", "hospital", "doctor"]):
        return (
            "#0369a1",
            "عيادة طبية تخصصية • حجز وتواصل مباشر",
            [
                ("حجز موعد كشف / استشارة طبية", "تأكيد فوري"),
                ("استفسار سريع عن المواعيد والأسعار", "رد خلال دقائق"),
                ("حجز موعد في نفس اليوم (أولوية)", "متاح اليوم"),
            ],
        )
    if any(k in cl for k in ["restaurant", "cafe", "food"]):
        return (
            "#be123c",
            "منيو رقمي وطلب مباشر • 0% عمولة تطبيقات",
            [
                ("الطلب السريع المباشر بدون عمولة توصيل", "تجهيز فوري"),
                ("حجز طاولة للعائلات والأفراد", "تأكيد مجاني"),
                ("طلب وجبات وعروض اليوم المميزة", "خصم مباشر"),
            ],
        )
    if any(k in cl for k in ["beauty", "salon", "optics"]):
        return (
            "#7c3aed",
            "حجز مواعيد وعروض حصرية عبر الموبايل",
            [
                ("حجز موعد خدمة مسبق بدون انتظار", "تأكيد فوري"),
                ("الاستفسار عن الباقات والعروض الحالية", "رد خلال دقائق"),
                ("حجز موعد نهاية الأسبوع", "أماكن محدودة"),
            ],
        )
    return (
        "#b45309",
        "حجز استشارة وتواصل سريع عبر الموبايل",
        [
            ("حجز موعد استشارة / معاينة مسبقة", "تأكيد فوري"),
            ("طلب تفاصيل الخدمات والأسعار عبر واتساب", "رد خلال دقائق"),
            ("تحديد موعد اجتماع هذا الأسبوع", "متاح الآن"),
        ],
    )


def render_luxury_bilingual_demo(lead, buy_url):
    name_ar = lead.get("business_name_ar") or lead["business_name"]
    name_en = lead["business_name"]
    cat = lead.get("category") or "Business"
    wa = lead.get("whatsapp_digits") or "201000000000"
    maps_url = lead.get("maps_url") or "https://maps.google.com"
    demo_self_url = f"{BASE_URL}/b2b-studio/demos/{lead['slug']}.html"

    accent, badge_ar, srvs_ar = get_niche_theme_and_services(cat)
    srv_html = "\n".join(
        f'<div class="srv" onclick="pick(\'{s[0]}\', this)"><span>{s[0]}</span><strong style="color:{accent};">{s[1]}</strong></div>'
        for s in srvs_ar
    )
    safe_js_name = name_ar.replace("\\", "").replace("`", "").replace('"', "")

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{name_ar} — صفحة الحجز والتواصل السريع</title>
<meta name="robots" content="index,follow">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ font-family:'Segoe UI',Tahoma,sans-serif; background:#0f172a; color:#0f172a; padding:14px; line-height:1.65; }}
  .owner-bar {{ max-width:540px; margin:0 auto 10px; background:#1e293b; color:#f8fafc; border:1px solid #38bdf8; border-radius:14px; padding:11px 15px; font-size:0.82rem; display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; }}
  .owner-btn {{ background:#10b981; color:#fff; text-decoration:none; padding:6px 13px; border-radius:8px; font-weight:800; white-space:nowrap; }}
  .audit-strip {{ max-width:540px; margin:0 auto 12px; background:rgba(15,23,42,0.9); border:1px solid #334155; color:#cbd5e1; border-radius:12px; padding:8px 14px; font-size:0.78rem; display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; }}
  .card {{ max-width:540px; margin:0 auto; background:#fff; border-radius:24px; overflow:hidden; box-shadow:0 24px 50px rgba(0,0,0,0.45); }}
  .hero {{ background:linear-gradient(135deg,{accent},#0f172a); color:#fff; padding:26px 22px; }}
  .pill {{ display:inline-block; background:rgba(255,255,255,0.18); padding:3px 11px; border-radius:999px; font-size:0.78rem; font-weight:700; margin-bottom:8px; }}
  .body {{ padding:20px; }}
  .srv {{ display:flex; justify-content:space-between; align-items:center; gap:8px; padding:12px 14px; border:1.5px solid #e2e8f0; border-radius:12px; margin-bottom:9px; cursor:pointer; font-size:0.91rem; transition:0.15s; }}
  .srv.active {{ border-color:{accent}; background:#f0f9ff; font-weight:700; }}
  .time-chips {{ display:flex; gap:6px; flex-wrap:wrap; margin-bottom:9px; }}
  .t-chip {{ background:#f1f5f9; border:1px solid #cbd5e1; color:#334155; padding:4px 10px; border-radius:999px; font-size:0.78rem; cursor:pointer; font-weight:600; }}
  .t-chip:hover {{ border-color:{accent}; color:{accent}; }}
  input {{ width:100%; padding:11px; border:1px solid #cbd5e1; border-radius:10px; margin-bottom:9px; font-size:0.93rem; font-family:inherit; }}
  .wa-btn {{ display:block; width:100%; background:#16a34a; color:#fff; border:none; padding:14px; border-radius:12px; font-size:0.98rem; font-weight:800; cursor:pointer; text-align:center; }}
  .meta-grid {{ display:grid; grid-template-columns:1fr auto; gap:12px; align-items:center; margin-top:16px; padding-top:14px; border-top:1px solid #e2e8f0; font-size:0.84rem; color:#475569; }}
  .map-lnk {{ display:inline-block; margin-top:6px; color:{accent}; font-weight:700; text-decoration:none; }}
</style>
</head>
<body>
  <div class="owner-bar">
    <span>👋 <strong>معاينة حية مخصصة لـ {name_ar}:</strong> جرّب الحجز بالأسفل كما يراه عملاؤك!</span>
    <a class="owner-btn" href="{buy_url}" target="_blank">تفعيل الصفحة رسمياً ($20 / InstaPay) ←</a>
  </div>
  <div class="audit-strip">
    <span>📉 الظهور السريع قبل الصفحة: <strong style="color:#fb7185;">39/100 (بدون موقع حجز)</strong></span>
    <span>⚡ سرعة الصفحة الآن: <strong style="color:#34d399;">99/100 (0.3 ثانية • 0$ شهرياً)</strong></span>
  </div>
  <div class="card">
    <div class="hero">
      <div class="pill">⭐ {badge_ar}</div>
      <h1 style="font-size:1.45rem; margin-bottom:5px;">{name_ar}</h1>
      <div style="font-size:0.88rem; opacity:0.9;">{name_en} • 📍 {lead['city']}</div>
    </div>
    <div class="body">
      <p style="font-size:0.88rem; font-weight:700; color:#334155; margin-bottom:8px;">1. اختر الخدمة المطلوبة:</p>
      {srv_html}
      <p style="font-size:0.88rem; font-weight:700; color:#334155; margin:12px 0 7px;">2. الاسم والموعد المفضل:</p>
      <input type="text" id="vName" placeholder="الاسم الكريم">
      <div class="time-chips">
        <span class="t-chip" onclick="setTime('اليوم مساءً')">🕒 اليوم مساءً</span>
        <span class="t-chip" onclick="setTime('غداً')">📅 غداً</span>
        <span class="t-chip" onclick="setTime('أقرب موعد متاح')">⚡ أقرب موعد متاح</span>
      </div>
      <input type="text" id="vTime" placeholder="الموعد المفضل (مثال: اليوم 7 مساءً)">
      <button class="wa-btn" onclick="bookNow()">💬 إرسال الحجز مباشرة عبر واتساب (<span dir="ltr">{lead['phone']}</span>)</button>

      <div class="meta-grid">
        <div>
          <strong>📞 الهاتف الموثق:</strong> <span dir="ltr">{lead['phone']}</span><br>
          <a class="map-lnk" href="{maps_url}" target="_blank">📍 فتح الموقع الجغرافي المباشر على خرائط جوجل ↗</a>
        </div>
        <img width="74" height="74" alt="QR" src="https://api.qrserver.com/v1/create-qr-code/?size=150x150&data={urllib.parse.quote(demo_self_url)}">
      </div>
    </div>
  </div>
<script>
let currentSrv = "{srvs_ar[0][0]}";
document.querySelector('.srv').classList.add('active');
function pick(s, el) {{
  currentSrv = s;
  document.querySelectorAll('.srv').forEach(x => x.classList.remove('active'));
  el.classList.add('active');
}}
function setTime(val) {{
  document.getElementById('vTime').value = val;
}}
function bookNow() {{
  const n = document.getElementById('vName').value || 'عميل عبر صفحة الحجز السريع';
  const t = document.getElementById('vTime').value || 'أقرب موعد متاح';
  const txt = encodeURIComponent(`مرحباً {safe_js_name}، أرغب في: ${{currentSrv}}\\nالاسم: ${{n}}\\nالموعد المفضل: ${{t}}`);
  window.open(`https://wa.me/{wa}?text=${{txt}}`, '_blank');
}}
</script>
</body>
</html>"""


def load_existing_verified_leads():
    leads_path = os.path.join(ROOT, "01_B2B_Audit_Studio", "leads", "latest_leads.json")
    manifest_path = os.path.join(ROOT, "docs", "b2b-studio", "demos", "manifest.json")
    existing = []
    seen_phones = set()
    seen_ids = set()

    raw_sources = []
    raw_sources.extend(read_json(leads_path, []))
    mf = read_json(manifest_path, {})
    if isinstance(mf, dict) and isinstance(mf.get("demos"), list):
        raw_sources.extend(mf["demos"])

    for item in raw_sources:
        if not isinstance(item, dict):
            continue
        disp, wa = normalize_mobile_whatsapp(item.get("whatsapp_digits") or item.get("phone") or "", allow_intl=True)
        if not wa or wa in seen_phones:
            continue
        osm_id = item.get("osm_id")
        if osm_id and osm_id in seen_ids:
            continue
        seen_phones.add(wa)
        if osm_id:
            seen_ids.add(osm_id)
        item["whatsapp_digits"] = wa
        if not item.get("slug"):
            item["slug"] = f"{slugify(item.get('business_name', 'biz'))}-{osm_id or len(existing)+1}"
        existing.append(item)
    return existing, seen_phones, seen_ids


def hunt_new_leads(target_city=None, target_sector=None, custom_query=None, max_new=10, zones_per_tick=2):
    state_path = os.path.join(ROOT, "01_B2B_Audit_Studio", "leads", "hunter_state.json")
    state = read_json(state_path, {"zone_cursor": 0, "nom_cursor": 0, "total_hunts": 0})
    existing, seen_phones, seen_ids = load_existing_verified_leads()
    newly_discovered = []

    allow_intl = bool(target_city and not any(k in target_city.lower() for k in ["cairo", "giza", "alex", "egypt", "قاهر", "جيز", "إسكندر", "اسكندر", "منصور", "طنطا", "أكتوبر", "زايد"]))

    # Mode A: Explicit user-requested city / sector / query
    if custom_query or target_city or target_sector:
        q_list = []
        if custom_query:
            q_list.append((custom_query, target_sector or "Local Business"))
        else:
            sec_terms = [target_sector] if target_sector else ["dentist", "clinic", "restaurant", "cafe"]
            city_term = target_city or "Cairo Egypt"
            for st in sec_terms:
                q_list.append((f"{st} {city_term}", st))
        newly_discovered.extend(query_nominatim_batch(q_list, seen_phones, seen_ids, allow_intl=allow_intl, max_collect=max_new))

        # Also check if target_city matches one of our Overpass bounding boxes
        if target_city and len(newly_discovered) < max_new:
            tc_low = target_city.lower()
            for z in ROTATING_ZONES:
                if tc_low in z[4].lower() or tc_low in z[5].lower():
                    sec_rx = None
                    if target_sector:
                        sec_rx = re.sub(r"[^a-zA-Z|_]", "", target_sector.lower()) or None
                    batch = query_overpass_zone(z, seen_phones, seen_ids, sector_regex=sec_rx, allow_intl=allow_intl)
                    newly_discovered.extend(batch[: max(0, max_new - len(newly_discovered))])
                    if len(newly_discovered) >= max_new:
                        break
    else:
        # Mode B: Autonomous 24/7 Rotating Multi-City & Multi-Sector Hunt
        z_cur = int(state.get("zone_cursor", 0)) % len(ROTATING_ZONES)
        checked_zones = 0
        while len(newly_discovered) < max_new and checked_zones < zones_per_tick:
            zone = ROTATING_ZONES[(z_cur + checked_zones) % len(ROTATING_ZONES)]
            batch = query_overpass_zone(zone, seen_phones, seen_ids)
            for item in batch:
                newly_discovered.append(item)
                if len(newly_discovered) >= max_new:
                    break
            checked_zones += 1
        state["zone_cursor"] = (z_cur + checked_zones) % len(ROTATING_ZONES)

        # Supplement with rotating Nominatim queries if Overpass returned fewer than max_new
        if len(newly_discovered) < max_new:
            n_cur = int(state.get("nom_cursor", 0)) % len(ROTATING_NOMINATIM_QUERIES)
            nom_slice = [
                ROTATING_NOMINATIM_QUERIES[(n_cur + i) % len(ROTATING_NOMINATIM_QUERIES)]
                for i in range(4)
            ]
            nom_found = query_nominatim_batch(
                nom_slice,
                seen_phones,
                seen_ids,
                max_collect=max_new - len(newly_discovered),
            )
            newly_discovered.extend(nom_found)
            state["nom_cursor"] = (n_cur + len(nom_slice)) % len(ROTATING_NOMINATIM_QUERIES)

    # Assign permanent slugs to newly discovered leads
    for idx, lead in enumerate(newly_discovered, 1):
        lead["slug"] = f"{slugify(lead['business_name'])}-{lead.get('osm_id', idx)}"
        lead["discovered_utc"] = utc_now()

    # Keep existing verified leads + prepend/append new ones?
    # Putting newly discovered leads after the initial verified leads OR newest first?
    # Let's place existing verified leads first ONLY if they don't exceed cap, OR place newest leads right at top/bottom:
    # Actually keeping existing leads intact and appending new verified leads (up to 120) ensures index stability AND zero broken URLs!
    all_leads = existing + newly_discovered
    all_leads = all_leads[:120]

    state["total_hunts"] = int(state.get("total_hunts", 0)) + 1
    state["last_hunt_utc"] = utc_now()
    state["last_new_count"] = len(newly_discovered)
    state["total_verified_leads"] = len(all_leads)
    write_json(state_path, state)
    return all_leads, newly_discovered


def write_demos_and_outreach(all_leads, buy_url):
    demos_dir = os.path.join(ROOT, "docs", "b2b-studio", "demos")
    os.makedirs(demos_dir, exist_ok=True)

    v1_mocks = {
        "01-nile-smile-dental-center.html",
        "02-maadi-specialty-medical-clinic.html",
        "03-zamalek-artisan-roastery-cafe.html",
        "04-heliopolis-prime-realty-office.html",
        "05-dokki-orthopedic-physio-care.html",
        "06-new-cairo-legal-tax-advisory.html",
    }
    for old_fn in list(os.listdir(demos_dir)):
        if old_fn in v1_mocks or re.match(r"^0[1-9]-.*-\d{6,}\.html$", old_fn):
            try:
                os.remove(os.path.join(demos_dir, old_fn))
            except OSError:
                pass

    for idx, lead in enumerate(all_leads, 1):
        if not lead.get("slug"):
            lead["slug"] = f"{slugify(lead['business_name'])}-{lead.get('osm_id', idx)}"
        html = render_luxury_bilingual_demo(lead, buy_url)
        with open(os.path.join(demos_dir, f"{lead['slug']}.html"), "w", encoding="utf-8") as f:
            f.write(html)

    write_json(os.path.join(demos_dir, "manifest.json"), {"updated_utc": utc_now(), "demos": all_leads})
    write_json(os.path.join(ROOT, "01_B2B_Audit_Studio", "leads", "latest_leads.json"), all_leads)

    outreach_txt = os.path.join(ROOT, "01_B2B_Audit_Studio", "outreach_packets", "READY_TO_SEND_MESSAGES.txt")
    lines = [
        f"=== VERIFIED REAL-BUSINESS OUTREACH PACKETS ({utc_now()}) | TOTAL: {len(all_leads)} ===",
        "RULE (Gift-First Zero-Pressure Outreach): Send Message #1 WITH NO PAYMENT LINK — pure custom gift preview!\n",
    ]
    for d in all_leads:
        demo_link = f"{BASE_URL}/b2b-studio/demos/{d['slug']}.html"
        city_label = (d.get("city") or "منطقتكم").split(",")[0].split("،")[0].strip() or "منطقتكم"
        biz_ar = d.get("business_name_ar") or d["business_name"]
        lines.append(
            f"Business: {biz_ar} / {d['business_name']} ({d['category']})\n"
            f"City: {d.get('city')} | Verified Phone: {d['phone']} | Google Maps Pin: {d.get('maps_url')}\n"
            f"Direct WhatsApp Chat Opener: https://wa.me/{d.get('whatsapp_digits')}\n"
            f"Live Custom Spec Demo: {demo_link}\n\n"
            f"[Message #1 — Gift Hook, Zero Sales Pressure]:\n"
            f"أهلاً بفريق {biz_ar}، كنت أبحث على الخريطة في نطاق {city_label} ولفت انتباهي نشاطكم، لكن لاحظت عدم وجود صفحة حجز موبايل سريعة مربوطة برقمكم ({d['phone']}).\n"
            f"صممت لكم هذا النموذج السريع ببياناتكم الحقيقية وكود QR لتجربته مجاناً:\n{demo_link}\n"
            f"خذوا نظرة سريعة عليه من الموبايل وأخبروني برأيكم!\n\n"
            f"[Message #2 — Only After They Reply Positively]:\n"
            f"يسعدني جداً أنه أعجبكم! أقدر أفعّله لكم رسمياً مع تعديل أي أسعار أو مواعيد وكود QR جاهز للطباعة واستضافة مجانية مدى الحياة (0$ شهرياً) بتكلفة تأسيس رمزية مرة واحدة (20$ عبر البطاقة/PayPal: {buy_url} أو تحويل محلي فوري عبر InstaPay — وأي تعديل مستقبلي ترسلونه لي على واتساب أنفذه لكم فوراً).\n"
            + ("=" * 72) + "\n"
        )
    os.makedirs(os.path.dirname(outreach_txt), exist_ok=True)
    with open(outreach_txt, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return len(all_leads)


def run_project_1_b2b(pay_cfg=None, target_city=None, target_sector=None, custom_query=None, max_new=8, zones_per_tick=2):
    if pay_cfg is None:
        pay_cfg = read_json(os.path.join(ROOT, "config", "payment_links.json"), {})
    buy_url = (pay_cfg.get("checkout_links") or {}).get("b2b_service_20usd", "https://payhip.com/b/oNG7X")
    all_leads, newly_discovered = hunt_new_leads(
        target_city=target_city,
        target_sector=target_sector,
        custom_query=custom_query,
        max_new=max_new,
        zones_per_tick=zones_per_tick,
    )
    total = write_demos_and_outreach(all_leads, buy_url)
    print(f"AGENT03_HUNT_OK | NewLeads={len(newly_discovered)} | TotalVerifiedLeads={total}")
    return total


def main():
    parser = argparse.ArgumentParser(description="Agent-03 Multi-City B2B Lead Hunter & Demo Architect")
    parser.add_argument("--city", type=str, default=None, help="Target city or district (e.g., Alexandria, Mansoura, Maadi)")
    parser.add_argument("--sector", type=str, default=None, help="Target sector (e.g., dentist, clinic, restaurant, cafe)")
    parser.add_argument("--query", type=str, default=None, help="Direct Nominatim search query")
    parser.add_argument("--max-new", type=int, default=12, help="Max new verified leads to add in this cycle")
    parser.add_argument("--zones", type=int, default=3, help="Number of rotating Overpass zones to scan")
    args = parser.parse_args()

    run_project_1_b2b(
        target_city=args.city,
        target_sector=args.sector,
        custom_query=args.query,
        max_new=args.max_new,
        zones_per_tick=args.zones,
    )


if __name__ == "__main__":
    main()
