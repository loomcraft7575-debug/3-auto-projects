#!/usr/bin/env python3
"""
04_YouTube_Arabic_Global_Studio — Automated Flywheel Production for Episodes 02 & 03
Produces two complete Arabic + 6-Language Global YouTube Shorts & Thumbnail Packages:
  - Episode 02 (ep02_ats_resume_trap): Fuels Project 3 ($0 Free Starter Kit -> $7 CareerPulse Bundle w/ LAUNCH20)
  - Episode 03 (ep03_whatsapp_clinic_funnel): Fuels Project 1 (Free B2B Live Previewer -> $20 SpeedLead B2B Kit w/ LAUNCH20)

Hardware-tuned for Windows 10 (i3-5005U, 4GB RAM):
  - Isolated Chrome headless profile without spaces in scratch
  - Fast multi-threaded FFmpeg scale+crop 2.5D motion + -preset ultrafast (NEVER slow zoompan)
  - STRICT HARDCODED EXCLUSION OF HEBREW ('he', 'iw', 'he-il') across all audio & text
"""
import concurrent.futures
import json
import os
import shutil
import subprocess

STUDIO_DIR = os.path.dirname(os.path.abspath(__file__))
SCRATCH_ROOT = r"C:\Users\Ahmed\.gemini\antigravity\brain\b602d7b8-135f-4942-8686-6e45745e9589\scratch"
CHROME_PROF_DIR = os.path.join(SCRATCH_ROOT, "chrome_ep23")

UV_EXE = r"C:\Users\Ahmed\.local\bin\uv.exe"
FFMPEG_EXE = r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
FFPROBE_EXE = FFMPEG_EXE.replace("ffmpeg.exe", "ffprobe.exe")
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# STRICT OWNER RULE: Never generate any Hebrew ('he', 'iw', 'he-IL') audio or text anywhere
FORBIDDEN_LANGS = {"he", "iw", "he-il"}


def enforce_language_policy(lang_code: str, text_payload: str = "") -> None:
    norm = lang_code.strip().lower()
    if norm in FORBIDDEN_LANGS or norm.startswith("he") or norm.startswith("iw") or "hebrew" in norm:
        raise ValueError(f"STRICT_POLICY_BLOCK: Forbidden language code '{lang_code}' detected!")
    for ch in text_payload:
        if "\u0590" <= ch <= "\u05FF":
            raise ValueError("STRICT_POLICY_BLOCK: Forbidden Hebrew Unicode character detected in script payload!")


EPISODES = [
    {
        "ep_id": "EP02",
        "slug": "ep02_ats_resume_trap",
        "topic": "لماذا ترفض روبوتات الشركات 75% من السير الذاتية في 6 ثوانٍ؟ (وكيف تتخطى فلتر ATS مجاناً)",
        "style_theme": {
            "bg_grad": "radial-gradient(circle at 20% 18%, #2a1230 0%, #090d1a 56%, #03060c 100%)",
            "grid_rgba": "rgba(56,189,248,0.07)",
            "pill_bg": "rgba(244,63,94,0.16)",
            "pill_border": "rgba(251,113,133,0.5)",
            "pill_text": "#fda4af",
            "card_border": "#38bdf8",
            "card_glow": "rgba(56,189,248,0.20)",
            "sub_border": "#e11d48",
            "accent_bar": "#facc15",
        },
        "scenes_ar": [
            {
                "tag": "تحقيق اقتصاد الوظائف • فلتر ATS",
                "headline": "لماذا ترفض الشركات <span class='red'>75% من السير الذاتية</span> في 6 ثوانٍ؟",
                "stat": "75% استبعاد",
                "stat_lbl": "تُرفض آلياً قبل أن يقرأها موظف موارد بشرية واحد",
                "visual_html": """
                  <div class="mini-meter">
                    <div class="meter-row"><span class="m-lbl">مرفوض آلياً (ATS)</span><span class="m-val red">75%</span></div>
                    <div class="meter-track"><div class="meter-fill-red" style="width:75%"></div></div>
                    <div class="meter-row" style="margin-top:14px;"><span class="m-lbl">تصل لمدير التوظيف</span><span class="m-val grn">25%</span></div>
                    <div class="meter-track"><div class="meter-fill-grn" style="width:25%"></div></div>
                  </div>
                """,
                "caption": "3 من كل 4 سير ذاتية تُستبعد آلياً في 6 ثوانٍ فقط قبل أن يراها أي إنسان!",
                "narration": "هل تساءلت لماذا لا ترد الشركات؟ خمسةٌ وسبعون بالمئة من السير الذاتية ترفضها روبوتات التوظيف آلياً في ست ثوانٍ فقط!",
            },
            {
                "tag": "الفخ التقني المخفي في ملفات PDF",
                "headline": "القوالب المزخرفة ذات العمودين <span class='red'>تُعمي روبوت الفرز!</span>",
                "stat": "0% قراءة",
                "stat_lbl": "الجداول والأعمدة المزدوجة تحوّل خبرتك لرموز مبعثرة",
                "visual_html": """
                  <div class="compare-grid">
                    <div class="cmp-box bad">❌ عمودان وجداول وأيقونات<br><span>قراءة مشوّهة = رفض فوري</span></div>
                    <div class="cmp-box good">✅ هيكل خطي أحادي قياسي<br><span>قراءة برمجية 100%</span></div>
                  </div>
                """,
                "caption": "التصاميم المزدوجة والجداول تجعل خوارزمية ATS تقرأ مهاراتك كحروف مقطعة!",
                "narration": "السبب ليس ضعف خبرتك، بل القوالب المزخرفة ذات العمودين والجداول التي تُعمي نظام الفرز الآلي فيصنفك فوراً كغير مؤهل.",
            },
            {
                "tag": "شفرة التخطي في الشركات الكبرى",
                "headline": "المعادلة الثلاثية: <span class='acc'>قالب نظيف + كلمات مفتاحية + أرقام</span>",
                "stat": "+340% قبول",
                "stat_lbl": "قفزة في دعوات المقابلات عند مطابقة الوصف الوظيفي",
                "visual_html": """
                  <div class="pillars">
                    <div class="p-item">1️⃣ تنسيق أحادي نظيف قابل للفرز البرمجي</div>
                    <div class="p-item">2️⃣ مطابقة الكلمات المفتاحية لإعلان الوظيفة</div>
                    <div class="p-item">3️⃣ صياغة الخبرات بأرقام ونتائج ملموسة</div>
                  </div>
                """,
                "caption": "هيكل هندسي نظيف مع كلمات مفتاحية مطابقة يضاعف فرص وصولك للمقابلة 3 مرات.",
                "narration": "الحل الذكي يعتمد على ثلاث قواعد: قالب أحادي نظيف برمجياً، ومطابقة الكلمات المفتاحية للإعلان الوظيفي، وصياغة إنجازاتك بأرقام دقيقة.",
            },
            {
                "tag": "الأدوات المجانية في الوصف وأول تعليق",
                "headline": "افحص سيرتك وحمّل قالب <span class='grn'>ATS القياسي بـ 0$ الآن!</span>",
                "stat": "$0.00 مجاناً",
                "stat_lbl": "فاحص مباشر + قالب 0$ + حزمة الـ 12 قالباً بكود LAUNCH20",
                "visual_html": """
                  <div class="cta-box">
                    <div class="cta-step">🎁 الخطوة 1: القالب التمهيدي المجاني ($0) + الفاحص الحي</div>
                    <div class="cta-step gold">🚀 الخطوة 2: حزمة الـ 12 قالباً بخصم 20% (LAUNCH20)</div>
                  </div>
                """,
                "caption": "جرّب فاحص السيرة المجاني وحمّل قالب ATS بـ 0$ من الرابط في الوصف وأول تعليق!",
                "narration": "تركنا لك في الوصف وأول تعليق فاحص السيرة الذاتية المجاني مع قالب تمهيدي بصفر دولار وكود خصم عشرين بالمئة. جربه الآن!",
            },
        ],
        "dub_tracks": [
            (
                "en-US",
                "English (US/Global High-RPM)",
                "en-US-AndrewMultilingualNeural",
                "Did you know corporate ATS bots automatically reject seventy-five percent of resumes in just six seconds before a human ever sees them? "
                "The biggest trap isn't your experience—it's fancy two-column templates, tables, and icons that scramble automated parsers. "
                "To beat the filter, you need three things: a clean single-column parser-safe layout, exact job-description keywords, and quantified impact metrics. "
                "Test your resume right now with our free live ATS scanner and grab our zero-dollar starter template in the description and pinned comment, plus twenty percent off the twelve-template master bundle with code LAUNCH20!",
            ),
            (
                "de-DE",
                "German / الألمانية (High-RPM)",
                "de-DE-ConradNeural",
                "Wussten Sie, dass Bewerbungsroboter fünfundsiebzig Prozent aller Lebensläufe in nur sechs Sekunden automatisch aussortieren, bevor ein Mensch sie liest? "
                "Die größte Falle sind zweispaltige Design-Vorlagen und Tabellen, die das ATS-System nicht richtig lesen kann. "
                "Die Lösung: ein klares einspaltiges Format, exakte Schlüsselwörter aus der Stellenanzeige und messbare Erfolge. "
                "Testen Sie Ihren Lebenslauf jetzt kostenlos mit unserem Live-Scanner und sichern Sie sich die kostenlose Null-Dollar-Vorlage sowie zwanzig Prozent Rabatt mit dem Code LAUNCH20 in der Beschreibung!",
            ),
            (
                "fr-FR",
                "French / الفرنسية (High-RPM)",
                "fr-FR-HenriNeural",
                "Saviez-vous que les robots de recrutement ATS rejettent automatiquement soixante-quinze pour cent des CV en six secondes avant même qu'un recruteur ne les voie ? "
                "Le piège, ce sont les modèles à deux colonnes et les tableaux qui brouillent la lecture algorithmique. "
                "La solution repose sur une structure linéaire propre, les mots-clés exacts de l'offre et des résultats chiffrés. "
                "Testez votre CV gratuitement avec notre scanner en direct et téléchargez le modèle gratuit à zéro dollar dans la description, avec vingt pour cent de réduction grâce au code LAUNCH20 !",
            ),
            (
                "es-ES",
                "Spanish / الإسبانية (Global Reach)",
                "es-ES-AlvaroNeural",
                "¿Sabías que los robots de contratación ATS rechazan automáticamente el setenta y cinco por ciento de los currículums en solo seis segundos antes de que los vea un humano? "
                "La trampa no es tu experiencia, sino las plantillas de dos columnas y tablas que confunden al algoritmo. "
                "La clave para superar el filtro es un formato limpio de una columna, palabras clave exactas del puesto y logros medibles. "
                "Prueba gratis nuestro escáner ATS en vivo y descarga la plantilla inicial a cero dólares en la descripción y comentario fijado, más un veinte por ciento de descuento con el código LAUNCH20.",
            ),
            (
                "ja-JP",
                "Japanese / اليابانية (Tier-1 RPM)",
                "ja-JP-KeitaNeural",
                "企業の採用ロボットATSが、履歴書の75パーセントをわずか6秒で自動不採用にしていることをご存知ですか？最大の原因は経験不足ではなく、2段組みや表を使った装飾テンプレートが自動読み取りを妨げることです。突破の鍵は、シンプルな1カラム構造、求人票のキーワード一致、そして数値化された実績です。概要欄と固定コメントから無料のライブATSスキャナーと0ドルの無料テンプレートを今すぐ試し、コードLAUNCH20で完全版バンドルの20パーセント割引を手に入れてください。",
            ),
            (
                "pt-BR",
                "Portuguese / البرتغالية (Global Growth)",
                "pt-BR-AntonioNeural",
                "Você sabia que os robôs de recrutamento ATS rejeitam automaticamente setenta e cinco por cento dos currículos em apenas seis segundos antes que um recrutador os veja? "
                "A armadilha são os modelos de duas colunas e tabelas que embaralham a leitura do sistema. "
                "Para passar pelo filtro, use um layout limpo de coluna única, palavras-chave exatas da vaga e resultados em números. "
                "Teste seu currículo agora no scanner gratuito e baixe o modelo inicial por zero dólares no link da descrição, com vinte por cento de desconto no pacote completo usando o cupom LAUNCH20!",
            ),
        ],
        "upload_packet_text": """================================================================================
حزمة النشر والتحويل المباشر — الحلقة 02 (EP02: فخ السير الذاتية وفلتر ATS)
الهدف البيعي: تغذية قمع المبيعات ثنائي الخطوات (Project 3 — CareerPulse ATS Micro-Funnel)
السياسة اللغوية: عربي أساسي + 6 لغات عالمية عالية العائد (استثناء كامل 100% للغة العبرية)
================================================================================

[العناوين المقترحة لليوتيوب شورتس والفيديو — High-CTR Arabic Titles]:
1. لماذا ترفض روبوتات الشركات 75% من السير الذاتية في 6 ثوانٍ؟ (وكيف تتخطى فلتر ATS مجاناً)
2. مقبرة السير الذاتية؟! خطأ واحد في ملف الـ PDF يجعل روبوت التوظيف يرفضك فوراً!
3. اجتز فلتر التوظيف ATS في 10 ثوانٍ — افحص سيرتك وحمّل القالب القياسي بـ 0$ مجاناً!

[العناوين المترجمة لمسارات الدبلجة العالمية — Multi-Language Track Titles]:
- [en-US]: Why Corporate ATS Bots Reject 75% of Resumes in 6 Seconds (Free ATS Scanner & $0 Template)
- [de-DE]: Warum ATS-Roboter 75% aller Lebensläufe in 6 Sekunden ablehnen (Kostenloser ATS-Scanner)
- [fr-FR]: Pourquoi les robots ATS rejettent 75% des CV en 6 secondes (Scanner Gratuit & Modèle 0$)
- [es-ES]: Por qué los robots ATS rechazan el 75% de los CV en 6 segundos (Escáner Gratis + Plantilla $0)
- [ja-JP]: なぜ企業の採用AI（ATS）は履歴書の75%を6秒で落とすのか？（無料スキャナー＆0ドルテンプレート）
- [pt-BR]: Por que os robôs ATS rejeitam 75% dos currículos em 6 segundos (Scanner Grátis + Modelo $0)

--------------------------------------------------------------------------------
[صندوق الوصف الجاهز للنسخ — YOUTUBE DESCRIPTION]:
هل ترسل عشرات السير الذاتية يومياً دون أي رد؟
الحقيقة الصادمة في اقتصاد التوظيف الحديث أن 75% من السير الذاتية يتم استبعادها آلياً بواسطة أنظمة الفرز (ATS) في 6 ثوانٍ فقط بسبب أخطاء التنسيق المزدوج والجداول ونقص الكلمات المفتاحية!

جهزنا لك نظام التخطي الكامل مجاناً لتبدأ اليوم:

🎁 1. حمّل قالب السيرة الذاتية القياسي المتوافق مع ATS مجاناً (0$ Starter Kit):
https://payhip.com/b/6E3dC

⚡ 2. افحص سيرتك الذاتية الآن مجاناً عبر الفاحص الحي في المتصفح (بدون تسجيل):
https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/

🚀 3. الترقية الاحترافية الكاملة — حزمة الـ 12 قالباً الذهبية (CareerPulse 12-Template Master Bundle - $7):
https://payhip.com/b/NSgyG
🔥 استخدم كود الخصم (LAUNCH20) للحصول على خصم فوري 20%!

---
🌐 Global Viewers (EN / DE / FR / ES / JA / PT):
1) Free $0 ATS Starter Resume Kit: https://payhip.com/b/6E3dC
2) Free Live Browser ATS Resume Scanner: https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/
3) Full 12-Template CareerPulse Master Bundle ($7 — Use Coupon LAUNCH20 for 20% OFF): https://payhip.com/b/NSgyG

#السيرة_الذاتية #توظيف #وظائف #ATS #سيرة_ذاتية #عمل_حر #CareerTips #ResumeTips #JobSearch

--------------------------------------------------------------------------------
[التعليق المثبت الجاهز لتحقيق أعلى نسبة نقر — PINNED COMMENT]:
🎁 ابدأ من هنا مجاناً قبل إرسال سيرتك الذاتية القادمة:
1️⃣ القالب التمهيدي المجاني المتوافق مع روبوتات التوظيف (0$): https://payhip.com/b/6E3dC
2️⃣ فاحص السيرة الذاتية الحي والمباشر (مجاناً): https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/
3️⃣ حزمة الـ 12 قالباً الاحترافية الكاملة ($7 فقط — خصم 20% بكود LAUNCH20): https://payhip.com/b/NSgyG

--------------------------------------------------------------------------------
[الكلمات الدلالية — YOUTUBE SEO TAGS]:
السيرة الذاتية, نظام ATS, تخطي فلتر ATS, قالب سيرة ذاتية ATS مجانا, فحص السيرة الذاتية, لماذا ترفض الشركات السيرة الذاتية, وظائف, مقابلة عمل, كتابة CV احترافي, المخبر الاقتصادي وظائف, ATS resume template, ATS resume scanner, beat ATS filter, resume rejected in 6 seconds, career engine
""",
    },
    {
        "ep_id": "EP03",
        "slug": "ep03_whatsapp_clinic_funnel",
        "topic": "لماذا تخسر العيادات والمطاعم 80% من عملاء الموبايل؟ (سر حجوزات الـ 15 ثانية بدون عمولات)",
        "style_theme": {
            "bg_grad": "radial-gradient(circle at 22% 18%, #072922 0%, #070c17 56%, #03050a 100%)",
            "grid_rgba": "rgba(52,211,153,0.07)",
            "pill_bg": "rgba(250,204,21,0.15)",
            "pill_border": "rgba(250,204,21,0.5)",
            "pill_text": "#fde047",
            "card_border": "#34d399",
            "card_glow": "rgba(52,211,153,0.20)",
            "sub_border": "#10b981",
            "accent_bar": "#facc15",
        },
        "scenes_ar": [
            {
                "tag": "تشريح اقتصاد الأعمال • العيادات والمطاعم",
                "headline": "لماذا تخسر العيادات والمطاعم <span class='red'>80% من عملاء الموبايل؟</span>",
                "stat": "80% خسارة",
                "stat_lbl": "زوار يخرجون من الإعلان قبل إتمام الحجز أو الطلب",
                "visual_html": """
                  <div class="mini-meter">
                    <div class="meter-row"><span class="m-lbl">زوار يغادرون بسبب البطء</span><span class="m-val red">80%</span></div>
                    <div class="meter-track"><div class="meter-fill-red" style="width:80%"></div></div>
                    <div class="meter-row" style="margin-top:14px;"><span class="m-lbl">يكملون الحجز التقليدي</span><span class="m-val grn">20%</span></div>
                    <div class="meter-track"><div class="meter-fill-grn" style="width:20%"></div></div>
                  </div>
                """,
                "caption": "أصحاب المشاريع يدفعون آلاف الدولارات للإعلانات ثم يخسرون 80% من الزبائن في آخر ثانية!",
                "narration": "هل تعلم لماذا تدفع العيادات والمطاعم آلاف الدولارات على الإعلانات ثم تخسر ثمانين بالمئة من عملاء الموبايل قبل الحجز؟",
            },
            {
                "tag": "نزيف الأرباح المزدوج في السوق المحلي",
                "headline": "مواقع بطيئة معقدة.. أو تطبيقات تلتهم <span class='red'>30% عمولة!</span>",
                "stat": "30% استقطاع",
                "stat_lbl": "عمولات تطبيقات الوساطة + هروب العميل بعد 3 ثوانٍ انتظار",
                "visual_html": """
                  <div class="compare-grid">
                    <div class="cmp-box bad">⏳ موقع تقليدي بطيء<br><span>استمارات طويلة = هروب الزبون</span></div>
                    <div class="cmp-box bad">💸 تطبيقات الوساطة<br><span>عمولة 15% إلى 30% من ربحك</span></div>
                  </div>
                """,
                "caption": "عميل الموبايل لا ينتظر أكثر من 3 ثوانٍ، وتطبيقات الوساطة تقتطع ثلث أرباحك!",
                "narration": "الفخ المزدوج هو مواقع بطيئة تجبر الزبون على استمارات مملة، أو تطبيقات وساطة تلتهم ثلاثين بالمئة عمولة من أرباحك.",
            },
            {
                "tag": "هندسة التحويل السريع بدون عمولات",
                "headline": "واجهة فائقة السرعة + <span class='grn'>حجز واتساب في 15 ثانية!</span>",
                "stat": "0% عمولات",
                "stat_lbl": "رسالة حجز جاهزة تصل لواتساب مشروعك بمسحة QR واحدة",
                "visual_html": """
                  <div class="pillars">
                    <div class="p-item">⚡ تفتح على الموبايل في أقل من ثانية واحدة</div>
                    <div class="p-item">🎯 يختار العميل الخدمة أو الموعد بضغطة زر</div>
                    <div class="p-item">💬 تصل تفاصيل الحجز جاهزة إلى واتساب مباشرة</div>
                  </div>
                """,
                "caption": "نظام SpeedLead يحوّل زائر الإعلان أو مسحة QR إلى رسالة حجز واتساب جاهزة في 15 ثانية!",
                "narration": "الحل هو نظام الحجز المباشر في خمس عشرة ثانية: صفحة فائقة السرعة وكود كيو آر يرسلان الطلب جاهزاً لواتساب بدون عمولات.",
            },
            {
                "tag": "المعاينة الحية المجانية في صندوق الوصف",
                "headline": "عاين صفحة مشروعك مجاناً واحصل على <span class='acc'>حزمة الـ 5 قوالب!</span>",
                "stat": "خصم 20%",
                "stat_lbl": "استوديو معاينة مجاني + حزمة SpeedLead بكود LAUNCH20",
                "visual_html": """
                  <div class="cta-box">
                    <div class="cta-step">🏢 الخطوة 1: جرّب المعاينة الحية مجاناً في المتصفح</div>
                    <div class="cta-step gold">🔥 الخطوة 2: حزمة الـ 5 قوالب الجاهزة بكود LAUNCH20</div>
                  </div>
                """,
                "caption": "جرّب الاستوديو الحي مجاناً وحمّل حزمة الـ 5 قوالب للعيادات والمطاعم من الوصف وأول تعليق!",
                "narration": "عاين واجهة مشروعك مجاناً الآن عبر الاستوديو التفاعلي في الوصف وأول تعليق، واحصل على حزمة القوالب الخمسة الجاهزة بخصم عشرين بالمئة!",
            },
        ],
        "dub_tracks": [
            (
                "en-US",
                "English (US/Global High-RPM)",
                "en-US-AndrewMultilingualNeural",
                "Why do clinics, salons, and restaurants spend thousands on mobile ads only to lose eighty percent of customers before they book? "
                "They are caught in a double profit trap: slow websites with tedious forms that mobile users abandon in three seconds, or third-party apps taking up to thirty percent commission on every order. "
                "The smarter solution is a fifteen-second direct WhatsApp micro-funnel: an instant mobile page and QR code that send pre-filled bookings straight to your WhatsApp with zero commission. "
                "Preview your live business funnel for free right now in the description and pinned comment, and grab the five-template SpeedLead B2B kit with twenty percent off using coupon LAUNCH20!",
            ),
            (
                "de-DE",
                "German / الألمانية (High-RPM)",
                "de-DE-ConradNeural",
                "Warum verlieren Kliniken, Praxen und Restaurants achtzig Prozent ihrer mobilen Kunden noch vor der Buchung? "
                "Der Grund ist eine doppelte Gewinnfalle: langsame Webseiten mit langen Formularen oder Plattformen, die bis zu dreißig Prozent Provision kassieren. "
                "Die Lösung ist ein direkter Fünfzehn-Sekunden-WhatsApp-Funnel: eine blitzschnelle mobile Seite mit QR-Code, die fertige Buchungen ohne Provision direkt an Ihr WhatsApp sendet. "
                "Testen Sie die kostenlose Live-Vorschau in der Videobeschreibung und sichern Sie sich das Fünf-Vorlagen-Paket mit zwanzig Prozent Rabatt über den Code LAUNCH20!",
            ),
            (
                "fr-FR",
                "French / الفرنسية (High-RPM)",
                "fr-FR-HenriNeural",
                "Pourquoi les cliniques et les restaurants perdent-ils quatre-vingts pour cent de leurs clients mobiles avant même la réservation ? "
                "À cause d'un double piège : des sites lents aux formulaires interminables, ou des applications intermédiaires qui prélèvent jusqu'à trente pour cent de commission. "
                "La solution est un tunnel direct sur WhatsApp en quinze secondes : une page mobile ultra-rapide et un code QR qui envoient la réservation prête directement sur WhatsApp sans aucune commission. "
                "Essayez l'aperçu gratuit en direct dans la description et obtenez le pack de cinq modèles prêts à l'emploi avec vingt pour cent de réduction grâce au code LAUNCH20 !",
            ),
            (
                "es-ES",
                "Spanish / الإسبانية (Global Reach)",
                "es-ES-AlvaroNeural",
                "¿Por qué las clínicas y restaurantes pierden el ochenta por ciento de los clientes móviles antes de completar una reserva? "
                "Están atrapados entre sitios web lentos con formularios eternos y aplicaciones intermediarias que cobran hasta un treinta por ciento de comisión. "
                "La solución es el embudo directo a WhatsApp en quince segundos: una página móvil ultrarrápida con código QR que envía la reserva lista directo a tu WhatsApp sin comisiones. "
                "Prueba gratis el estudio interactivo en la descripción y comentario fijado, y obtén el paquete de cinco plantillas con veinte por ciento de descuento usando el cupón LAUNCH20.",
            ),
            (
                "ja-JP",
                "Japanese / اليابانية (Tier-1 RPM)",
                "ja-JP-KeitaNeural",
                "なぜクリニックや飲食店は高い広告費を払っても、スマホ客の80パーセントを予約前に逃してしまうのでしょうか？原因は、入力が面倒で遅い従来サイトと、最大30パーセントの手数料を取る仲介アプリの二重の罠です。解決策は手数料ゼロの15秒WhatsApp直結ファネルです。超高速モバイルページとQRコードで予約内容を即座に送信できます。概要欄と固定コメントの無料ライブプレビューを今すぐ試し、クーポンLAUNCH20で5種テンプレートキットを20パーセント割引で手に入れてください。",
            ),
            (
                "pt-BR",
                "Portuguese / البرتغالية (Global Growth)",
                "pt-BR-AntonioNeural",
                "Por que clínicas e restaurantes perdem oitenta por cento dos clientes no celular antes mesmo do agendamento? "
                "Eles caem em uma armadilha dupla: sites lentos com formulários longos ou aplicativos que cobram até trinta por cento de comissão por pedido. "
                "A solução inteligente é o funil direto no WhatsApp em quinze segundos: uma página ultrarrápida com QR Code que envia o pedido pronto direto para o seu WhatsApp com zero comissão. "
                "Teste a prévia ao vivo gratuita no link da descrição e garanta o kit com cinco modelos prontos usando o cupom LAUNCH20 para vinte por cento de desconto!",
            ),
        ],
        "upload_packet_text": """================================================================================
حزمة النشر والتحويل المباشر — الحلقة 03 (EP03: تسرب عملاء الموبايل وحجز واتساب في 15 ثانية)
الهدف البيعي: تغذية مشروع قوالب الأعمال السريعة (Project 1 — $20 SpeedLead B2B Kit & Setup)
السياسة اللغوية: عربي أساسي + 6 لغات عالمية عالية العائد (استثناء كامل 100% للغة العبرية)
================================================================================

[العناوين المقترحة لليوتيوب شورتس والفيديو — High-CTR Arabic Titles]:
1. لماذا تخسر العيادات والمطاعم 80% من عملاء الموبايل؟ (سر حجوزات الـ 15 ثانية بدون عمولات)
2. وداعاً للمواقع البطيئة وتطبيقات الـ 30% عمولة! كيف تضاعف حجوزات واتساب في ثانية؟
3. الخطأ المخفي الذي يحرق ميزانية إعلانات العيادات والمطاعم — وحل الحجز المباشر عبر QR وواتساب!

[العناوين المترجمة لمسارات الدبلجة العالمية — Multi-Language Track Titles]:
- [en-US]: Why Clinics & Restaurants Lose 80% of Mobile Leads (The 15-Second 0%-Commission WhatsApp Funnel)
- [de-DE]: Warum Kliniken & Restaurants 80% der mobilen Kunden verlieren (15-Sekunden WhatsApp-Buchungssystem)
- [fr-FR]: Pourquoi les cliniques et restaurants perdent 80% des clients mobiles (Tunnel WhatsApp en 15s sans commission)
- [es-ES]: Por qué Clínicas y Restaurantes pierden el 80% de clientes móviles (Reservas por WhatsApp en 15 segundos)
- [ja-JP]: なぜクリニックや飲食店はスマホ客の80%を逃すのか？（手数料0%・15秒WhatsApp予約システムの秘密）
- [pt-BR]: Por que Clínicas e Restaurantes perdem 80% dos clientes no celular (Agendamento WhatsApp em 15 segundos)

--------------------------------------------------------------------------------
[صندوق الوصف الجاهز للنسخ — YOUTUBE DESCRIPTION]:
هل تدفع على إعلانات إنستغرام وتيك توك وجوجل لعيادتك أو مطعمك أو مركزك الخدمي ثم تتفاجأ بقلة الحجوزات الفعلية؟
الإحصائيات الرقمية تكشف أن 80% من زوار الموبايل يغادرون الصفحات البطيئة خلال 3 ثوانٍ، بينما تقتطع تطبيقات الوساطة ما يصل إلى 30% من أرباحك!

الحل العملي الجاهز بدون اشتراكات شهرية أو عمولات:

⚡ 1. جرّب المعاينة الحية المجانية لصفحة مشروعك الآن (B2B SpeedLead Live Studio):
https://loomcraft7575-debug.github.io/3-auto-projects/b2b-studio/

🏢 2. احصل على حزمة القوالب الخمسة الجاهزة للعيادات والمطاعم والشركات + دليل الربط السريع ($20 SpeedLead 5-Template Kit & Setup):
https://payhip.com/b/oNG7X
🔥 استخدم كود الخصم (LAUNCH20) للحصول على خصم فوري 20%!

مميزات الحزمة:
✅ فتح فوري في أقل من ثانية على جميع الهواتف
✅ تحويل الزائر إلى رسالة واتساب مجهزة بالخدمة والموعد في 15 ثانية
✅ مولد كود QR جاهز للطباعة على الطاولات والاستقبال
✅ 0% عمولات وساطة — الأرباح والعملاء ملكك بالكامل!

---
🌐 Global Business Owners & Agencies (EN / DE / FR / ES / JA / PT):
1) Free Live Interactive B2B Funnel Previewer: https://loomcraft7575-debug.github.io/3-auto-projects/b2b-studio/
2) SpeedLead 5-Template B2B WhatsApp Funnel Kit & Setup ($20 — Use Coupon LAUNCH20 for 20% OFF): https://payhip.com/b/oNG7X

#تسويق_رقمي #عيادات #مطاعم #ريادة_أعمال #واتساب_بيزنس #مشاريع #اقتصاد_الكوكب #B2BMarketing #WhatsAppFunnel #LocalBusiness

--------------------------------------------------------------------------------
[التعليق المثبت الجاهز لتحقيق أعلى نسبة نقر — PINNED COMMENT]:
🚀 عاين صفحة الحجز الفوري لعيادتك أو مطعمك أو شركتك مجاناً الآن:
1️⃣ الاستوديو التفاعلي الحي للمعاينة المجانية: https://loomcraft7575-debug.github.io/3-auto-projects/b2b-studio/
2️⃣ حزمة الـ 5 قوالب الاحترافية الجاهزة للتركيب الفوري ($20 — خصم 20% بكود LAUNCH20): https://payhip.com/b/oNG7X

--------------------------------------------------------------------------------
[الكلمات الدلالية — YOUTUBE SEO TAGS]:
تسويق العيادات, تسويق المطاعم, زيادة حجوزات العيادة, صفحة هبوط واتساب, حجز مواعيد واتساب, كود QR للمطاعم, تقليل عمولة تطبيقات التوصيل, خسارة عملاء الموبايل, استوديو صفحات الهبوط, SpeedLead B2B, WhatsApp booking funnel, clinic marketing funnel, restaurant QR menu WhatsApp, local business lead generation
""",
    },
]


def run_tts(voice: str, text: str, out_mp3: str, rate: str = "+4%", force: bool = False) -> None:
    os.makedirs(os.path.dirname(out_mp3), exist_ok=True)
    if not force and os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 2000:
        return
    cmd = [
        UV_EXE,
        "tool",
        "run",
        "--from",
        "edge-tts",
        "edge-tts",
        "--voice",
        voice,
        f"--rate={rate}",
        "--text",
        text,
        "--write-media",
        out_mp3,
    ]
    for attempt in range(3):
        try:
            subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1500:
                return
        except Exception:
            if attempt == 2:
                raise


def get_media_duration(path: str) -> float:
    out = subprocess.check_output(
        [
            FFPROBE_EXE,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            path,
        ],
        text=True,
    ).strip()
    return float(out)


def chrome_render_html(html_content: str, out_png: str, width: int, height: int, tag: str) -> None:
    """Render HTML to PNG in space-free SCRATCH_ROOT using isolated chrome_ep23 profile, then move to destination."""
    os.makedirs(SCRATCH_ROOT, exist_ok=True)
    os.makedirs(CHROME_PROF_DIR, exist_ok=True)
    tmp_html = os.path.join(SCRATCH_ROOT, f"ep23_{tag}.html")
    tmp_png = os.path.join(SCRATCH_ROOT, f"ep23_{tag}.png")
    with open(tmp_html, "w", encoding="utf-8") as f:
        f.write(html_content)
    if os.path.exists(tmp_png):
        os.remove(tmp_png)
    uri = "file:///" + tmp_html.replace("\\", "/")
    subprocess.check_call(
        [
            CHROME_EXE,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--user-data-dir={CHROME_PROF_DIR}",
            f"--window-size={width},{height}",
            f"--screenshot={tmp_png}",
            uri,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    if os.path.exists(out_png):
        os.remove(out_png)
    shutil.move(tmp_png, out_png)
    if os.path.exists(tmp_html):
        os.remove(tmp_html)


def build_scene_html(scene: dict, theme: dict, idx: int, total: int) -> str:
    pct = int(((idx + 1) / total) * 100)
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:1080px; height:1920px; overflow:hidden;
    font-family:'Segoe UI',Tahoma,Arial,sans-serif;
    background:{theme['bg_grad']};
    color:#f8fafc; padding:115px 64px 135px 64px;
    display:flex; flex-direction:column; justify-content:space-between;
    position:relative;
  }}
  .grid-bg {{
    position:absolute; inset:0;
    background-image: linear-gradient({theme['grid_rgba']} 1px, transparent 1px),
                      linear-gradient(90deg, {theme['grid_rgba']} 1px, transparent 1px);
    background-size: 56px 56px;
    z-index:0;
  }}
  .orb {{
    position:absolute; width:560px; height:560px; border-radius:50%;
    background: radial-gradient(circle, {theme['card_glow']} 0%, transparent 70%);
    top:34%; left:50%; transform:translate(-50%,-50%); z-index:0;
  }}
  .layer {{ position:relative; z-index:2; }}
  .top-row {{ display:flex; align-items:center; justify-content:space-between; gap:16px; }}
  .top-pill {{
    display:inline-block; background:{theme['pill_bg']}; color:{theme['pill_text']};
    border:2px solid {theme['pill_border']}; padding:10px 26px; border-radius:999px;
    font-size:1.52rem; font-weight:800;
  }}
  .step-pill {{
    background:rgba(15,23,42,0.85); color:#94a3b8; border:1.5px solid rgba(148,163,184,0.3);
    padding:8px 20px; border-radius:999px; font-size:1.35rem; font-weight:800;
  }}
  h1 {{
    font-size:4.05rem; line-height:1.25; font-weight:900; margin-top:28px;
    text-shadow:0 12px 32px rgba(0,0,0,0.78);
  }}
  .acc {{ color:#38bdf8; }}
  .red {{ color:#fb7185; }}
  .grn {{ color:#34d399; }}
  .stat-card {{
    background: linear-gradient(145deg, rgba(15,23,42,0.95), rgba(30,41,59,0.88));
    border: 2.5px solid {theme['card_border']};
    box-shadow: 0 28px 65px rgba(0,0,0,0.72), 0 0 55px {theme['card_glow']};
    border-radius: 34px; padding: 42px 44px; text-align:center; margin: auto 0;
  }}
  .stat-num {{
    font-size:5.25rem; font-weight:900; color:#facc15; letter-spacing:0.5px;
    text-shadow:0 8px 22px rgba(0,0,0,0.65);
  }}
  .stat-lbl {{ font-size:1.72rem; color:#e2e8f0; margin-top:10px; font-weight:700; line-height:1.4; }}
  .mini-meter {{ margin-top:30px; text-align:right; background:rgba(7,11,20,0.72); padding:24px 28px; border-radius:22px; border:1px solid rgba(148,163,184,0.2); }}
  .meter-row {{ display:flex; justify-content:space-between; font-size:1.5rem; font-weight:800; margin-bottom:8px; }}
  .meter-track {{ height:18px; background:#1e293b; border-radius:999px; overflow:hidden; }}
  .meter-fill-red {{ height:100%; background:linear-gradient(90deg,#e11d48,#fb7185); border-radius:999px; }}
  .meter-fill-grn {{ height:100%; background:linear-gradient(90deg,#059669,#34d399); border-radius:999px; }}
  .compare-grid {{ display:grid; grid-template-columns:1fr; gap:16px; margin-top:28px; text-align:right; }}
  .cmp-box {{ padding:20px 24px; border-radius:20px; font-size:1.58rem; font-weight:800; line-height:1.45; }}
  .cmp-box span {{ display:block; font-size:1.38rem; font-weight:700; opacity:0.9; margin-top:4px; }}
  .cmp-box.bad {{ background:rgba(225,29,72,0.16); border:2px solid rgba(251,113,133,0.5); color:#fecdd3; }}
  .cmp-box.good {{ background:rgba(16,185,129,0.16); border:2px solid rgba(52,211,153,0.55); color:#bbf7d0; }}
  .pillars {{ display:flex; flex-direction:column; gap:14px; margin-top:28px; text-align:right; }}
  .p-item {{
    background:rgba(7,11,20,0.78); border:1.5px solid rgba(56,189,248,0.35);
    padding:16px 22px; border-radius:18px; font-size:1.52rem; font-weight:800; color:#f1f5f9;
  }}
  .cta-box {{ display:flex; flex-direction:column; gap:14px; margin-top:28px; text-align:right; }}
  .cta-step {{
    background:rgba(16,185,129,0.16); border:2px solid #34d399;
    padding:18px 22px; border-radius:18px; font-size:1.52rem; font-weight:800; color:#ecfdf5;
  }}
  .cta-step.gold {{
    background:rgba(250,204,21,0.15); border:2px solid #facc15; color:#fef9c3;
  }}
  .sub-bar {{
    background: rgba(9,13,22,0.95); border: 2px solid {theme['sub_border']}; border-right: 11px solid {theme['accent_bar']};
    border-radius: 22px; padding: 26px 32px; font-size:2.05rem; font-weight:800; line-height:1.46;
    color:#ffffff; box-shadow:0 18px 40px rgba(0,0,0,0.68);
  }}
  .prog {{ height:11px; background:#1e293b; border-radius:999px; margin-top:22px; overflow:hidden; }}
  .prog-fill {{ width:{pct}%; height:100%; background:linear-gradient(90deg,{theme['card_border']},{theme['accent_bar']}); }}
</style></head>
<body>
  <div class="grid-bg"></div>
  <div class="orb"></div>
  <div class="layer">
    <div class="top-row">
      <span class="top-pill">⚡ {scene['tag']}</span>
      <span class="step-pill" dir="ltr">{idx+1} / {total}</span>
    </div>
    <h1>{scene['headline']}</h1>
  </div>
  <div class="layer stat-card">
    <div class="stat-num">{scene['stat']}</div>
    <div class="stat-lbl">{scene['stat_lbl']}</div>
    {scene['visual_html']}
  </div>
  <div class="layer">
    <div class="sub-bar">{scene['caption']}</div>
    <div class="prog"><div class="prog-fill"></div></div>
  </div>
</body></html>"""


def build_ep02_thumbnail_html() -> str:
    """
    EP02 High-CTR 1280x720 Arabic Thumbnail:
    - 3 elements max:
      1) Dramatic red '75% مرفوض!' visual meter on left
      2) Giant curiosity text 'مقبرة السير الذاتية؟!' on right
      3) Giant solution text 'اجتز الفلتر في 10 ثوانٍ!' on right
    - Uses paint-order: stroke fill; -webkit-text-stroke: 10px #000;
    - Bottom corners strictly left empty (bottom 125px clear) for YouTube duration safe-zone.
    """
    return """<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<style>
  * { box-sizing:border-box; margin:0; padding:0; }
  body {
    width:1280px; height:720px; overflow:hidden; position:relative;
    font-family:'Segoe UI',Tahoma,Arial,sans-serif;
    background:
      radial-gradient(circle at 22% 44%, rgba(225,29,72,0.34) 0%, transparent 48%),
      radial-gradient(circle at 78% 42%, rgba(56,189,248,0.22) 0%, transparent 52%),
      linear-gradient(135deg, #0b0f1d 0%, #060913 60%, #03050a 100%);
  }
  .grid {
    position:absolute; inset:0;
    background-image:
      linear-gradient(rgba(255,255,255,0.04) 1px, transparent 1px),
      linear-gradient(90deg, rgba(255,255,255,0.04) 1px, transparent 1px);
    background-size:48px 48px;
  }
  /* Element 1: Dramatic Red 75% Rejected Visual Meter on Left (kept above y=575px safe-zone!) */
  .meter-card {
    position:absolute; left:54px; top:68px; width:455px; height:495px;
    background:linear-gradient(160deg, rgba(28,10,20,0.96), rgba(12,15,28,0.96));
    border:4px solid #fb7185;
    border-radius:36px;
    box-shadow:0 26px 60px rgba(0,0,0,0.85), 0 0 65px rgba(225,29,72,0.42);
    display:flex; flex-direction:column; align-items:center; justify-content:center;
    padding:26px 28px;
  }
  .gauge-svg { width:330px; height:195px; overflow:visible; }
  .rej-pct {
    font-size:6.2rem; font-weight:900; color:#ff2e55; line-height:1.0; margin-top:4px;
    paint-order: stroke fill;
    -webkit-text-stroke: 10px #000;
    filter: drop-shadow(0 8px 16px rgba(0,0,0,0.95));
  }
  .rej-word {
    font-size:4.4rem; font-weight:900; color:#ffffff; line-height:1.1; margin-top:4px;
    background:linear-gradient(90deg,#be123c,#e11d48);
    padding:4px 36px 10px 36px; border-radius:20px; border:3px solid #fecdd3;
    paint-order: stroke fill;
    -webkit-text-stroke: 8px #000;
    box-shadow:0 12px 28px rgba(225,29,72,0.5);
  }
  /* Elements 2 & 3: Giant Curiosity Typography on Right (bottom corners strictly empty!) */
  .right-copy {
    position:absolute; right:52px; top:128px; width:685px;
    text-align:right; z-index:3;
  }
  .line-1 {
    font-size:5.15rem; font-weight:900; color:#facc15; line-height:1.18;
    paint-order: stroke fill;
    -webkit-text-stroke: 10px #000;
    filter: drop-shadow(0 12px 20px rgba(0,0,0,0.95));
  }
  .line-2 {
    font-size:4.45rem; font-weight:900; color:#34d399; line-height:1.22; margin-top:28px;
    paint-order: stroke fill;
    -webkit-text-stroke: 10px #000;
    filter: drop-shadow(0 12px 20px rgba(0,0,0,0.95));
  }
</style></head>
<body>
  <div class="grid"></div>

  <div class="meter-card">
    <svg class="gauge-svg" viewBox="0 0 300 175">
      <defs>
        <linearGradient id="dangerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
          <stop offset="0%" stop-color="#f59e0b"/>
          <stop offset="45%" stop-color="#ef4444"/>
          <stop offset="100%" stop-color="#e11d48"/>
        </linearGradient>
      </defs>
      <!-- Background Arc -->
      <path d="M 30 150 A 120 120 0 0 1 270 150" fill="none" stroke="#1e293b" stroke-width="28" stroke-linecap="round"/>
      <!-- 75% Red Rejection Fill Arc -->
      <path d="M 30 150 A 120 120 0 0 1 235 65" fill="none" stroke="url(#dangerGrad)" stroke-width="28" stroke-linecap="round"/>
      <!-- Gauge Needle pointing to 75% Danger Zone -->
      <line x1="150" y1="150" x2="222" y2="76" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>
      <circle cx="150" cy="150" r="16" fill="#fb7185" stroke="#000000" stroke-width="5"/>
    </svg>
    <div class="rej-pct" dir="ltr">75%</div>
    <div class="rej-word">مرفوض!</div>
  </div>

  <div class="right-copy">
    <div class="line-1">مقبرة السير الذاتية؟!</div>
    <div class="line-2">اجتز الفلتر في 10 ثوانٍ!</div>
  </div>
</body></html>"""


def build_ep03_thumbnail_html() -> str:
    """
    EP03 High-CTR 1280x720 Arabic Thumbnail:
    - 3 elements max:
      1) '80% خسارة عملاء!' red drop chart on left
      2) Giant gold text 'وداعاً للمواقع البطيئة!' on right
      3) Giant emerald text 'حجز واتساب في ثانية' on right
    - Uses paint-order: stroke fill; -webkit-text-stroke: 10px #000;
    - Bottom corners strictly left empty for YouTube duration safe-zone.
    """
    return """<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<style>
  * { box-sizing:border-box; margin:0; padding:0; }
  body {
    width:1280px; height:720px; overflow:hidden; position:relative;
    font-family:'Segoe UI',Tahoma,Arial,sans-serif;
    background:
      radial-gradient(circle at 22% 44%, rgba(225,29,72,0.32) 0%, transparent 48%),
      radial-gradient(circle at 78% 42%, rgba(16,185,129,0.26) 0%, transparent 52%),
      linear-gradient(135deg, #061512 0%, #070b14 58%, #030509 100%);
  }
  .grid {
    position:absolute; inset:0;
    background-image:
      linear-gradient(rgba(255,255,255,0.04) 1px, transparent 1px),
      linear-gradient(90deg, rgba(255,255,255,0.04) 1px, transparent 1px);
    background-size:48px 48px;
  }
  /* Element 1: 80% Customer Loss Red Drop Chart on Left (above bottom safe-zone!) */
  .drop-card {
    position:absolute; left:54px; top:68px; width:455px; height:495px;
    background:linear-gradient(160deg, rgba(28,10,18,0.96), rgba(11,16,26,0.96));
    border:4px solid #ef4444;
    border-radius:36px;
    box-shadow:0 26px 60px rgba(0,0,0,0.85), 0 0 65px rgba(239,68,68,0.40);
    display:flex; flex-direction:column; align-items:center; justify-content:center;
    padding:24px 26px;
  }
  .chart-svg { width:350px; height:200px; overflow:visible; }
  .loss-pct {
    font-size:6.0rem; font-weight:900; color:#ff2e55; line-height:1.0; margin-top:4px;
    paint-order: stroke fill;
    -webkit-text-stroke: 10px #000;
    filter: drop-shadow(0 8px 16px rgba(0,0,0,0.95));
  }
  .loss-word {
    font-size:3.65rem; font-weight:900; color:#ffffff; line-height:1.12; margin-top:8px;
    background:linear-gradient(90deg,#b91c1c,#e11d48);
    padding:6px 28px 10px 28px; border-radius:20px; border:3px solid #fecaca;
    white-space:nowrap;
    paint-order: stroke fill;
    -webkit-text-stroke: 8px #000;
    box-shadow:0 12px 28px rgba(225,29,72,0.5);
  }
  /* Elements 2 & 3: Giant Gold/Emerald Copy on Right (bottom corners strictly empty!) */
  .right-copy {
    position:absolute; right:52px; top:132px; width:685px;
    text-align:right; z-index:3;
  }
  .line-1 {
    font-size:4.95rem; font-weight:900; color:#facc15; line-height:1.18;
    paint-order: stroke fill;
    -webkit-text-stroke: 10px #000;
    filter: drop-shadow(0 12px 20px rgba(0,0,0,0.95));
  }
  .line-2 {
    font-size:4.65rem; font-weight:900; color:#34d399; line-height:1.22; margin-top:28px;
    paint-order: stroke fill;
    -webkit-text-stroke: 10px #000;
    filter: drop-shadow(0 12px 20px rgba(0,0,0,0.95));
  }
</style></head>
<body>
  <div class="grid"></div>

  <div class="drop-card">
    <svg class="chart-svg" viewBox="0 0 340 190">
      <!-- Descending Bars showing 80% Mobile Lead Drop-off -->
      <rect x="28"  y="22"  width="52" height="150" rx="10" fill="#334155"/>
      <rect x="104" y="68"  width="52" height="104" rx="10" fill="#f97316"/>
      <rect x="180" y="114" width="52" height="58"  rx="10" fill="#ef4444"/>
      <rect x="256" y="142" width="52" height="30"  rx="10" fill="#e11d48"/>
      <!-- Steep Plunging Red Crash Arrow -->
      <polyline points="45,30 130,78 205,122 282,150" fill="none" stroke="#ff2e55" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
      <polygon points="298,158 266,162 282,134" fill="#ff2e55"/>
    </svg>
    <div class="loss-pct" dir="ltr">-80%</div>
    <div class="loss-word">خسارة عملاء!</div>
  </div>

  <div class="right-copy">
    <div class="line-1">وداعاً للمواقع البطيئة!</div>
    <div class="line-2">حجز واتساب في ثانية</div>
  </div>
</body></html>"""


def render_vertical_short_mp4(slides_paths: list[str], audio_paths: list[str], out_mp4: str, ep_tag: str, tail_pad: float = 0.30) -> float:
    """
    Hardware-fast 2.5D smooth camera pan using FFmpeg scale+crop + fade-in + -preset ultrafast.
    Strictly avoids slow single-threaded zoompan on i3-5005U / 4GB RAM.
    """
    w, h = 1080, 1920
    sw, sh = int(w * 1.08), int(h * 1.08)
    dx, dy = sw - w, sh - h
    seg_files = []

    for idx, (img_p, aud_p) in enumerate(zip(slides_paths, audio_paths)):
        dur = get_media_duration(aud_p) + tail_pad
        seg_out = os.path.join(SCRATCH_ROOT, f"ep23_{ep_tag}_seg_{idx}.mp4")
        x_expr = f"({dx})*min(t/{dur:.2f},1)" if idx % 2 == 0 else f"({dx})*(1-min(t/{dur:.2f},1))"
        y_expr = f"({dy})*0.5*min(t/{dur:.2f},1)" if idx < 2 else f"({dy})*(0.85-0.5*min(t/{dur:.2f},1))"
        vf = (
            f"scale={sw}:{sh},"
            f"crop={w}:{h}:'{x_expr}':'{y_expr}',"
            f"fade=t=in:st=0:d=0.30,"
            "format=yuv420p"
        )
        subprocess.check_call(
            [
                FFMPEG_EXE,
                "-y",
                "-loop",
                "1",
                "-framerate",
                "24",
                "-i",
                img_p,
                "-i",
                aud_p,
                "-vf",
                vf,
                "-t",
                f"{dur:.2f}",
                "-r",
                "24",
                "-c:v",
                "libx264",
                "-preset",
                "ultrafast",
                "-crf",
                "22",
                "-c:a",
                "aac",
                "-b:a",
                "128k",
                "-ar",
                "44100",
                "-ac",
                "2",
                seg_out,
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        seg_files.append(seg_out)

    concat_txt = os.path.join(SCRATCH_ROOT, f"ep23_{ep_tag}_concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for sf in seg_files:
            safe_p = sf.replace("\\", "/")
            f.write(f"file '{safe_p}'\n")

    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    subprocess.check_call(
        [
            FFMPEG_EXE,
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            concat_txt,
            "-c",
            "copy",
            "-movflags",
            "+faststart",
            out_mp4,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    for sf in seg_files:
        if os.path.exists(sf):
            os.remove(sf)
    if os.path.exists(concat_txt):
        os.remove(concat_txt)

    return get_media_duration(out_mp4)


def produce_episode(ep: dict) -> dict:
    ep_id = ep["ep_id"]
    ep_dir = os.path.join(STUDIO_DIR, "episodes", ep["slug"])
    slides_dir = os.path.join(ep_dir, "slides")
    thumbs_dir = os.path.join(ep_dir, "thumbnails")
    dubs_dir = os.path.join(ep_dir, "audio_dubs")

    os.makedirs(slides_dir, exist_ok=True)
    os.makedirs(thumbs_dir, exist_ok=True)
    os.makedirs(dubs_dir, exist_ok=True)

    print(f"\n=== PRODUCING {ep_id} ({ep['slug']}) ===", flush=True)

    # 1. Render High-CTR 1280x720 Arabic Thumbnail
    thumb_path = os.path.join(thumbs_dir, f"{ep_id}_Thumbnail_1280x720.png")
    thumb_html = build_ep02_thumbnail_html() if ep_id == "EP02" else build_ep03_thumbnail_html()
    enforce_language_policy("ar-SA", thumb_html)
    chrome_render_html(thumb_html, thumb_path, 1280, 720, f"{ep_id.lower()}_thumb")
    print(f"  THUMBNAIL_READY: {thumb_path} ({os.path.getsize(thumb_path)} bytes)", flush=True)

    # 2. Generate 4-Scene Arabic Voiceovers (ar-SA-HamedNeural) & Calibrate to 40-50s Window
    scenes = ep["scenes_ar"]
    assert len(scenes) == 4, f"{ep_id} must have exactly 4 scenes!"

    def generate_arabic_scenes(rate_str: str, force_regen: bool = False) -> tuple[list[str], float]:
        paths = []
        total_audio = 0.0
        for idx, sc in enumerate(scenes):
            enforce_language_policy("ar-SA", sc["narration"] + sc["headline"] + sc["caption"])
            aud_p = os.path.join(slides_dir, f"scene_{idx+1:02d}_ar.mp3")
            run_tts("ar-SA-HamedNeural", sc["narration"], aud_p, rate=rate_str, force=force_regen)
            paths.append(aud_p)
            total_audio += get_media_duration(aud_p)
        return paths, total_audio

    ar_audios, raw_dur = generate_arabic_scenes("+4%", force_regen=True)
    tail_pad = 0.30
    est_total = raw_dur + (len(scenes) * tail_pad)

    # Self-calibrating check so the 4-scene Short lands strictly inside 40.0s - 50.0s
    if est_total > 49.5:
        ar_audios, raw_dur = generate_arabic_scenes("+14%", force_regen=True)
        est_total = raw_dur + (len(scenes) * tail_pad)
    elif est_total < 40.5:
        ar_audios, raw_dur = generate_arabic_scenes("-6%", force_regen=True)
        est_total = raw_dur + (len(scenes) * tail_pad)
        if est_total < 40.5:
            tail_pad = max(0.30, (42.5 - raw_dur) / len(scenes))

    # 3. Render 4 Vertical 1080x1920 2.5D Dark Motion Infographic Slides
    v_slides = []
    for idx, sc in enumerate(scenes):
        vp = os.path.join(slides_dir, f"scene_{idx+1:02d}_short_1080x1920.png")
        html = build_scene_html(sc, ep["style_theme"], idx, len(scenes))
        chrome_render_html(html, vp, 1080, 1920, f"{ep_id.lower()}_s{idx+1}")
        v_slides.append(vp)

    # 4. Render Playable Vertical MP4 (EP02_Arabic_Short_1080x1920.mp4 / EP03_Arabic_Short_1080x1920.mp4)
    short_mp4 = os.path.join(ep_dir, f"{ep_id}_Arabic_Short_1080x1920.mp4")
    mp4_dur = render_vertical_short_mp4(v_slides, ar_audios, short_mp4, ep_id.lower(), tail_pad=tail_pad)
    print(f"  SHORT_MP4_READY: {short_mp4} ({os.path.getsize(short_mp4)} bytes, {mp4_dur:.2f}s)", flush=True)

    # 5. Generate 6 High-RPM Global Dubbed Audio Tracks (Strictly ZERO Hebrew!)
    def build_dub(item: tuple[str, str, str, str]) -> dict:
        lang_code, lang_label, voice, script_text = item
        enforce_language_policy(lang_code, script_text)
        out_dub = os.path.join(dubs_dir, f"{ep_id}_Dub_{lang_code}.mp3")
        run_tts(voice, script_text, out_dub, rate="+2%", force=True)
        dur_s = round(get_media_duration(out_dub), 1)
        sz = os.path.getsize(out_dub)
        print(f"  DUB_READY [{ep_id}]: {lang_code} -> {sz} bytes ({dur_s}s)", flush=True)
        return {
            "language_code": lang_code,
            "language_name": lang_label,
            "neural_voice": voice,
            "file": os.path.basename(out_dub),
            "bytes": sz,
            "duration_sec": dur_s,
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        dub_manifest = list(pool.map(build_dub, ep["dub_tracks"]))

    # Hard verification: zero Hebrew files in audio_dubs/
    for fn in os.listdir(dubs_dir):
        low = fn.lower()
        if "_he." in low or "_iw." in low or "he-il" in low or "hebrew" in low:
            raise RuntimeError(f"CRITICAL POLICY VIOLATION: Forbidden file detected in {dubs_dir}: {fn}")

    # 6. Write YOUTUBE_UPLOAD_PACKET.txt & episode_manifest.json
    enforce_language_policy("ar-SA", ep["upload_packet_text"])
    packet_path = os.path.join(ep_dir, "YOUTUBE_UPLOAD_PACKET.txt")
    with open(packet_path, "w", encoding="utf-8") as f:
        f.write(ep["upload_packet_text"])

    manifest_path = os.path.join(ep_dir, "episode_manifest.json")
    summary = {
        "episode_id": ep_id,
        "slug": ep["slug"],
        "topic": ep["topic"],
        "primary_language": "ar-SA",
        "forbidden_languages_enforced": sorted(FORBIDDEN_LANGS),
        "arabic_short_mp4": short_mp4,
        "arabic_short_bytes": os.path.getsize(short_mp4),
        "arabic_short_duration_sec": round(mp4_dur, 2),
        "thumbnail_1280x720": thumb_path,
        "thumbnail_bytes": os.path.getsize(thumb_path),
        "upload_packet": packet_path,
        "dubbed_tracks_count": len(dub_manifest),
        "dubbed_tracks": dub_manifest,
    }
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    return summary


def main() -> None:
    if os.path.exists(CHROME_PROF_DIR):
        shutil.rmtree(CHROME_PROF_DIR, ignore_errors=True)
    os.makedirs(CHROME_PROF_DIR, exist_ok=True)

    results = []
    try:
        for ep in EPISODES:
            results.append(produce_episode(ep))
    finally:
        shutil.rmtree(CHROME_PROF_DIR, ignore_errors=True)

    print("\n=== ALL EPISODES COMPLETE ===", flush=True)
    print(json.dumps(results, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
