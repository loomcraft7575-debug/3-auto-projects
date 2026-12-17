#!/usr/bin/env python3
"""
Zero-Local-Bandwidth Cloud Video & Multi-Language Dubbing Factory (v1.0)
Runs 100% inside GitHub Actions (`ubuntu-latest`) using GitHub's data-center internet & CPU:
- Consumes 0 MB of the owner's local home internet quota.
- Uses our anti-AI-slop Documentary Editorial visual language (Paper & Carbon Ink, Cairo + IBM Plex Mono, ZERO emojis, ZERO sci-fi robots).
- Enforces STRICT ZERO-HEBREW blocklist (`FORBIDDEN_LANGS`).
- Produces 3 complete 1080x1920 HD Arabic Shorts + 3 1280x720 Editorial Thumbnails + Global High-RPM Dubbed Audio Tracks.
- Optionally uploads straight from GitHub Cloud -> YouTube Data API v3 (if OAuth refresh token secret is configured)
  OR publishes public Cloud Release URLs so Zapier Cloud transfers GitHub Cloud -> YouTube Cloud with 0 MB local bandwidth.
"""
import asyncio
import json
import os
import shutil
import subprocess
import tempfile
import urllib.parse
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(tempfile.gettempdir(), "cloud_yt_build")
os.makedirs(OUT_DIR, exist_ok=True)

# STRICT PERMANENT RULE: Hebrew is 100% forbidden in any dubbing, captions, or metadata
FORBIDDEN_LANGS = {"he", "iw", "he-il", "hebrew"}

CHROME_CANDIDATES = [
    shutil.which("google-chrome"),
    shutil.which("google-chrome-stable"),
    shutil.which("chromium-browser"),
    shutil.which("chromium"),
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]
CHROME_BIN = next((c for c in CHROME_CANDIDATES if c and os.path.exists(c)), "google-chrome")
FFMPEG_BIN = shutil.which("ffmpeg") or "ffmpeg"
FFPROBE_BIN = shutil.which("ffprobe") or "ffprobe"

EPISODES = [
    {
        "id": "EP01",
        "mp4_name": "EP01_Arabic_Short_1080x1920.mp4",
        "thumb_name": "EP01_Editorial_Thumb_1280x720.png",
        "title_ar": "لماذا حجبت جوجل Gemini Minis عن حسابات Gmail؟ وكيف تبني بديلها بـ 0$؟ #shorts",
        "funnel_url": "https://payhip.com/b/FHYM2",
        "free_url": "https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/",
        "accent": "#D9381E",
        "badge": "GEMINI MINIS",
        "thumb_l1": "محجوب عن Gmail",
        "thumb_l2": "البديل المجاني 0$",
        "thumb_sub": "5 وكلاء ذكاء يعملون 24/7 مجاناً",
        "scenes": [
            ("تحقيق تقني", "خطة جوجل الجديدة: Gemini Minis", "$20 / شهر", "تكلفة المقعد الواحد للشركات فقط",
             "جوجل أطلقت للتو ميزة جيميناي مينيز لتحويل الذكاء الاصطناعي إلى موظف رقمي بذاكرة دائمة وبريد مستقل."),
            ("الشرط المخفي", "لماذا حُجب عن حسابات Gmail؟", "BLOCKED", "غير متاح للحسابات المجانية والشخصية",
             "لكن المفاجأة أن جوجل حصرت الميزة في اشتراكات الشركات المدفوعة وحجبتها تماماً عن حسابات جيميل الشخصية."),
            ("البنية الهندسية", "السر الحقيقي: ملفات الذاكرة الدائمة", "3 ركائز", "ذاكرة ملفية + فحص ذاتي + سحابة مجانية",
             "عندما تفحص البنية الهندسية بالداخل تكتشف أنها تعتمد على ثلاث ركائز بسيطة: ملفات ذاكرة دائمة وفحص تلقائي للأخطاء."),
            ("البديل المفتوح", "شغّل 5 وكلاء سحابياً بتكلفة 0$", "$0.00", "يعمل 24 ساعة حتى وجهازك مغلق",
             "يمكنك بناء نفس المنظومة مجاناً بالكامل عبر ملفات ذاكرة الوكلاء مع التشغيل السحابي المستمر على مدار الساعة."),
            ("جرّب الأداة الآن", "مولد ذاكرة الوكلاء مجاناً في الوصف", "LAUNCH20", "الرابط المباشر في صندوق الوصف",
             "تركنا لك في صندوق الوصف أداة مجانية جاهزة لتوليد ملفات ذاكرة الوكلاء في عشر ثوانٍ. اشترك الآن للمزيد."),
        ],
        "dubs": [
            ("en-US", "en-US-AndrewMultilingualNeural",
             "Google just launched Gemini Minis as digital coworkers with persistent memory, but locked them behind paid corporate Workspace plans and blocked personal Gmail accounts. Under the hood, it relies on persistent ledger files and automated verification loops—which you can run 24/7 for zero dollars using our free AgentHarness compiler linked in the description."),
            ("de-DE", "de-DE-ConradNeural",
             "Google hat Gemini Minis vorgestellt, sperrt jedoch kostenlose Gmail-Konten aus. Mit offenen Memory-Harnesses und GitHub Actions bauen Sie Ihr eigenes 24/7 Agenten-Team komplett kostenlos. Link in der Beschreibung."),
            ("fr-FR", "fr-FR-HenriNeural",
             "Google a lancé Gemini Minis uniquement pour les comptes entreprises payants. Découvrez dans la description comment déployer votre propre équipe d'agents autonomes 24h sur 24 gratuitement."),
            ("es-ES", "es-ES-AlvaroNeural",
             "Google bloqueó Gemini Minis para cuentas gratuitas de Gmail. En la descripción tienes nuestra herramienta gratuita para compilar memoria permanente de agentes 24/7 a costo cero."),
        ],
    },
    {
        "id": "EP02",
        "mp4_name": "EP02_Arabic_Short_1080x1920.mp4",
        "thumb_name": "EP02_Editorial_Thumb_1280x720.png",
        "title_ar": "لماذا ترفض أنظمة ATS أكثر من 75% من السير الذاتية آلياً؟ افحص سيرتك مجاناً #shorts",
        "funnel_url": "https://payhip.com/b/NSgyG",
        "free_url": "https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/",
        "accent": "#B4341D",
        "badge": "فلتر ATS الآلي",
        "thumb_l1": "رفض 75% من السير",
        "thumb_l2": "افحصها مجاناً",
        "thumb_sub": "اكتشف الكلمات الناقصة في 10 ثوانٍ",
        "scenes": [
            ("حقيقة التوظيف", "75% من السير تُرفض قبل قراءتها", "AUTO-REJECT", "بسبب أنظمة الفرز الآلي للشركات ATS",
             "هل تعلم أن خمسة وسبعين بالمئة من السير الذاتية يتم استبعادها آلياً قبل أن يراها أي موظف موارد بشرية؟"),
            ("السبب الحقيقي", "المشكلة ليست خبرتك.. بل الكلمات المركبة", "24% MATCH", "غياب المصطلحات الدقيقة في إعلان الوظيفة",
             "السبب غالباً ليس ضعف خبرتك، بل غياب المهارات المركبة والمصطلحات الدقيقة المكتوبة داخل وصف الوظيفة."),
            ("فخ الاشتراكات", "مواقع الفحص تطلب 49 دولاراً شهرياً", "$588 / سنة", "تكلفة مبالغ فيها للباحث عن عمل",
             "المشكلة أن معظم مواقع فحص السير الذاتية تطلب اشتراكات شهرية باهظة تصل إلى تسعة وأربعين دولاراً كل شهر."),
            ("الحل المجاني", "فاحص ATS يعمل داخل متصفحك مجاناً", "100% خاص", "يدعم العربية والإنجليزية بدون تسجيل",
             "لذلك بنينا أداة مجانية تعمل بالكامل داخل متصفحك لفحص النص الكامل لأي وظيفة بالعربية أو الإنجليزية في ثوانٍ."),
            ("ابدأ الفحص الآن", "الرابط والقالب المجاني في الوصف", "$0 STARTER", "مع مولد فواتير PDF مجاني للمستقلين",
             "افتح الرابط في صندوق الوصف الآن، افحص سيرتك مجاناً وحمّل القالب التمهيدي الجاهز للطباعة بدون أي علامة مائية."),
        ],
        "dubs": [
            ("en-US", "en-US-AndrewMultilingualNeural",
             "Over 75 percent of resumes get filtered out by automated ATS software before a human ever reads them—usually because compound skill phrases from the job posting are missing. Instead of paying 49 dollars a month for resume scanners, test your CV free in your browser with our private full-text ATS tool linked in the description."),
            ("de-DE", "de-DE-ConradNeural",
             "Über 75 Prozent aller Bewerbungen scheitern automatisch an ATS-Filtern. Prüfen Sie Ihren Lebenslauf jetzt kostenlos direkt im Browser über den Link in der Beschreibung."),
        ],
    },
    {
        "id": "EP03",
        "mp4_name": "EP03_Arabic_Short_1080x1920.mp4",
        "thumb_name": "EP03_Editorial_Thumb_1280x720.png",
        "title_ar": "لماذا تخسر العيادات والشركات 60% من عملائها بسبب بطء المواقع؟ حجز واتساب فوري #shorts",
        "funnel_url": "https://payhip.com/b/oNG7X",
        "free_url": "https://loomcraft7575-debug.github.io/3-auto-projects/b2b-studio/",
        "accent": "#0F5C4D",
        "badge": "للعيادات والشركات",
        "thumb_l1": "خسارة 60% من الزوار",
        "thumb_l2": "حجز واتساب فوري",
        "thumb_sub": "صفحة حجز تفتح في 0.3 ثانية بلا اشتراك",
        "scenes": [
            ("نزيف العملاء", "لماذا يغادر 60% من عملاء الموبايل؟", "8.4 ثوانٍ", "متوسط تحميل المواقع التقليدية البطيئة",
             "أكثر من ستين بالمئة من العملاء يغلقون صفحة العيادة أو المطعم فوراً إذا تأخر فتحها على الهاتف أكثر من ثلاث ثوانٍ."),
            ("خطأ الاستمارات", "العميل يكره تعبئة النماذج الطويلة", "0% تعقيد", "المستخدم يريد الحجز عبر واتساب مباشرة",
             "وحتى عندما يفتح الموقع، يرفض أغلب الزوار كتابة إيميلاتهم وتعبئة استمارات الحجز المعقدة التي لا يرد عليها أحد."),
            ("الحل العملي", "صفحة موبايل تفتح في 0.3 ثانية فقط", "1-TAP WA", "ترسل الحجز جاهزاً إلى واتساب الاستقبال",
             "الحل الأذكى هو صفحة حجز خفيفة تفتح في جزء من الثانية وتجهز رسالة الخدمة المختارة على واتساب بضغطة واحدة."),
            ("صفر اشتراك شهري", "وداعاً لرسوم الاستضافة الشهرية", "$0 / شهر", "كود QR جاهز للطباعة في الاستقبال",
             "الأهم أنها تعمل باستضافة مجانية مدى الحياة مع كود كيو آر جاهز للطباعة على مكتب الاستقبال أو طاولات المطعم."),
            ("عاين شركتك مجاناً", "جرّب اسم نشاطك التجاري في الوصف", "5 قوالب", "عيادات + مطاعم + عقارات + مكاتب",
             "اضغط الرابط في صندوق الوصف الآن واكتب اسم عيادتك أو شركتك لمعاينة صفحة الحجز الفورية مجاناً في عشر ثوانٍ."),
        ],
        "dubs": [
            ("en-US", "en-US-AndrewMultilingualNeural",
             "Over 60 percent of mobile customers abandon slow clinic and restaurant websites that take more than three seconds to load. Replace clunky forms with a 0.3-second mobile booking page and printable QR code that sends pre-filled appointments straight to WhatsApp with zero monthly hosting fees. Preview your business live via the link in the description."),
            ("es-ES", "es-ES-AlvaroNeural",
             "Más del 60 por ciento de los clientes móviles abandonan sitios lentos. Prueba gratis en la descripción nuestra página de reservas instantáneas por WhatsApp con código QR sin cuotas mensuales."),
        ],
    },
]

BATCH2_EPISODES = [
    {
        "id": "EP04",
        "mp4_name": "EP04_Arabic_Short_1080x1920.mp4",
        "thumb_name": "EP04_Editorial_Thumb_1280x720.png",
        "title_ar": "كيف تصدر فاتورة عمل حر PDF احترافية وسيرة ATS في 30 ثانية مجاناً؟ #shorts",
        "funnel_url": "https://payhip.com/b/NSgyG",
        "free_url": "https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/",
        "accent": "#0F5C4D",
        "badge": "أدوات المستقلين",
        "thumb_l1": "فاتورة PDF في ثوانٍ",
        "thumb_l2": "بدون علامة مائية",
        "thumb_sub": "أداة مجانية مباشرة في المتصفح",
        "scenes": [
            ("مشكلة المستقلين", "لماذا تضيع وقتك في قوالب الفواتير المعقدة؟", "$19 / شهر", "متوسط اشتراكات مواقع الفواتير",
             "أغلب المستقلين يضيعون ساعات في تنسيق فواتير العملاء أو يصطدمون بمواقع تضع علامة مائية وتطلب اشتراكاً شهرياً."),
            ("الحل الفوري", "ورقة فاتورة A4 جاهزة للطباعة مجاناً", "0% علامة", "تعديل وحساب تلقائي بضغطة واحدة",
             "لذلك صممنا ورقة فاتورة احترافية بمقاس إيه فور داخل المتصفح تحسب الإجمالي تلقائياً وتحفظها كملف بي دي إف نظيف."),
            ("ميزة مزدوجة", "مع فاحص كلمات السيرة الذاتية ATS", "عربي + EN", "يفحص كامل نص الوظيفة بدون تسجيل",
             "وفي نفس الصفحة يمكنك فحص سيرتك الذاتية أمام أي إعلان وظيفي بالعربية أو الإنجليزية لاكتشاف المهارات الناقصة."),
            ("الحزمة الكاملة", "12 ملفاً جاهزاً للسير وعقود العمل الحر", "LAUNCH20", "سير ذاتية + عقود تحميك من استغلال العملاء",
             "وإذا أردت الحزمة الكاملة التي تضم أربع سير ذاتية وعقود عمل حر ثنائية اللغة ستجدها جاهزة في صندوق الوصف."),
        ],
        "dubs": [
            ("en-US", "en-US-AndrewMultilingualNeural",
             "Stop paying monthly subscriptions just to export a clean client invoice. Use our free browser-native A4 PDF invoice sheet and full-text ATS resume scanner linked in the description—zero sign-up and zero watermarks."),
        ],
    },
    {
        "id": "EP05",
        "mp4_name": "EP05_Arabic_Short_1080x1920.mp4",
        "thumb_name": "EP05_Editorial_Thumb_1280x720.png",
        "title_ar": "لماذا ينسى الذكاء الاصطناعي كود مشروعك بعد ساعتين؟ حل الذاكرة الدائمة #shorts",
        "funnel_url": "https://payhip.com/b/FHYM2",
        "free_url": "https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/",
        "accent": "#D9381E",
        "badge": "هندسة الوكلاء",
        "thumb_l1": "نسيان الكود والمهام",
        "thumb_l2": "حل الذاكرة الدائمة",
        "thumb_sub": "يعمل مع Claude Code وCursor وAntigravity",
        "scenes": [
            ("أكبر خطأ برمجي", "لماذا يكرر وكيل البرمجة نفس الأخطاء؟", "CONTEXT LOSS", "فقدان الذاكرة بعد ضغط المحادثة الطويلة",
             "أكبر مشكلة تواجه المبرمجين مع وكلاء الذكاء الاصطناعي هي نسيان تفاصيل المشروع وتكرار نفس الأخطاء بعد ضغط المحادثة."),
            ("قاعدة Default-FAIL", "لا تعتبر الميزة مكتملة بدون دليل مادي", "EVIDENCE", "فحص آلي يمنع الادعاءات الوهمية للوكيل",
             "الحل الهندسي المعتمد هو فصل ذاكرة المشروع في ملف مهام خارجي يبدأ بحالة فشل افتراضي ولا يقبل الإنجاز إلا بدليل."),
            ("توليد مجاني", "ولّد ملفات ذاكرة مشروعك في 10 ثوانٍ", "3 ملفات", "متوافقة مع جميع أدوات البرمجة الحديثة",
             "يمكنك الآن توليد ملفات الذاكرة الأساسية لمشروعك مجاناً في متصفحك أو تحميل حزمة الخمسة عشر إطار عمل من الوصف."),
        ],
        "dubs": [
            ("en-US", "en-US-AndrewMultilingualNeural",
             "Why do AI coding agents lose track of your architecture after context compaction? Fix it in 10 seconds with an external Default-FAIL memory ledger. Compile your starter files free via the link in the description."),
        ],
    },
    {
        "id": "EP06",
        "mp4_name": "EP06_Arabic_Short_1080x1920.mp4",
        "thumb_name": "EP06_Editorial_Thumb_1280x720.png",
        "title_ar": "كيف تضاعف طلبات مطعمك أو حجوزات عيادتك بكود QR واحد على واتساب؟ #shorts",
        "funnel_url": "https://payhip.com/b/oNG7X",
        "free_url": "https://loomcraft7575-debug.github.io/3-auto-projects/b2b-studio/",
        "accent": "#141413",
        "badge": "نمو المبيعات",
        "thumb_l1": "منيو وحجز QR فوري",
        "thumb_l2": "0% عمولة تطبيقات",
        "thumb_sub": "طلبات مباشرة إلى واتساب نشاطك التجاري",
        "scenes": [
            ("عمولات التطبيقات", "تطبيقات التوصيل تقتطع حتى 30% من ربحك", "-30% ربح", "خسارة يومية للمطاعم والكافيهات والعيادات",
             "هل تدفع ما يصل إلى ثلاثين بالمئة من أرباح مطعمك لتطبيقات التوصيل، أو تخسر مرضى عيادتك بسبب انشغال خط الهاتف؟"),
            ("كود QR الذكي", "العميل يمسح الكود ويختار الخدمة في ثوانٍ", "0.3 ثانية", "تفتح فوراً بدون تحميل أي تطبيق",
             "باستخدام صفحة حجز خفيفة وكود كيو آر على الطاولة أو الاستقبال، يختار العميل طلبه ويرسله جاهزاً لواتساب مباشرة."),
            ("عاين صفحتك الآن", "جرّب اسم مطعمك أو عيادتك مجاناً", "$0 / شهر", "استضافة مجانية مدى الحياة بلا اشتراك",
             "افتح الرابط في صندوق الوصف واكتب اسم نشاطك التجاري لتجربة صفحتك المخصصة وكود الكيو آر مجاناً الآن."),
        ],
        "dubs": [
            ("en-US", "en-US-AndrewMultilingualNeural",
             "Stop losing 30 percent of restaurant margins to delivery apps or missing clinic calls. Launch a 0.3-second QR menu and WhatsApp booking page with zero monthly fees—test your business live via the description link."),
        ],
    },
]


async def synth_edge_tts(text, voice, out_mp3):
    import edge_tts
    comm = edge_tts.Communicate(text, voice, rate="+6%")
    await comm.save(out_mp3)


def generate_audio_safe(lang_code, voice, text, out_mp3):
    norm = lang_code.strip().lower()
    if norm in FORBIDDEN_LANGS or norm.startswith("he") or norm.startswith("iw"):
        raise ValueError(f"SECURITY BLOCK: Forbidden language '{lang_code}' rejected by zero-Hebrew policy.")

    for attempt in range(3):
        try:
            asyncio.run(synth_edge_tts(text, voice, out_mp3))
            if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1500:
                return True
        except Exception as ex:
            print(f"WARN edge-tts ({voice}) attempt {attempt + 1}: {ex}", flush=True)

    # Resilient fallback to gTTS so cloud builds never fail if Azure WebSocket throttles datacenter IP
    from gtts import gTTS
    short_lang = norm.split("-")[0]
    if short_lang in FORBIDDEN_LANGS:
        raise ValueError("Forbidden language blocked.")
    tts = gTTS(text=text, lang=short_lang)
    tts.save(out_mp3)
    return os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1000


def get_audio_duration(mp3_path):
    out = subprocess.check_output([
        FFPROBE_BIN, "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", mp3_path
    ], text=True).strip()
    return max(2.5, float(out))


def render_html_screenshot(html_str, out_png, width, height):
    tmp_html = out_png + ".html"
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html_str)
    url = "file://" + ("" if tmp_html.startswith("/") else "/") + tmp_html.replace("\\", "/")
    subprocess.run([
        CHROME_BIN, "--headless=new", "--no-sandbox", "--disable-gpu",
        "--disable-dev-shm-usage", "--hide-scrollbars",
        f"--window-size={width},{height}", "--virtual-time-budget=2500",
        f"--screenshot={out_png}", url
    ], check=True)


def build_slide_html(ep, idx, total, tag, headline, stat, stat_lbl, narration):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@600;700&family=IBM+Plex+Sans+Arabic:wght@500;700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:1080px; height:1920px; overflow:hidden;
    background:#F7F6F2; color:#141413;
    font-family:'IBM Plex Sans Arabic', sans-serif;
    padding: 130px 76px 220px;
    display:flex; flex-direction:column; justify-content:space-between;
  }}
  .top-rule {{
    display:flex; justify-content:space-between; align-items:center;
    padding-bottom:28px; border-bottom:3px solid #141413;
  }}
  .brand {{ font-family:'IBM Plex Mono',monospace; font-size:28px; font-weight:700; color:#141413; }}
  .step {{ font-family:'IBM Plex Mono',monospace; font-size:28px; font-weight:700; color:#57554F; }}
  .badge {{
    display:inline-block; background:{ep['accent']}; color:#FFFFFF;
    font-size:32px; font-weight:700; padding:10px 26px; border-radius:6px;
    margin-bottom:34px;
  }}
  h1 {{
    font-size:78px; font-weight:700; line-height:1.22; color:#141413;
    margin-bottom:48px;
  }}
  .instrument-sheet {{
    background:#FFFFFF; border:2.5px solid #141413; border-radius:12px;
    padding:48px 46px; box-shadow: 0 18px 40px rgba(20,20,19,0.07);
  }}
  .stat-val {{
    font-family:'IBM Plex Mono',monospace; font-size:84px; font-weight:700;
    color:{ep['accent']}; direction:ltr; text-align:right; margin-bottom:12px;
  }}
  .stat-lbl {{ font-size:36px; font-weight:700; color:#262522; }}
  .caption-box {{
    background:#141413; color:#FAF9F5; border-radius:12px; padding:42px 44px;
    font-size:40px; font-weight:500; line-height:1.55;
  }}
</style></head><body>
  <div class="top-rule">
    <span class="brand">PAPPER KNOWLEDGE</span>
    <span class="step">0{idx} / 0{total}</span>
  </div>
  <div>
    <span class="badge">{tag}</span>
    <h1>{headline}</h1>
    <div class="instrument-sheet">
      <div class="stat-val">{stat}</div>
      <div class="stat-lbl">{stat_lbl}</div>
    </div>
  </div>
  <div class="caption-box">{narration}</div>
</body></html>"""


def build_thumb_html(ep):
    return f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@800;900&family=IBM+Plex+Mono:wght@700&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:1280px; height:720px; overflow:hidden;
    background:#121211;
    background-image: radial-gradient(rgba(255,255,255,0.07) 1px, transparent 1px);
    background-size: 28px 28px;
    font-family:'Cairo',sans-serif;
    display:flex; flex-direction:column; justify-content:center;
    padding: 64px 76px;
  }}
  .tag {{
    display:inline-block; align-self:flex-start;
    background:{ep['accent']}; color:#FFFFFF;
    font-size:32px; font-weight:800; padding:8px 24px; border-radius:5px; margin-bottom:24px;
  }}
  .l1 {{ font-size:96px; font-weight:900; color:#FAF9F5; line-height:1.08; margin-bottom:10px; }}
  .l2 {{ font-size:106px; font-weight:900; color:#FACC15; line-height:1.06; }}
  .sub {{
    margin-top:30px; padding-top:20px; border-top:2px solid rgba(255,255,255,0.2);
    font-size:34px; font-weight:800; color:#D6D3CD;
  }}
</style></head><body>
  <div class="tag">{ep['badge']}</div>
  <div class="l1">{ep['thumb_l1']}</div>
  <div class="l2">{ep['thumb_l2']}</div>
  <div class="sub">{ep['thumb_sub']}</div>
</body></html>"""


def build_episode(ep):
    ep_work = os.path.join(OUT_DIR, ep["id"])
    os.makedirs(ep_work, exist_ok=True)
    seg_files = []

    for i, (tag, headline, stat, stat_lbl, narration) in enumerate(ep["scenes"], start=1):
        png_p = os.path.join(ep_work, f"s{i}.png")
        mp3_p = os.path.join(ep_work, f"s{i}.mp3")
        seg_p = os.path.join(ep_work, f"seg{i}.mp4")

        render_html_screenshot(build_slide_html(ep, i, len(ep["scenes"]), tag, headline, stat, stat_lbl, narration), png_p, 1080, 1920)
        generate_audio_safe("ar-EG", "ar-EG-ShakirNeural", narration, mp3_p)
        dur = get_audio_duration(mp3_p) + 0.25

        vf = f"scale=1134:2016,crop=1080:1920:'(in_w-out_w)/2':'(in_h-out_h)/2+16*(t/{dur:.2f})',format=yuv420p"
        subprocess.run([
            FFMPEG_BIN, "-y", "-loop", "1", "-i", png_p, "-i", mp3_p,
            "-t", f"{dur:.2f}", "-vf", vf, "-r", "30",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
            "-c:a", "aac", "-b:a", "128k", "-shortest", seg_p
        ], check=True)
        seg_files.append(seg_p)

    concat_txt = os.path.join(ep_work, "concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for sf in seg_files:
            f.write(f"file '{sf}'\n")

    final_mp4 = os.path.join(OUT_DIR, ep["mp4_name"])
    subprocess.run([
        FFMPEG_BIN, "-y", "-f", "concat", "-safe", "0", "-i", concat_txt,
        "-c", "copy", "-movflags", "+faststart", final_mp4
    ], check=True)

    final_thumb = os.path.join(OUT_DIR, ep["thumb_name"])
    render_html_screenshot(build_thumb_html(ep), final_thumb, 1280, 720)

    dub_assets = []
    for lang_code, voice, text in ep["dubs"]:
        dub_name = f"{ep['id']}_Dub_{lang_code}.mp3"
        dub_p = os.path.join(OUT_DIR, dub_name)
        generate_audio_safe(lang_code, voice, text, dub_p)
        dub_assets.append(dub_p)

    print(f"CLOUD_RENDER_OK: {ep['mp4_name']} ({os.path.getsize(final_mp4)} bytes) + {len(dub_assets)} dubs", flush=True)
    return [final_mp4, final_thumb] + dub_assets


def main():
    release_tag = "cloud-youtube-v1"
    repo = os.environ.get("GITHUB_REPOSITORY", "loomcraft7575-debug/3-auto-projects")
    base_dl = f"https://github.com/{repo}/releases/download/{release_tag}"
    batch_mode = os.environ.get("YT_BATCH", "batch1").strip().lower()
    active_eps = BATCH2_EPISODES if batch_mode == "batch2" else EPISODES

    all_assets = []
    manifest_eps = []
    for ep in active_eps:
        built = build_episode(ep)
        all_assets.extend(built)
        manifest_eps.append({
            "episode_id": ep["id"],
            "title_ar": ep["title_ar"],
            "cloud_mp4_url": f"{base_dl}/{ep['mp4_name']}",
            "cloud_thumbnail_url": f"{base_dl}/{ep['thumb_name']}",
            "dubbed_tracks_urls": [f"{base_dl}/{ep['id']}_Dub_{lc}.mp3" for lc, _, _ in ep["dubs"]],
            "hebrew_excluded": True,
            "local_bandwidth_used_mb": 0.0,
            "funnel_checkout_url": ep["funnel_url"],
            "free_tool_url": ep["free_url"],
        })

    manifest = {
        "release_tag": release_tag,
        "rendered_in_cloud_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "local_internet_consumed_bytes": 0,
        "youtube_channel_id": "UC4Q0FTn-ZfQ4mgU0md0C3cw",
        "episodes": manifest_eps,
    }
    manifest_path = os.path.join(ROOT, "docs", "data", "cloud_youtube_releases.json")
    os.makedirs(os.path.dirname(manifest_path), exist_ok=True)
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    # Export asset list for GitHub Release upload step
    list_file = os.path.join(OUT_DIR, "ASSETS_LIST.txt")
    with open(list_file, "w", encoding="utf-8") as f:
        for a in all_assets:
            f.write(a + "\n")
    print("ALL_CLOUD_ASSETS_READY:", len(all_assets), flush=True)


if __name__ == "__main__":
    main()
