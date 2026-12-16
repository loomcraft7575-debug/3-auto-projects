#!/usr/bin/env python3
"""
Global + Regional B2B Lead & Demo Engine (Zero-Dependency Python 3 Stdlib)
Queries OpenStreetMap Nominatim JSONv2 across high-purchasing-power USD/PayPal cities
(Dubai, London, Austin, Miami, Toronto) and Arabic regional cities
(Riyadh, Jeddah, Cairo, Giza, Alexandria).

Strict Filters:
- REAL businesses with NO website (`website`, `contact:website`, `url` all absent in `extratags`)
- Verified phone number (`phone`, `contact:phone`, `contact:whatsapp`, `contact:mobile`, `mobile` >= 8 digits)
- Captures public `email` (`contact:email` or `email`) whenever present
- Merges with existing real leads in `01_B2B_Audit_Studio/leads/latest_leads.json` (18-24 leads)
- Generates permanent immutable slugs (`<slugify(business_name)>-<osm_id>`) without deleting existing real demo HTMLs
- Renders English LTR luxury mobile booking & QR demo pages for USD markets and Arabic RTL pages for Arabic markets
- Generates Gift-First (no pay link in Msg #1) outreach packets with `mailto:` quick-send links
"""

import html
import json
import os
import re
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://loomcraft7575-debug.github.io/3-auto-projects"
PAYHIP_URL = "https://payhip.com/b/oNG7X"
LAUNCH_CODE = "LAUNCH20"
USER_AGENT = "SimpleWorkTools-GlobalMapAuditor/2.1 (loomcraft7575@gmail.com)"
POLITE_DELAY_SEC = 1.05

LEADS_JSON_PATH = os.path.join(ROOT, "01_B2B_Audit_Studio", "leads", "latest_leads.json")
DEMOS_DIR = os.path.join(ROOT, "docs", "b2b-studio", "demos")
MANIFEST_JSON_PATH = os.path.join(DEMOS_DIR, "manifest.json")
OUTREACH_TXT_PATH = os.path.join(ROOT, "01_B2B_Audit_Studio", "outreach_packets", "READY_TO_SEND_MESSAGES.txt")

# Primary Nominatim queries mandated across USD/PayPal & Arabic markets
PRIMARY_QUERIES = [
    # USD / PayPal-Ready High-Purchasing-Power Cities
    ("dental clinic dubai", "Dental Clinic", "Dubai", "United Arab Emirates", "AE", "international_usd"),
    ("medical clinic dubai", "Medical Clinic", "Dubai", "United Arab Emirates", "AE", "international_usd"),
    ("beauty salon dubai", "Beauty Salon", "Dubai", "United Arab Emirates", "AE", "international_usd"),
    ("dental clinic london", "Dental Clinic", "London", "United Kingdom", "GB", "international_usd"),
    ("barber london", "Barber Shop", "London", "United Kingdom", "GB", "international_usd"),
    ("physiotherapy london", "Physiotherapy Clinic", "London", "United Kingdom", "GB", "international_usd"),
    ("dentist austin texas", "Dental Clinic", "Austin, TX", "United States", "US", "international_usd"),
    ("med spa miami", "Med Spa & Aesthetics", "Miami, FL", "United States", "US", "international_usd"),
    ("dental clinic toronto", "Dental Clinic", "Toronto, ON", "Canada", "CA", "international_usd"),
    # Arabic Markets
    ("dental clinic riyadh", "Dental Clinic", "الرياض", "Saudi Arabia", "SA", "arabic_regional"),
    ("clinic jeddah", "Medical Clinic", "جدة", "Saudi Arabia", "SA", "arabic_regional"),
    ("dentist cairo egypt", "Dental Clinic", "القاهرة", "Egypt", "EG", "arabic_regional"),
    ("dental clinic giza egypt", "Dental Clinic", "الجيزة", "Egypt", "EG", "arabic_regional"),
    ("dentist alexandria egypt", "Dental Clinic", "الإسكندرية", "Egypt", "EG", "arabic_regional"),
    ("restaurant heliopolis cairo", "Restaurant", "مصر الجديدة, القاهرة", "Egypt", "EG", "arabic_regional"),
]

# Supplemental queries in the exact same target cities only used if top-up is needed
SUPPLEMENTAL_USD_QUERIES = [
    ("hair salon london", "Hair & Beauty Salon", "London", "United Kingdom", "GB", "international_usd"),
    ("beauty salon miami", "Beauty Salon", "Miami, FL", "United States", "US", "international_usd"),
    ("dentist miami florida", "Dental Clinic", "Miami, FL", "United States", "US", "international_usd"),
    ("barber austin texas", "Barber Shop", "Austin, TX", "United States", "US", "international_usd"),
    ("barber toronto", "Barber Shop", "Toronto, ON", "Canada", "CA", "international_usd"),
    ("hair salon toronto", "Hair & Beauty Salon", "Toronto, ON", "Canada", "CA", "international_usd"),
    ("barber dubai", "Barber Shop", "Dubai", "United Arab Emirates", "AE", "international_usd"),
]

SUPPLEMENTAL_AR_QUERIES = [
    ("dentist jeddah", "Dental Clinic", "جدة", "Saudi Arabia", "SA", "arabic_regional"),
    ("clinic riyadh", "Medical Clinic", "الرياض", "Saudi Arabia", "SA", "arabic_regional"),
    ("clinic alexandria egypt", "Medical Clinic", "الإسكندرية", "Egypt", "EG", "arabic_regional"),
]

EXCLUDED_OSM_CLASSES = {"highway", "boundary", "railway", "waterway", "natural", "landuse", "place"}


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def read_json(path: str, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default
    return default


def write_json(path: str, obj) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", (text or "").lower()).strip("-")
    return s[:46] or "verified-biz"


def has_arabic_script(text: str) -> bool:
    return bool(re.search(r"[\u0600-\u06FF]", text or ""))


def normalize_phone_digits(raw_p: str, cc: str) -> str:
    if not raw_p:
        return ""
    cleaned = re.sub(r"\(0\)", "", raw_p.strip())
    has_plus = cleaned.startswith("+")
    digits = re.sub(r"[^0-9]", "", cleaned)
    if not digits:
        return ""
    if digits.startswith("00") and not has_plus:
        digits = digits[2:]
        has_plus = True

    cc = (cc or "").upper()
    dial_map = {"EG": "20", "AE": "971", "SA": "966", "GB": "44", "US": "1", "CA": "1"}
    dial = dial_map.get(cc, "")

    if cc == "EG" and digits.startswith("201") and len(digits) == 12:
        return digits
    if cc == "EG" and digits.startswith("2001") and len(digits) == 13:
        return "20" + digits[3:]
    if dial and digits.startswith(dial + "0") and len(digits) > len(dial) + 8:
        digits = dial + digits[len(dial) + 1 :]

    if has_plus:
        return digits

    if cc == "EG":
        if digits.startswith("0") and len(digits) in (10, 11):
            return "20" + digits[1:]
        if digits.startswith("20") and len(digits) >= 11:
            return digits
    elif cc in ("AE", "SA", "GB"):
        if digits.startswith("0") and len(digits) >= 9:
            return dial + digits[1:]
        if digits.startswith(dial) and len(digits) >= len(dial) + 8:
            return digits
    elif cc in ("US", "CA"):
        if len(digits) == 10:
            return "1" + digits
        if len(digits) == 11 and digits.startswith("1"):
            return digits

    return digits


def extract_verified_phone(ext: dict, cc: str):
    """Return (raw_first_phone, normalized_digits) or ('', '') if missing/invalid."""
    candidates = [
        ext.get("contact:whatsapp"),
        ext.get("contact:mobile"),
        ext.get("mobile"),
        ext.get("contact:phone"),
        ext.get("phone"),
    ]
    for raw_val in candidates:
        if not raw_val:
            continue
        for part in re.split(r"[;/,|]", str(raw_val)):
            part = part.strip()
            if not part:
                continue
            norm = normalize_phone_digits(part, cc)
            if 8 <= len(norm) <= 15:
                return part, norm
    return "", ""


def extract_email(ext: dict) -> str:
    raw_email = (ext.get("contact:email") or ext.get("email") or "").strip()
    if not raw_email:
        return ""
    for part in re.split(r"[;,\s]+", raw_email):
        part = part.strip().strip("<>")
        if re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", part):
            return part
    return ""


def classify_market_and_lang(cc: str, base_name: str, default_market: str):
    cc_up = (cc or "").upper()
    if cc_up in ("GB", "US", "CA"):
        return "international_usd", "en"
    if cc_up == "AE":
        # Dubai: render crisp English LTR if no Arabic script in primary name
        if not has_arabic_script(base_name):
            return "international_usd", "en"
        return "arabic_regional", "ar"
    if cc_up in ("SA", "EG"):
        return "arabic_regional", "ar"
    return (default_market, "en" if default_market == "international_usd" else "ar")


def format_city_label(addr: dict, fallback_city: str, cc: str, lang: str) -> str:
    suburb = (
        addr.get("suburb")
        or addr.get("neighbourhood")
        or addr.get("quarter")
        or addr.get("city_district")
        or addr.get("borough")
        or ""
    ).strip()
    city = (
        addr.get("city")
        or addr.get("town")
        or addr.get("municipality")
        or fallback_city.split(",")[0].strip()
    ).strip()

    cc_up = (cc or "").upper()
    if lang == "en":
        suffix_map = {
            "AE": "UAE",
            "GB": "UK",
            "US": addr.get("ISO3166-2-lvl4", "").replace("US-", "") or "USA",
            "CA": addr.get("ISO3166-2-lvl4", "").replace("CA-", "") or "Canada",
        }
        suffix = suffix_map.get(cc_up, "")
        parts = []
        if suburb and suburb.lower() != city.lower():
            parts.append(suburb)
        if city:
            parts.append(city)
        if suffix and suffix.lower() not in city.lower():
            parts.append(suffix)
        return ", ".join(parts) or fallback_city
    else:
        if suburb and suburb != city:
            return f"{suburb}, {city}"
        return city or fallback_city


def query_nominatim(q_tuple) -> list:
    q_str, default_cat, fallback_city, country_name, expected_cc, default_market = q_tuple
    accept_lang = "en,ar;q=0.7" if default_market == "international_usd" else "ar,en;q=0.8"
    url = (
        "https://nominatim.openstreetmap.org/search?q="
        + urllib.parse.quote(q_str)
        + "&format=jsonv2&extratags=1&namedetails=1&addressdetails=1&limit=35"
    )
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept-Language": accept_lang,
        },
    )
    results = []
    try:
        with urllib.request.urlopen(req, timeout=18) as resp:
            items = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        print(f"[WARN] Nominatim query failed for '{q_str}': {exc}")
        return results

    for item in items:
        if (item.get("class") or "").lower() in EXCLUDED_OSM_CLASSES:
            continue
        ext = item.get("extratags") or {}
        # Strict NO-WEBSITE filter: website, contact:website, url all absent
        if (
            (ext.get("website") or "").strip()
            or (ext.get("contact:website") or "").strip()
            or (ext.get("url") or "").strip()
        ):
            continue

        addr = item.get("address") or {}
        item_cc = (addr.get("country_code") or expected_cc).upper()
        if item_cc != expected_cc.upper():
            continue

        raw_phone, norm_digits = extract_verified_phone(ext, expected_cc)
        if len(norm_digits) < 8:
            continue

        nd = item.get("namedetails") or {}
        base_name = (
            nd.get("name")
            or (item.get("name") or "")
            or (item.get("display_name") or "").split(",")[0]
        ).strip()
        if not base_name or len(base_name) < 2:
            continue

        name_en = (nd.get("name:en") or nd.get("int_name") or base_name).strip()
        name_ar = (nd.get("name:ar") or base_name).strip()

        market, lang = classify_market_and_lang(expected_cc, base_name, default_market)
        biz_name = name_en if re.search(r"[A-Za-z]", name_en) else base_name
        city_label = format_city_label(addr, fallback_city, expected_cc, lang)
        email = extract_email(ext)

        lat, lon = item.get("lat"), item.get("lon")
        maps_url = f"https://www.google.com/maps?q={lat},{lon}" if lat and lon else ""
        osm_id = item.get("osm_id")
        if not osm_id:
            continue

        raw_type = (item.get("type") or "").replace("_", " ").strip()
        if raw_type and raw_type.lower() not in ("yes", "commercial", "retail", "building", "house"):
            category = default_cat if default_cat else raw_type.title()
        else:
            category = default_cat

        slug = f"{slugify(biz_name)}-{osm_id}"
        results.append(
            {
                "osm_id": osm_id,
                "business_name": biz_name,
                "business_name_ar": name_ar,
                "category": category,
                "city": city_label,
                "country": country_name,
                "country_code": expected_cc,
                "market": market,
                "lang": lang,
                "phone": raw_phone,
                "whatsapp_digits": norm_digits,
                "email": email,
                "maps_url": maps_url,
                "source": "OpenStreetMap Nominatim Verified Listing",
                "old_score": 39,
                "slug": slug,
            }
        )

    # Prioritize leads that also expose a public email address
    results.sort(key=lambda r: (0 if r.get("email") else 1))
    return results


def upgrade_existing_lead(lead: dict) -> dict:
    """Preserve immutable slug and core fields of existing leads while ensuring global schema keys."""
    upgraded = dict(lead)
    phone_raw = upgraded.get("phone", "")
    wa = upgraded.get("whatsapp_digits") or normalize_phone_digits(phone_raw, "EG")
    cc = upgraded.get("country_code")
    if not cc:
        if wa.startswith("20"):
            cc = "EG"
        elif wa.startswith("966"):
            cc = "SA"
        elif wa.startswith("971"):
            cc = "AE"
        elif wa.startswith("44"):
            cc = "GB"
        elif wa.startswith("1"):
            cc = "US"
        else:
            cc = "EG"
    country_lookup = {
        "EG": "Egypt",
        "SA": "Saudi Arabia",
        "AE": "United Arab Emirates",
        "GB": "United Kingdom",
        "US": "United States",
        "CA": "Canada",
    }
    base_name = upgraded.get("business_name_ar") or upgraded.get("business_name") or ""
    default_mkt = "international_usd" if cc in ("GB", "US", "CA", "AE") else "arabic_regional"
    market, lang = classify_market_and_lang(cc, base_name, default_mkt)

    upgraded["whatsapp_digits"] = wa
    upgraded["country_code"] = cc
    upgraded["country"] = upgraded.get("country") or country_lookup.get(cc, "Egypt")
    upgraded["market"] = upgraded.get("market") or market
    upgraded["lang"] = upgraded.get("lang") or lang
    upgraded["email"] = upgraded.get("email") or ""
    if not upgraded.get("slug"):
        upgraded["slug"] = f"{slugify(upgraded['business_name'])}-{upgraded['osm_id']}"
    return upgraded


def harvest_and_merge_leads() -> list:
    existing_raw = [
        upgrade_existing_lead(x)
        for x in read_json(LEADS_JSON_PATH, [])
        if x.get("phone") and x.get("osm_id")
    ]

    seen_osm = set()
    seen_phones = set()

    existing_intl = []
    existing_ar = []
    for item in existing_raw:
        oid = item["osm_id"]
        ph = item["whatsapp_digits"]
        if oid in seen_osm or (ph and ph in seen_phones):
            continue
        seen_osm.add(oid)
        if ph:
            seen_phones.add(ph)
        if item.get("market") == "international_usd":
            existing_intl.append(item)
        else:
            existing_ar.append(item)

    intl_primary = []
    intl_reserve = []
    ar_primary = []
    ar_reserve = []

    print(f"[INFO] Running {len(PRIMARY_QUERIES)} primary OpenStreetMap Nominatim queries...")
    for idx, q_tuple in enumerate(PRIMARY_QUERIES):
        if idx > 0:
            time.sleep(POLITE_DELAY_SEC)
        batch = query_nominatim(q_tuple)
        print(f"  -> Query '{q_tuple[0]}' returned {len(batch)} strict no-website phone-verified candidates")
        taken_for_query = 0
        for cand in batch:
            oid = cand["osm_id"]
            ph = cand["whatsapp_digits"]
            if oid in seen_osm or ph in seen_phones:
                continue
            seen_osm.add(oid)
            seen_phones.add(ph)
            taken_for_query += 1
            if cand["market"] == "international_usd":
                if taken_for_query <= 2:
                    intl_primary.append(cand)
                else:
                    intl_reserve.append(cand)
            else:
                if taken_for_query <= 2:
                    ar_primary.append(cand)
                else:
                    ar_reserve.append(cand)

    # Combine primary + reserve (emails prioritized inside reserve)
    intl_reserve.sort(key=lambda r: (0 if r.get("email") else 1))
    ar_reserve.sort(key=lambda r: (0 if r.get("email") else 1))

    intl_pool = existing_intl + intl_primary + intl_reserve
    ar_pool = existing_ar + ar_primary + ar_reserve

    # Run supplemental USD queries if fewer than 11 international USD leads found
    if len(intl_pool) < 11:
        print("[INFO] Running supplemental USD queries to guarantee rich global coverage...")
        for q_tuple in SUPPLEMENTAL_USD_QUERIES:
            if len(intl_pool) >= 13:
                break
            time.sleep(POLITE_DELAY_SEC)
            batch = query_nominatim(q_tuple)
            print(f"  -> Supplemental USD '{q_tuple[0]}' returned {len(batch)} candidates")
            for cand in batch:
                oid = cand["osm_id"]
                ph = cand["whatsapp_digits"]
                if oid in seen_osm or ph in seen_phones:
                    continue
                seen_osm.add(oid)
                seen_phones.add(ph)
                if cand["market"] == "international_usd":
                    intl_pool.append(cand)
                else:
                    ar_pool.append(cand)

    # Run supplemental Arabic queries if fewer than 8 Arabic leads found
    if len(ar_pool) < 8:
        print("[INFO] Running supplemental Arabic queries...")
        for q_tuple in SUPPLEMENTAL_AR_QUERIES:
            if len(ar_pool) >= 10:
                break
            time.sleep(POLITE_DELAY_SEC)
            batch = query_nominatim(q_tuple)
            print(f"  -> Supplemental AR '{q_tuple[0]}' returned {len(batch)} candidates")
            for cand in batch:
                oid = cand["osm_id"]
                ph = cand["whatsapp_digits"]
                if oid in seen_osm or ph in seen_phones:
                    continue
                seen_osm.add(oid)
                seen_phones.add(ph)
                ar_pool.append(cand)

    # Target 18-24 verified real leads: up to 13 International USD + up to 10 Arabic (preserving existing leads)
    selected_intl = intl_pool[:13]
    # Ensure existing Arabic leads + new Riyadh/Jeddah/Alexandria leads are both represented within up to 10 Arabic leads
    if len(existing_ar) <= 6:
        new_ar_only = [x for x in ar_pool if x not in existing_ar]
        # Put new Saudi/Alexandria/Cairo leads alongside all existing verified leads (max 10 Arabic leads)
        selected_ar = existing_ar + new_ar_only[: max(0, 10 - len(existing_ar))]
    else:
        selected_ar = ar_pool[:10]

    # Interleave the top showcase items so b2b-studio/index.html displays both Global USD & Regional Arabic demos
    merged = []
    i_idx, a_idx = 0, 0
    while i_idx < len(selected_intl) or a_idx < len(selected_ar):
        if i_idx < len(selected_intl):
            merged.append(selected_intl[i_idx])
            i_idx += 1
        if a_idx < len(selected_ar):
            merged.append(selected_ar[a_idx])
            a_idx += 1

    # Enforce strict 18-24 cap (max 23)
    return merged[:23]


def get_english_services(category: str):
    cat_l = (category or "").lower()
    if any(k in cat_l for k in ("barber", "salon", "spa", "beauty", "hair", "aestheti")):
        return (
            "#7c3aed",
            [
                ("Signature Cut / Styling / Aesthetic Session", "Instant Slot"),
                ("VIP Skin, Facial or Grooming Package", "Fast Confirm"),
                ("Same-Day Walk-In Priority Reservation", "Open Today"),
            ],
        )
    if any(k in cat_l for k in ("physio", "rehab", "chiro")):
        return (
            "#0d9488",
            [
                ("Initial Physiotherapy Assessment & Plan", "Instant Slot"),
                ("Sports Injury & Pain Relief Session (45m)", "1-Tap Book"),
                ("Same-Day Urgent Mobility Appointment", "Open Today"),
            ],
        )
    if any(k in cat_l for k in ("restaurant", "cafe", "food")):
        return (
            "#be123c",
            [
                ("Zero-Fee Direct Pickup / Takeaway Order", "0% App Markup"),
                ("Instant Dine-In Table Reservation", "Fast Confirm"),
                ("Chef's Signature Combo & Group Order", "Ready Fast"),
            ],
        )
    # Default Dental / Medical Clinic
    return (
        "#0284c7",
        [
            ("New Patient Checkup & Treatment Plan", "Instant Slot"),
            ("Hygiene Cleaning / Whitening / Specialist Care", "Fast Confirm"),
            ("Same-Day Urgent / Emergency Appointment", "Priority Today"),
        ],
    )


def get_arabic_services(category: str):
    cat_l = (category or "").lower()
    if any(k in cat_l for k in ("cafe", "restaurant", "food")):
        return (
            "#be123c",
            [
                ("الطلب المباشر السريع بدون عمولة تطبيقات التوصيل", "تجهيز فوري"),
                ("حجز طاولة للعائلات والأفراد", "تأكيد مجاني"),
                ("عرض اليوم المميز والطلبات الجماعية", "خصم خاص"),
            ],
        )
    if any(k in cat_l for k in ("salon", "barber", "spa", "beauty")):
        return (
            "#7c3aed",
            [
                ("حجز موعد خدمة مميزة بدون انتظار", "تأكيد فوري"),
                ("باقة العناية المتكاملة / VIP", "رد خلال دقائق"),
                ("حجز سريع في نفس اليوم", "متاح اليوم"),
            ],
        )
    return (
        "#0284c7",
        [
            ("حجز موعد كشف / استشارة طبية مسبقة", "تأكيد فوري"),
            ("استفسار سريع عن الأسعار والمواعيد المتاحة", "رد خلال دقائق"),
            ("حجز موعد عاجل في نفس اليوم (طوارئ)", "متاح اليوم"),
        ],
    )


def render_english_ltr_demo(lead: dict) -> str:
    biz_raw = lead["business_name"]
    biz = html.escape(biz_raw)
    cat = html.escape(lead.get("category") or "Verified Local Business")
    city = html.escape(lead.get("city") or "")
    phone_disp = html.escape(lead.get("phone") or "")
    wa = re.sub(r"[^0-9]", "", lead.get("whatsapp_digits") or "")
    email = (lead.get("email") or "").strip()
    maps_url = html.escape(lead.get("maps_url") or "https://maps.google.com")
    demo_self_url = f"{BASE_URL}/b2b-studio/demos/{lead['slug']}.html"
    qr_src = f"https://api.qrserver.com/v1/create-qr-code/?size=160x160&data={urllib.parse.quote(demo_self_url, safe='')}"

    accent, services = get_english_services(lead.get("category", ""))
    srv_rows = []
    for idx, (s_title, s_badge) in enumerate(services):
        active_cls = " active" if idx == 0 else ""
        srv_rows.append(
            f'<div class="srv{active_cls}" data-srv="{html.escape(s_title)}" onclick="pick(this)">'
            f'<span>{html.escape(s_title)}</span><strong style="color:{accent};">{html.escape(s_badge)}</strong></div>'
        )
    srv_html = "\n      ".join(srv_rows)
    email_html = (
        f'<br><strong>✉️ Direct Email:</strong> <a class="map-lnk" href="mailto:{html.escape(email)}">{html.escape(email)}</a>'
        if email
        else ""
    )

    js_biz = json.dumps(biz_raw)
    js_default_srv = json.dumps(services[0][0])
    js_wa = json.dumps(wa)

    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{biz} — Book in 15 Seconds | Mobile Booking &amp; QR Concierge</title>
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ font-family:'Segoe UI',system-ui,-apple-system,sans-serif; background:#090e1a; color:#0f172a; padding:14px; line-height:1.6; }}
  .owner-bar {{ max-width:560px; margin:0 auto 12px; background:linear-gradient(135deg,#111827,#1e293b); color:#f8fafc; border:1px solid #38bdf8; border-radius:16px; padding:12px 15px; font-size:0.82rem; display:flex; flex-direction:column; gap:8px; box-shadow:0 12px 28px rgba(0,0,0,0.4); }}
  .owner-top {{ display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; }}
  .code-pill {{ background:rgba(250,204,21,0.16); color:#fde047; border:1px dashed #eab308; padding:3px 9px; border-radius:7px; font-weight:800; font-size:0.78rem; letter-spacing:0.3px; }}
  .owner-btn {{ display:block; text-align:center; background:linear-gradient(135deg,#059669,#10b981); color:#fff; text-decoration:none; padding:9px 14px; border-radius:10px; font-weight:800; font-size:0.84rem; }}
  .card {{ max-width:560px; margin:0 auto; background:#ffffff; border-radius:24px; overflow:hidden; box-shadow:0 26px 55px rgba(0,0,0,0.5); }}
  .hero {{ background:linear-gradient(135deg,{accent},#0f172a); color:#fff; padding:26px 22px; }}
  .pill {{ display:inline-block; background:rgba(255,255,255,0.18); padding:4px 12px; border-radius:999px; font-size:0.76rem; font-weight:700; margin-bottom:9px; letter-spacing:0.2px; }}
  .trust-strip {{ display:flex; gap:10px; flex-wrap:wrap; margin-top:12px; font-size:0.76rem; opacity:0.92; }}
  .trust-strip span {{ background:rgba(15,23,42,0.35); padding:3px 9px; border-radius:6px; }}
  .body {{ padding:22px; }}
  .step-lbl {{ font-size:0.86rem; font-weight:800; color:#334155; margin-bottom:8px; text-transform:uppercase; letter-spacing:0.4px; }}
  .srv {{ display:flex; justify-content:space-between; align-items:center; gap:10px; padding:12px 14px; border:1.5px solid #e2e8f0; border-radius:12px; margin-bottom:9px; cursor:pointer; font-size:0.91rem; transition:0.15s; }}
  .srv.active {{ border-color:{accent}; background:#f0f9ff; font-weight:700; }}
  input {{ width:100%; padding:11px 13px; border:1px solid #cbd5e1; border-radius:10px; margin-bottom:9px; font-size:0.93rem; color:#0f172a; }}
  .wa-btn {{ display:block; width:100%; background:#16a34a; color:#fff; border:none; padding:14px; border-radius:12px; font-size:0.98rem; font-weight:800; cursor:pointer; text-align:center; }}
  .call-btn {{ display:block; width:100%; margin-top:8px; background:#f1f5f9; color:#0f172a; text-decoration:none; border:1px solid #cbd5e1; padding:11px; border-radius:11px; font-size:0.9rem; font-weight:700; text-align:center; }}
  .meta-grid {{ display:grid; grid-template-columns:1fr auto; gap:14px; align-items:center; margin-top:18px; padding-top:15px; border-top:1px solid #e2e8f0; font-size:0.84rem; color:#475569; }}
  .map-lnk {{ display:inline-block; margin-top:5px; color:{accent}; font-weight:700; text-decoration:none; }}
  .qr-box {{ text-align:center; font-size:0.7rem; color:#64748b; font-weight:700; }}
</style>
</head>
<body>
  <div class="owner-bar">
    <div class="owner-top">
      <span>👋 <strong>Custom Live Preview built for {biz}</strong></span>
      <span class="code-pill">🏷️ 20% Launch Code: {LAUNCH_CODE}</span>
    </div>
    <a class="owner-btn" href="{PAYHIP_URL}" target="_blank" rel="noopener">Activate Official Page ($20 One-Time • $0/mo Forever via PayPal/Card) →</a>
  </div>

  <div class="card">
    <div class="hero">
      <div class="pill">⭐ {cat} • Book in 15 Seconds via WhatsApp / Phone</div>
      <h1 style="font-size:1.52rem; line-height:1.22; margin-bottom:5px;">{biz}</h1>
      <div style="font-size:0.92rem; opacity:0.9;">📍 {city}</div>
      <div class="trust-strip">
        <span>⚡ 0.3s Instant Load</span>
        <span>📲 Zero App Download</span>
        <span>🔒 Direct Reception Desk</span>
      </div>
    </div>

    <div class="body">
      <p class="step-lbl">1. Select Service</p>
      {srv_html}

      <p class="step-lbl" style="margin-top:14px;">2. Book in 15 Seconds via WhatsApp / Phone</p>
      <input type="text" id="vName" placeholder="Your Full Name">
      <input type="text" id="vTime" placeholder="Preferred Day &amp; Time (e.g. Tomorrow 3:00 PM)">
      <button class="wa-btn" onclick="bookNow()">💬 Book in 15 Seconds via WhatsApp ({phone_disp})</button>
      <a class="call-btn" href="tel:+{wa}">📞 Call Reception Directly ({phone_disp})</a>

      <div class="meta-grid">
        <div>
          <strong>📞 Verified Phone:</strong> <span>{phone_disp}</span>{email_html}<br>
          <a class="map-lnk" href="{maps_url}" target="_blank" rel="noopener">📍 Open Verified Google Maps GPS Pin ↗</a>
        </div>
        <div class="qr-box">
          <img width="78" height="78" alt="Live Reception QR" src="{qr_src}"><br>
          Scan Counter QR
        </div>
      </div>
    </div>
  </div>

<script>
const BIZ_NAME = {js_biz};
const WA_DIGITS = {js_wa};
let currentSrv = {js_default_srv};
function pick(el) {{
  currentSrv = el.getAttribute('data-srv') || currentSrv;
  document.querySelectorAll('.srv').forEach(x => x.classList.remove('active'));
  el.classList.add('active');
}}
function bookNow() {{
  const n = document.getElementById('vName').value.trim() || 'Mobile Client';
  const t = document.getElementById('vTime').value.trim() || 'Earliest Available Slot';
  const msg = `Hi ${{BIZ_NAME}}, I'd like to book: ${{currentSrv}}\\nName: ${{n}}\\nPreferred Time: ${{t}}`;
  window.open(`https://wa.me/${{WA_DIGITS}}?text=${{encodeURIComponent(msg)}}`, '_blank');
}}
</script>
</body>
</html>"""


def render_arabic_rtl_demo(lead: dict) -> str:
    name_ar_raw = lead.get("business_name_ar") or lead["business_name"]
    name_en_raw = lead["business_name"]
    name_ar = html.escape(name_ar_raw)
    name_en = html.escape(name_en_raw)
    cat = html.escape(lead.get("category") or "نشاط تجاري موثق")
    city = html.escape(lead.get("city") or "")
    phone_disp = html.escape(lead.get("phone") or "")
    wa = re.sub(r"[^0-9]", "", lead.get("whatsapp_digits") or "")
    email = (lead.get("email") or "").strip()
    maps_url = html.escape(lead.get("maps_url") or "https://maps.google.com")
    demo_self_url = f"{BASE_URL}/b2b-studio/demos/{lead['slug']}.html"
    qr_src = f"https://api.qrserver.com/v1/create-qr-code/?size=160x160&data={urllib.parse.quote(demo_self_url, safe='')}"

    instapay_subj = urllib.parse.quote(f"تفعيل صفحة SpeedLead عبر InstaPay — {name_ar_raw}", safe="")
    instapay_body = urllib.parse.quote(
        f"مرحباً، أرغب في تفعيل الصفحة الرسمية لـ {name_ar_raw} ({lead.get('phone', '')}) مع كود الخصم {LAUNCH_CODE} عبر InstaPay.",
        safe="",
    )
    instapay_href = f"mailto:loomcraft7575@gmail.com?subject={instapay_subj}&body={instapay_body}"

    accent, services = get_arabic_services(lead.get("category", ""))
    srv_rows = []
    for idx, (s_title, s_badge) in enumerate(services):
        active_cls = " active" if idx == 0 else ""
        srv_rows.append(
            f'<div class="srv{active_cls}" data-srv="{html.escape(s_title)}" onclick="pick(this)">'
            f'<span>{html.escape(s_title)}</span><strong style="color:{accent};">{html.escape(s_badge)}</strong></div>'
        )
    srv_html = "\n      ".join(srv_rows)
    email_html = (
        f'<br><strong>✉️ البريد الإلكتروني:</strong> <a class="map-lnk" dir="ltr" href="mailto:{html.escape(email)}">{html.escape(email)}</a>'
        if email
        else ""
    )

    js_biz = json.dumps(name_ar_raw, ensure_ascii=False)
    js_default_srv = json.dumps(services[0][0], ensure_ascii=False)
    js_wa = json.dumps(wa)

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{name_ar} — صفحة الحجز السريع في 15 ثانية وكود QR</title>
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ font-family:'Segoe UI',Tahoma,sans-serif; background:#090e1a; color:#0f172a; padding:14px; line-height:1.65; }}
  .owner-bar {{ max-width:560px; margin:0 auto 12px; background:linear-gradient(135deg,#111827,#1e293b); color:#f8fafc; border:1px solid #38bdf8; border-radius:16px; padding:12px 15px; font-size:0.83rem; display:flex; flex-direction:column; gap:8px; box-shadow:0 12px 28px rgba(0,0,0,0.4); }}
  .owner-top {{ display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; }}
  .code-pill {{ background:rgba(250,204,21,0.16); color:#fde047; border:1px dashed #eab308; padding:3px 9px; border-radius:7px; font-weight:800; font-size:0.78rem; }}
  .owner-actions {{ display:flex; gap:8px; flex-wrap:wrap; }}
  .owner-btn {{ flex:1; min-width:200px; text-align:center; background:linear-gradient(135deg,#059669,#10b981); color:#fff; text-decoration:none; padding:8px 12px; border-radius:10px; font-weight:800; font-size:0.82rem; }}
  .instapay-btn {{ flex:1; min-width:170px; text-align:center; background:#0f172a; color:#7dd3fc; border:1px solid #38bdf8; text-decoration:none; padding:8px 12px; border-radius:10px; font-weight:800; font-size:0.81rem; }}
  .card {{ max-width:560px; margin:0 auto; background:#fff; border-radius:24px; overflow:hidden; box-shadow:0 26px 55px rgba(0,0,0,0.5); }}
  .hero {{ background:linear-gradient(135deg,{accent},#0f172a); color:#fff; padding:26px 22px; }}
  .pill {{ display:inline-block; background:rgba(255,255,255,0.18); padding:3px 11px; border-radius:999px; font-size:0.78rem; font-weight:700; margin-bottom:8px; }}
  .body {{ padding:20px; }}
  .srv {{ display:flex; justify-content:space-between; align-items:center; gap:10px; padding:12px 14px; border:1.5px solid #e2e8f0; border-radius:12px; margin-bottom:9px; cursor:pointer; font-size:0.92rem; }}
  .srv.active {{ border-color:{accent}; background:#f0f9ff; font-weight:700; }}
  input {{ width:100%; padding:11px; border:1px solid #cbd5e1; border-radius:10px; margin-bottom:9px; font-size:0.93rem; }}
  .wa-btn {{ display:block; width:100%; background:#16a34a; color:#fff; border:none; padding:14px; border-radius:12px; font-size:1rem; font-weight:800; cursor:pointer; text-align:center; }}
  .call-btn {{ display:block; width:100%; margin-top:8px; background:#f1f5f9; color:#0f172a; text-decoration:none; border:1px solid #cbd5e1; padding:10px; border-radius:11px; font-size:0.89rem; font-weight:700; text-align:center; }}
  .meta-grid {{ display:grid; grid-template-columns:1fr auto; gap:12px; align-items:center; margin-top:16px; padding-top:14px; border-top:1px solid #e2e8f0; font-size:0.84rem; color:#475569; }}
  .map-lnk {{ display:inline-block; margin-top:6px; color:{accent}; font-weight:700; text-decoration:none; }}
  .qr-box {{ text-align:center; font-size:0.72rem; color:#64748b; font-weight:700; }}
</style>
</head>
<body>
  <div class="owner-bar">
    <div class="owner-top">
      <span>👋 <strong>معاينة حية مخصصة لـ {name_ar}:</strong> جرّب الحجز بالأسفل كما يراه عملاؤك!</span>
      <span class="code-pill">🎁 كود خصم 20%: {LAUNCH_CODE}</span>
    </div>
    <div class="owner-actions">
      <a class="owner-btn" href="{PAYHIP_URL}" target="_blank" rel="noopener">تفعيل الصفحة رسمياً ($20 مرة واحدة • 0$/شهر عبر PayPal/البطاقة) ←</a>
      <a class="instapay-btn" href="{instapay_href}">⚡ أو الدفع المحلي عبر InstaPay</a>
    </div>
  </div>

  <div class="card">
    <div class="hero">
      <div class="pill">⭐ {cat} • حجز وتواصل فوري في 15 ثانية عبر واتساب أو الهاتف</div>
      <h1 style="font-size:1.5rem; margin-bottom:5px;">{name_ar}</h1>
      <div style="font-size:0.9rem; opacity:0.88;">{name_en} • {city}</div>
    </div>
    <div class="body">
      <p style="font-size:0.88rem; font-weight:700; color:#334155; margin-bottom:8px;">1. اختر الخدمة المطلوبة:</p>
      {srv_html}
      <p style="font-size:0.88rem; font-weight:700; color:#334155; margin:12px 0 7px;">2. الاسم والموعد المفضل (حجز في 15 ثانية):</p>
      <input type="text" id="vName" placeholder="الاسم الكريم">
      <input type="text" id="vTime" placeholder="الموعد المفضل (مثال: اليوم 7 مساءً)">
      <button class="wa-btn" onclick="bookNow()">💬 إرسال الحجز خلال 15 ثانية عبر واتساب (<span dir="ltr">{phone_disp}</span>)</button>
      <a class="call-btn" href="tel:+{wa}">📞 اتصال هاتفي مباشر بالاستقبال (<span dir="ltr">{phone_disp}</span>)</a>

      <div class="meta-grid">
        <div>
          <strong>📞 الهاتف المسجل:</strong> <span dir="ltr">{phone_disp}</span>{email_html}<br>
          <a class="map-lnk" href="{maps_url}" target="_blank" rel="noopener">📍 فتح الموقع الجغرافي المباشر على خرائط جوجل ↗</a>
        </div>
        <div class="qr-box">
          <img width="76" height="76" alt="QR" src="{qr_src}"><br>
          امسح كود الاستقبال
        </div>
      </div>
    </div>
  </div>
<script>
const BIZ_NAME = {js_biz};
const WA_DIGITS = {js_wa};
let currentSrv = {js_default_srv};
function pick(el) {{
  currentSrv = el.getAttribute('data-srv') || currentSrv;
  document.querySelectorAll('.srv').forEach(x => x.classList.remove('active'));
  el.classList.add('active');
}}
function bookNow() {{
  const n = document.getElementById('vName').value.trim() || 'عميل عبر الصفحة السريعة';
  const t = document.getElementById('vTime').value.trim() || 'أقرب موعد متاح';
  const txt = encodeURIComponent(`مرحباً ${{BIZ_NAME}}، أرغب في: ${{currentSrv}}\\nالاسم: ${{n}}\\nالموعد: ${{t}}`);
  window.open(`https://wa.me/${{WA_DIGITS}}?text=${{txt}}`, '_blank');
}}
</script>
</body>
</html>"""


def write_outreach_packets(manifest: list) -> None:
    os.makedirs(os.path.dirname(OUTREACH_TXT_PATH), exist_ok=True)
    intl_count = sum(1 for d in manifest if d.get("market") == "international_usd")
    ar_count = sum(1 for d in manifest if d.get("market") != "international_usd")
    email_count = sum(1 for d in manifest if d.get("email"))

    lines = [
        f"=== GLOBAL + REGIONAL VERIFIED B2B OUTREACH PACKETS ({utc_now()}) ===",
        f"SUMMARY: {len(manifest)} Verified No-Website Businesses | {intl_count} International USD/PayPal Leads | {ar_count} Arabic Leads | {email_count} Public Email Quick-Send Links",
        "GOLDEN RULE: Send Message #1 WITH NO PAYMENT LINK — pure custom gift preview! Only share the $20 Payhip / InstaPay activation link + LAUNCH20 (20% OFF) after they reply.\n",
    ]

    for idx, d in enumerate(manifest, 1):
        demo_link = f"{BASE_URL}/b2b-studio/demos/{d['slug']}.html"
        email = (d.get("email") or "").strip()
        wa_digits = d.get("whatsapp_digits") or ""

        if d.get("market") == "international_usd":
            biz = d["business_name"]
            city = d.get("city") or d.get("country") or ""
            phone = d.get("phone") or ""
            msg1 = (
                f"Hi {biz} team — I was looking at local {d['category'].lower()} listings around {city} and noticed you have a verified phone number ({phone}) on the map, "
                f"but no fast mobile booking page attached.\n"
                f"I put together a custom 15-second WhatsApp/phone booking & counter QR preview using your real listing details so you can test how it feels on mobile (free preview, no strings attached):\n"
                f"{demo_link}\n"
                f"Take a quick 10-second look on your phone and let me know what you think!"
            )
            msg2 = (
                f"Glad you liked it! I can activate your official custom version within 24 hours — tailored with your exact services, opening hours, printable reception QR stand, and $0/month lifetime cloud hosting — "
                f"for a flat $20 one-time setup via PayPal or Card here: {PAYHIP_URL} (use 20% launch code {LAUNCH_CODE} at checkout to bring it to $16 total, and message me anytime for free future text tweaks)."
            )
            wa_quick = f"https://wa.me/{wa_digits}?text={urllib.parse.quote(msg1, safe='')}"
            email_block = ""
            if email:
                subj = urllib.parse.quote(f"Quick mobile booking & QR preview I built for {biz}", safe="")
                body = urllib.parse.quote(msg1, safe="")
                email_block = (
                    f"Verified Public Email: {email}\n"
                    f"1-Click Mailto Quick-Send (Msg #1 Gift): mailto:{email}?subject={subj}&body={body}\n"
                )

            lines.append(
                f"[#{idx:02d} • INTERNATIONAL USD / PAYPAL MARKET — {d.get('country', '')}]\n"
                f"Business: {biz} ({d['category']}) — {city}\n"
                f"Verified Phone: {phone} | Google Maps GPS Pin: {d.get('maps_url')}\n"
                f"{email_block}"
                f"Direct WhatsApp Chat: https://wa.me/{wa_digits}\n"
                f"1-Click Pre-Filled WhatsApp Gift Opener: {wa_quick}\n"
                f"Live Custom English LTR Spec Demo: {demo_link}\n\n"
                f"[Message #1 — Gift-First Hook, Zero Sales Pressure, NO Pay Link]:\n{msg1}\n\n"
                f"[Message #2 — Send ONLY After Positive Reply]:\n{msg2}\n"
                + ("=" * 76)
                + "\n"
            )
        else:
            biz_ar = d.get("business_name_ar") or d["business_name"]
            biz_en = d["business_name"]
            city = d.get("city") or ""
            phone = d.get("phone") or ""
            msg1 = (
                f"أهلاً بفريق {biz_ar}، كنت أتصفح الخريطة في نطاق {city} ولفت انتباهي نشاطكم المميز، لكن لاحظت عدم وجود صفحة حجز موبايل سريعة مربوطة برقمكم ({phone}).\n"
                f"صممت لكم هذا النموذج التفاعلي السريع ببياناتكم الحقيقية وكود QR للاستقبال لتجربته مجاناً بدون أي التزام:\n"
                f"{demo_link}\n"
                f"جربوه من الموبايل خلال 10 ثوانٍ وأخبروني برأيكم!"
            )
            msg2 = (
                f"يسعدني جداً أنه أعجبكم! أقدر أفعّله لكم رسمياً خلال 24 ساعة مع ضبط خدماتكم ومواعيدكم وتصميم كود QR جاهز للطباعة واستضافة سحابية مجانية مدى الحياة (0$ شهرياً) "
                f"بتكلفة تأسيس مرة واحدة فقط (20$ عبر البطاقة أو PayPal من هنا: {PAYHIP_URL} — واستخدموا كود الخصم {LAUNCH_CODE} للحصول على خصم 20% فوري ليصبح 16$ فقط، كما يتاح الدفع المحلي الفوري عبر InstaPay، وأي تعديل مستقبلي أنفذه لكم مجاناً)."
            )
            wa_quick = f"https://wa.me/{wa_digits}?text={urllib.parse.quote(msg1, safe='')}"
            email_block = ""
            if email:
                subj = urllib.parse.quote(f"نموذج حجز موبايل وكود QR مخصص لـ {biz_ar}", safe="")
                body = urllib.parse.quote(msg1, safe="")
                email_block = (
                    f"Verified Public Email: {email}\n"
                    f"1-Click Mailto Quick-Send (Msg #1 Gift): mailto:{email}?subject={subj}&body={body}\n"
                )

            lines.append(
                f"[#{idx:02d} • ARABIC REGIONAL MARKET — {d.get('country', '')}]\n"
                f"Business: {biz_ar} / {biz_en} ({d['category']}) — {city}\n"
                f"Verified Phone: {phone} | Google Maps GPS Pin: {d.get('maps_url')}\n"
                f"{email_block}"
                f"Direct WhatsApp Chat: https://wa.me/{wa_digits}\n"
                f"1-Click Pre-Filled WhatsApp Gift Opener: {wa_quick}\n"
                f"Live Custom Arabic RTL Spec Demo: {demo_link}\n\n"
                f"[Message #1 — Gift-First Hook, Zero Sales Pressure, NO Pay Link]:\n{msg1}\n\n"
                f"[Message #2 — Send ONLY After Positive Reply]:\n{msg2}\n"
                + ("=" * 76)
                + "\n"
            )

    with open(OUTREACH_TXT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main() -> None:
    os.makedirs(DEMOS_DIR, exist_ok=True)
    leads = harvest_and_merge_leads()

    manifest = []
    for lead in leads:
        # Permanent immutable slug: never delete existing real demo HTML files
        slug = lead.get("slug") or f"{slugify(lead['business_name'])}-{lead['osm_id']}"
        lead["slug"] = slug
        if lead.get("lang") == "en" or lead.get("market") == "international_usd":
            html_doc = render_english_ltr_demo(lead)
        else:
            html_doc = render_arabic_rtl_demo(lead)

        demo_path = os.path.join(DEMOS_DIR, f"{slug}.html")
        with open(demo_path, "w", encoding="utf-8") as f:
            f.write(html_doc)
        manifest.append(lead)

    write_json(LEADS_JSON_PATH, manifest)
    write_json(MANIFEST_JSON_PATH, {"updated_utc": utc_now(), "demos": manifest})
    write_outreach_packets(manifest)

    intl_leads = [x for x in manifest if x.get("market") == "international_usd"]
    ar_leads = [x for x in manifest if x.get("market") != "international_usd"]
    email_leads = [x for x in manifest if x.get("email")]
    html_files = [fn for fn in os.listdir(DEMOS_DIR) if fn.endswith(".html")]

    print("\n=== GLOBAL B2B HARVESTER SUMMARY ===")
    print(f"Total Verified Real Leads in latest_leads.json & manifest.json: {len(manifest)}")
    print(f"  - International USD / PayPal-Ready Leads (English LTR): {len(intl_leads)}")
    print(f"  - Arabic Regional Leads (Arabic RTL): {len(ar_leads)}")
    print(f"  - Leads with Public Verified Email (mailto: generated): {len(email_leads)}")
    print(f"  - Total Live Demo HTML Files in docs/b2b-studio/demos/: {len(html_files)}")


if __name__ == "__main__":
    main()
