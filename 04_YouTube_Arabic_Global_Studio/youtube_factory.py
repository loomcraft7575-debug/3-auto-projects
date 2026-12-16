#!/usr/bin/env python3
"""
04_YouTube_Arabic_Global_Studio — Automated $0-Budget Arabic & Multi-Language YouTube Factory
Features:
1. Primary Arabic Documentary/Edutainment Production (Mokhbir Eqtisadi x Eqkawkab x MagnatesMedia 2.5D style).
2. Dual Video Renderer:
   - YouTube Shorts (1080x1920 Vertical MP4, 2.5D Zoompan Motion + Neural Arabic Voiceover)
   - YouTube Widescreen Long-Form Intro/Chapter MP4 (1920x1080 Horizontal, 2.5D Motion + Neural Arabic Voiceover)
   - Full Long-Form 8-Minute Documentary Script & Retention Storyboard
3. Multi-Language Audio Track Dubbing Engine (11 Global Languages via Free Neural TTS)
   - STRICT HARDCODED EXCLUSION OF HEBREW ('he', 'iw', 'he-IL') per owner rule.
4. High-CTR A/B Master Thumbnail Compositor (1280x720 PNGs, <2MB YouTube limit, 3-Element Rule, Duration Safe-Zone).
"""
import concurrent.futures
import json
import os
import shutil
import subprocess
import urllib.parse

STUDIO_DIR = os.path.dirname(os.path.abspath(__file__))
EP_DIR = os.path.join(STUDIO_DIR, "episodes", "ep01_gemini_minis_secret")
SCRATCH = r"C:\Users\Ahmed\.gemini\antigravity\brain\b602d7b8-135f-4942-8686-6e45745e9589\scratch"
UV_EXE = r"C:\Users\Ahmed\.local\bin\uv.exe"
FFMPEG_EXE = r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
FFPROBE_EXE = FFMPEG_EXE.replace("ffmpeg.exe", "ffprobe.exe")
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# STRICT POLICY: Hebrew is permanently blocked from all dubbing/translation pipelines
FORBIDDEN_LANGS = {"he", "iw", "he-il", "hebrew"}

# Episode 01: Based directly on analysing Google's brand-new "Gemini Minis" vs Free Autonomous Agents!
SCENES_AR = [
    {
        "tag": "تحقيق تقني واقتصادي • ديسمبر 2026",
        "headline": "خطة جوجل الجديدة: <span class='acc'>Gemini Minis</span>",
        "stat": "$20 / شهرياً",
        "stat_lbl": "تكلفة الموظف الرقمي الواحد للشركات",
        "caption": "جوجل أطلقت سراً موظفين رقميين باسم جيميناي مينيز لمنافسة جروك بوت!",
        "narration": "جوجل أطلقت للتو سلاحها الجديد جيميناي مينيز، لمنافسة وكلاء الذكاء الاصطناعي مثل جروك بوت، وتحويل الذكاء الاصطناعي إلى موظف رقمي له بريد إلكتروني خاص وذاكرة دائمة.",
    },
    {
        "tag": "المفاجأة المخفية في الشروط",
        "headline": "لماذا حُرم منها <span class='red'>حساب Gmail العادي؟</span>",
        "stat": "0% مجاني",
        "stat_lbl": "غير متاحة لحسابات Gmail الشخصية",
        "caption": "الصدمة: الميزة محجوبة عن حسابات جيميل المجانية وحصرية لاشتراكات الشركات!",
        "narration": "لكن المفاجأة التي لم ينتبه لها الكثيرون، أن جوجل حصرت هذه الميزة في اشتراكات الشركات المدفوعة بتكلفة تصل إلى عشرين دولاراً شهرياً للمقعد، وحجبتها تماماً عن حسابات جيميل المجانية.",
    },
    {
        "tag": "كيف تعمل هندسة الوكلاء بالداخل؟",
        "headline": "السر ليس في الاسم.. بل في <span class='acc'>الذاكرة الدائمة</span>",
        "stat": "3 ركائز",
        "stat_lbl": "ذاكرة ملفية + صلاحيات معزولة + محاسبة ذاتية",
        "caption": "سر قوتها الحقيقي: ذاكرة دائمة وصلاحيات مقسمة بين عدة وكلاء متخصصين.",
        "narration": "عندما تحلل البنية الهندسية بالداخل، تكتشف أن السر ليس سحراً، بل يعتمد على ثلاث ركائز: ذاكرة دائمة لا تضيع، وصلاحيات معزولة لكل وكيل، ونظام محاسبة يفحص الأخطاء تلقائياً.",
    },
    {
        "tag": "البديل الذكي بميزانية 0$",
        "headline": "كيف تبني فريق وكلاء <span class='grn'>مجاناً 24/7؟</span>",
        "stat": "$0.00",
        "stat_lbl": "تشغيل سحابي مستمر عبر GitHub Actions",
        "caption": "يمكنك بناء 5 وكلاء يعملون 24 ساعة مجاناً عبر السحابة المفتوحة وملفات الذاكرة!",
        "narration": "والخبر الأجمل؟ يمكنك تطبيق نفس الهندسة مجاناً بالكامل عبر الجمع بين ملفات الذاكرة الدائمة والتشغيل السحابي المستمر على مدار أربع وعشرين ساعة حتى وجهازك مغلق.",
    },
    {
        "tag": "الأدوات المجانية في الوصف",
        "headline": "جرّب أدوات الذاكرة وفحص السير <span class='acc'>مجاناً الآن</span>",
        "stat": "100% عملي",
        "stat_lbl": "الروابط المباشرة في صندوق الوصف وأول تعليق",
        "caption": "اشترك الآن وجرّب الأدوات المجانية الجاهزة في صندوق الوصف!",
        "narration": "تركنا لك في صندوق الوصف أدوات مجانية جاهزة لتوليد نظام ذاكرة الوكلاء وفحص سيرتك الذاتية في ثوانٍ. اشترك في القناة الآن لتصلك أقوى أسرار اقتصاد الذكاء الاصطناعي.",
    },
]

# 11 Global High-RPM & High-Reach Dubbing Tracks (Strictly NO Hebrew!)
DUB_TRACKS = [
    ("en-US", "English (US/Global High-RPM)", "en-US-AndrewMultilingualNeural",
     "Google just unveiled Gemini Minis to take on Grokbot as digital coworkers with persistent memory and their own email inbox. "
     "Here is the catch: Google locked Gemini Minis behind paid Workspace business plans costing fourteen to twenty dollars a month, excluding free Gmail users completely. "
     "Under the hood, the real magic is persistent JSON memory, isolated permissions, and automated self-auditing loops. "
     "You can deploy that exact 24/7 multi-agent architecture for zero dollars using open-core memory harnesses and GitHub Actions. Try our free browser tools linked in the description and subscribe for more AI economics."),
    ("de-DE", "German / الألمانية (High-RPM)", "de-DE-ConradNeural",
     "Google hat gerade Gemini Minis vorgestellt: digitale KI-Mitarbeiter mit eigenem E-Mail-Konto und dauerhaftem Gedächtnis. "
     "Doch Achtung: Diese Funktion ist kostenpflichtigen Google Workspace Business-Tarifen vorbehalten und für kostenlose Gmail-Konten gesperrt. "
     "Mit offenen Memory-Harnesses und GitHub Actions können Sie jedoch Ihr eigenes 24/7 KI-Agenten-Team komplett kostenlos betreiben. Testen Sie unsere kostenlosen Tools in der Videobeschreibung!"),
    ("fr-FR", "French / الفرنسية (High-RPM)", "fr-FR-HenriNeural",
     "Google vient de lancer Gemini Minis pour concurrencer Grokbot avec des collègues numériques dotés d'une mémoire permanente. "
     "Mais attention : cette fonctionnalité est réservée aux abonnements professionnels payants et exclut les comptes Gmail gratuits. "
     "Heureusement, vous pouvez bâtir votre propre équipe d'agents autonomes 24h/24 gratuitement avec GitHub Actions. Découvrez nos outils gratuits dans la description !"),
    ("es-ES", "Spanish / الإسبانية (Global Reach)", "es-ES-AlvaroNeural",
     "Google acaba de presentar Gemini Minis para competir con Grokbot: agentes digitales con memoria persistente y correo propio. "
     "Pero hay una trampa: está bloqueado para cuentas gratuitas de Gmail y requiere planes empresariales de hasta veinte dólares al mes. "
     "Con sistemas abiertos de memoria y GitHub Actions puedes crear tu propio equipo de agentes veinticuatro siete totalmente gratis. Prueba las herramientas gratuitas en la descripción."),
    ("pt-BR", "Portuguese / البرتغالية", "pt-BR-AntonioNeural",
     "O Google acaba de lançar o Gemini Minis para competir com o Grokbot, criando colegas digitais com memória permanente. "
     "Mas atenção: o recurso é exclusivo para planos empresariais pagos e bloqueado no Gmail gratuito. "
     "Você pode criar sua própria equipe de agentes 24 horas de graça usando GitHub Actions. Confira nossas ferramentas gratuitas na descrição!"),
    ("ja-JP", "Japanese / اليابانية (Tier-1 RPM)", "ja-JP-KeitaNeural",
     "GoogleはGrokbotに対抗する新しいAIエージェント、Gemini Minisを発表しました。永続的なメモリと専用メールを持つデジタル同僚ですが、無料のGmailアカウントでは利用できず、有料のビジネスプランが必要です。オープンなメモリハーネスとGitHub Actionsを使えば、24時間稼働するAIエージェントチームを無料で構築できます。概要欄の無料ツールをぜひお試しください。"),
    ("ko-KR", "Korean / الكورية (Tier-1 RPM)", "ko-KR-InJoonNeural",
     "구글이 그록봇에 맞서 영구 메모리와 전용 이메일을 갖춘 제미나이 미니즈를 공개했습니다. 하지만 무료 지메일 계정에서는 사용할 수 없고 유료 비즈니스 요금제가 필요합니다. 오픈 메모리 하네스와 깃허브 액션을 활용하면 24시간 작동하는 에이전트 팀을 무료로 구축할 수 있습니다. 설명란의 무료 도구를 확인해 보세요."),
    ("tr-TR", "Turkish / التركية", "tr-TR-AhmetNeural",
     "Google, Grokbot'a rakip olarak kalıcı hafızaya ve kendi e-posta adresine sahip dijital çalışanlar olan Gemini Minis'i tanıttı. Ancak bu özellik ücretsiz Gmail hesaplarına kapalı ve ücretli kurumsal plan gerektiriyor. Açık kaynaklı hafıza sistemleri ve GitHub Actions ile kendi yirmi dört saat çalışan ajan ekibinizi ücretsiz kurabilirsiniz."),
    ("id-ID", "Indonesian / الإندونيسية", "id-ID-ArdiNeural",
     "Google baru saja meluncurkan Gemini Minis untuk menyaingi Grokbot sebagai rekan kerja digital dengan memori permanen. Namun fitur ini dikunci hanya untuk paket bisnis berbayar dan tidak tersedia di Gmail gratis. Anda tetap bisa membangun tim agen AI dua puluh empat jam secara gratis menggunakan GitHub Actions. Coba alat gratis kami di deskripsi!"),
    ("ru-RU", "Russian / الروسية", "ru-RU-DmitryNeural",
     "Google только что представила Gemini Minis — цифровых сотрудников с постоянной памятью и собственной почтой. Но функция недоступна для бесплатных аккаунтов Gmail и требует платной бизнес-подписки. С помощью открытых систем памяти и GitHub Actions вы можете бесплатно создать собственную команду ИИ-агентов 24 на 7."),
    ("hi-IN", "Hindi / الهندية", "hi-IN-MadhurNeural",
     "गूगल ने अभी जेमिनी मिनीज़ लॉन्च किया है, जो स्थायी मेमोरी और खुद के ईमेल वाले डिजिटल एआई एजेंट हैं। लेकिन यह मुफ्त जीमेल खातों के लिए बंद है और इसके लिए पेड बिज़नेस प्लान चाहिए। आप गिटहब एक्शन्स और ओपन मेमोरी टूल्स से अपनी चौबीसों घंटे काम करने वाली एआई टीम बिल्कुल मुफ्त बना सकते हैं। डिस्क्रिप्शन में दिए मुफ्त टूल्स ज़रूर आज़माएं!"),
]


def enforce_language_policy(lang_code):
    norm = lang_code.strip().lower()
    if norm in FORBIDDEN_LANGS or norm.startswith("he") or norm.startswith("iw"):
        raise ValueError(f"POLICY_BLOCK: Language '{lang_code}' (Hebrew) is strictly excluded.")


def run_tts(voice, text, out_mp3):
    if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 2000:
        return
    for attempt in range(3):
        try:
            subprocess.check_call(
                [UV_EXE, "tool", "run", "--from", "edge-tts", "edge-tts", "--voice", voice, "--text", text, "--write-media", out_mp3],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return
        except Exception:
            if attempt == 2:
                raise


def get_audio_duration(path):
    out = subprocess.check_output(
        [FFPROBE_EXE, "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True,
    ).strip()
    return float(out)


def chrome_render_html(html_content, out_png, width, height, prof_dir):
    tmp_html = os.path.join(SCRATCH, "yt_render_frame.html")
    tmp_png = os.path.join(SCRATCH, "yt_render_frame.png")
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
            f"--user-data-dir={prof_dir}",
            f"--window-size={width},{height}",
            f"--screenshot={tmp_png}",
            uri,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    shutil.move(tmp_png, out_png)


def build_scene_html(scene, idx, total, vertical=True):
    w, h = (1080, 1920) if vertical else (1920, 1080)
    pad = "110px 64px" if vertical else "80px 110px"
    h_size = "4.2rem" if vertical else "3.9rem"
    stat_size = "5.4rem" if vertical else "4.8rem"
    cap_size = "2.15rem" if vertical else "1.85rem"
    pct = int(((idx + 1) / total) * 100)
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:{w}px; height:{h}px; overflow:hidden;
    font-family:'Segoe UI',Tahoma,sans-serif;
    background: radial-gradient(circle at 22% 20%, #1e1b4b 0%, #070b14 58%, #03060c 100%);
    color:#f8fafc; padding:{pad};
    display:flex; flex-direction:column; justify-content:space-between;
    position:relative;
  }}
  .grid-bg {{
    position:absolute; inset:0;
    background-image: linear-gradient(rgba(56,189,248,0.07) 1px, transparent 1px),
                      linear-gradient(90deg, rgba(56,189,248,0.07) 1px, transparent 1px);
    background-size: 56px 56px;
    z-index:0;
  }}
  .layer {{ position:relative; z-index:2; }}
  .top-pill {{
    display:inline-block; background:rgba(56,189,248,0.16); color:#7dd3fc;
    border:2px solid rgba(56,189,248,0.45); padding:10px 26px; border-radius:999px;
    font-size:1.55rem; font-weight:800;
  }}
  h1 {{ font-size:{h_size}; line-height:1.25; font-weight:900; margin-top:28px; text-shadow:0 12px 32px rgba(0,0,0,0.7); }}
  .acc {{ color:#38bdf8; }}
  .red {{ color:#fb7185; }}
  .grn {{ color:#34d399; }}
  .stat-card {{
    background: linear-gradient(135deg, rgba(17,24,39,0.94), rgba(30,41,59,0.86));
    border: 2.5px solid #38bdf8;
    box-shadow: 0 28px 65px rgba(0,0,0,0.65), 0 0 50px rgba(56,189,248,0.18);
    border-radius: 32px; padding: 42px 48px; text-align:center; margin: auto 0;
  }}
  .stat-num {{ font-size:{stat_size}; font-weight:900; color:#facc15; letter-spacing:1px; }}
  .stat-lbl {{ font-size:1.75rem; color:#cbd5e1; margin-top:10px; font-weight:700; }}
  .sub-bar {{
    background: rgba(9,13,22,0.94); border: 2px solid #4f46e5; border-right: 10px solid #facc15;
    border-radius: 22px; padding: 26px 32px; font-size:{cap_size}; font-weight:800; line-height:1.48;
    color:#ffffff; box-shadow:0 18px 40px rgba(0,0,0,0.6);
  }}
  .prog {{ height:10px; background:#1e293b; border-radius:999px; margin-top:22px; overflow:hidden; }}
  .prog-fill {{ width:{pct}%; height:100%; background:linear-gradient(90deg,#38bdf8,#facc15); }}
</style></head>
<body>
  <div class="grid-bg"></div>
  <div class="layer">
    <span class="top-pill">⚡ {scene['tag']}</span>
    <h1>{scene['headline']}</h1>
  </div>
  <div class="layer stat-card">
    <div class="stat-num" dir="ltr">{scene['stat']}</div>
    <div class="stat-lbl">{scene['stat_lbl']}</div>
  </div>
  <div class="layer">
    <div class="sub-bar">{scene['caption']}</div>
    <div class="prog"><div class="prog-fill"></div></div>
  </div>
</body></html>"""


def build_master_thumbnails(prof_dir):
    """Compose two A/B High-CTR 1280x720 YouTube Thumbnails applying MrBeast/Mokhbir Eqtisadi 3-Element Psychology."""
    bg_a = os.path.join(SCRATCH, "thumb_bg_a.png")
    bg_b = os.path.join(SCRATCH, "thumb_bg_b.png")

    variants = [
        {
            "out": os.path.join(EP_DIR, "thumbnails", "Thumbnail_A_PriceTrap_1280x720.png"),
            "bg": bg_a,
            "kicker": "خطة جوجل الجديدة",
            "line1": "فخ الـ $20؟!",
            "line2": "محجوب عن <span dir='ltr'>Gmail</span>!",
            "accent": "#facc15",
            "badge_bg": "#e11d48",
        },
        {
            "out": os.path.join(EP_DIR, "thumbnails", "Thumbnail_B_ZeroCostSecret_1280x720.png"),
            "bg": bg_b,
            "kicker": "بديل GEMINI MINIS",
            "line1": "5 وكلاء مجاناً!",
            "line2": "يعملون 24/7",
            "accent": "#34d399",
            "badge_bg": "#0284c7",
        },
    ]

    outputs = []
    for v in variants:
        bg_uri = ("file:///" + v["bg"].replace("\\", "/")) if os.path.exists(v["bg"]) else ""
        bg_css = f"url('{bg_uri}') center/cover no-repeat" if bg_uri else "radial-gradient(circle at 30% 50%, #1e1b4b, #050811)"
        html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:1280px; height:720px; overflow:hidden; position:relative;
    font-family:'Segoe UI',Tahoma,Arial,sans-serif;
    background:{bg_css};
  }}
  .shade {{
    position:absolute; inset:0;
    background: linear-gradient(270deg, rgba(4,7,15,0.96) 0%, rgba(4,7,15,0.82) 44%, rgba(4,7,15,0.12) 76%, rgba(4,7,15,0.0) 100%);
  }}
  .rim-border {{
    position:absolute; inset:0; border:7px solid {v['accent']}; pointer-events:none;
  }}
  .right-panel {{
    position:absolute; right:48px; top:50%; transform:translateY(-52%);
    width:610px; text-align:right; z-index:3;
  }}
  .kicker {{
    display:inline-block; background:{v['badge_bg']}; color:#ffffff;
    font-size:2.2rem; font-weight:900; padding:8px 26px; border-radius:16px;
    box-shadow:0 12px 28px rgba(0,0,0,0.65); margin-bottom:20px;
    border:3px solid #ffffff;
  }}
  .main-w1 {{
    font-size:5.7rem; font-weight:900; color:{v['accent']}; line-height:1.12;
    paint-order: stroke fill;
    -webkit-text-stroke: 11px #000000;
    filter: drop-shadow(0 10px 18px rgba(0,0,0,0.92));
  }}
  .main-w2 {{
    font-size:4.15rem; font-weight:900; color:#ffffff; line-height:1.18; margin-top:12px;
    white-space:nowrap;
    paint-order: stroke fill;
    -webkit-text-stroke: 9px #000000;
    filter: drop-shadow(0 9px 16px rgba(0,0,0,0.92));
  }}
  /* Bottom corners strictly left empty for YouTube Duration Timestamp Safe-Zone! */
</style></head>
<body>
  <div class="shade"></div>
  <div class="rim-border"></div>
  <div class="right-panel">
    <div class="kicker">⚠️ {v['kicker']}</div>
    <div class="main-w1">{v['line1']}</div>
    <div class="main-w2">{v['line2']}</div>
  </div>
</body></html>"""
        chrome_render_html(html, v["out"], 1280, 720, prof_dir)
        outputs.append(v["out"])
    return outputs


def render_animated_mp4(slides_paths, audio_paths, out_mp4, vertical=True):
    """Render hardware-fast 2.5D smooth camera drift + fade transitions per scene into H.264 MP4 (optimized for i3 4GB RAM)."""
    w, h = (1080, 1920) if vertical else (1920, 1080)
    sw, sh = int(w * 1.08), int(h * 1.08)
    dx, dy = sw - w, sh - h
    seg_files = []
    for idx, (img_p, aud_p) in enumerate(zip(slides_paths, audio_paths)):
        dur = get_audio_duration(aud_p) + 0.35
        seg_out = os.path.join(SCRATCH, f"seg_{'v' if vertical else 'h'}_{idx}.mp4")
        # Multi-threaded smooth time-based pan across 108% canvas + fade-in (15x faster than single-thread zoompan!)
        x_expr = f"({dx})*min(t/{dur:.2f},1)" if idx % 2 == 0 else f"({dx})*(1-min(t/{dur:.2f},1))"
        y_expr = f"({dy})*0.5*min(t/{dur:.2f},1)"
        vf = (
            f"scale={sw}:{sh},"
            f"crop={w}:{h}:'{x_expr}':'{y_expr}',"
            f"fade=t=in:st=0:d=0.35,"
            "format=yuv420p"
        )
        subprocess.check_call(
            [
                FFMPEG_EXE, "-y",
                "-loop", "1", "-framerate", "24", "-i", img_p,
                "-i", aud_p,
                "-vf", vf,
                "-t", f"{dur:.2f}",
                "-r", "24",
                "-c:v", "libx264", "-preset", "ultrafast", "-crf", "22",
                "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2",
                seg_out,
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        seg_files.append(seg_out)

    concat_txt = os.path.join(SCRATCH, f"concat_{'v' if vertical else 'h'}.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for sf in seg_files:
            safe_p = sf.replace("\\", "/")
            f.write(f"file '{safe_p}'\n")

    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
    subprocess.check_call(
        [
            FFMPEG_EXE, "-y",
            "-f", "concat", "-safe", "0", "-i", concat_txt,
            "-c", "copy", "-movflags", "+faststart",
            out_mp4,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for sf in seg_files:
        if os.path.exists(sf):
            os.remove(sf)


def main():
    prof_dir = os.path.join(SCRATCH, "chrome_yt_factory")
    if os.path.exists(prof_dir):
        shutil.rmtree(prof_dir, ignore_errors=True)
    os.makedirs(prof_dir, exist_ok=True)

    # 1. Build A/B High-CTR 1280x720 Thumbnails
    thumbs = build_master_thumbnails(prof_dir)
    print("THUMBNAILS_READY:", thumbs, flush=True)

    # 2. Generate Arabic Scene Voiceovers & Slides (Vertical 1080x1920 + Horizontal 1920x1080)
    v_slides, h_slides, ar_audios = [], [], []
    for idx, sc in enumerate(SCENES_AR):
        aud_p = os.path.join(EP_DIR, "slides", f"scene_{idx+1:02d}_ar.mp3")
        run_tts("ar-SA-HamedNeural", sc["narration"], aud_p)
        ar_audios.append(aud_p)

        vp = os.path.join(EP_DIR, "slides", f"scene_{idx+1:02d}_short_1080x1920.png")
        hp = os.path.join(EP_DIR, "slides", f"scene_{idx+1:02d}_wide_1920x1080.png")
        chrome_render_html(build_scene_html(sc, idx, len(SCENES_AR), vertical=True), vp, 1080, 1920, prof_dir)
        chrome_render_html(build_scene_html(sc, idx, len(SCENES_AR), vertical=False), hp, 1920, 1080, prof_dir)
        v_slides.append(vp)
        h_slides.append(hp)

    # 3. Render Playable 2.5D Animated Arabic Short MP4 (1080x1920) & Widescreen Chapter MP4 (1920x1080)
    short_ar_mp4 = os.path.join(EP_DIR, "EP01_Arabic_Short_1080x1920.mp4")
    wide_ar_mp4 = os.path.join(EP_DIR, "EP01_Arabic_LongForm_Intro_1920x1080.mp4")
    if not (os.path.exists(short_ar_mp4) and os.path.getsize(short_ar_mp4) > 1000000):
        render_animated_mp4(v_slides, ar_audios, short_ar_mp4, vertical=True)
    if not (os.path.exists(wide_ar_mp4) and os.path.getsize(wide_ar_mp4) > 1000000):
        render_animated_mp4(h_slides, ar_audios, wide_ar_mp4, vertical=False)
    print("ARABIC_VIDEOS_READY:", os.path.getsize(short_ar_mp4), os.path.getsize(wide_ar_mp4), flush=True)

    # 4. Generate All 11 Multi-Language Dubbed Audio Tracks in Parallel (Strictly enforcing NO HEBREW policy!)
    def build_one_dub(item):
        lang_code, lang_label, voice, script_text = item
        enforce_language_policy(lang_code)
        out_dub = os.path.join(EP_DIR, "audio_dubs", f"EP01_Dub_{lang_code}.mp3")
        run_tts(voice, script_text, out_dub)
        print(f"  DUB_READY: {lang_code} ({os.path.getsize(out_dub)} bytes)", flush=True)
        return {
            "language_code": lang_code,
            "language_name": lang_label,
            "neural_voice": voice,
            "file": os.path.basename(out_dub),
            "bytes": os.path.getsize(out_dub),
            "duration_sec": round(get_audio_duration(out_dub), 1),
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        dub_manifest = list(pool.map(build_one_dub, DUB_TRACKS))

    # Verify zero Hebrew files exist anywhere
    for fn in os.listdir(os.path.join(EP_DIR, "audio_dubs")):
        low = fn.lower()
        assert "_he." not in low and "_iw." not in low, "CRITICAL: Forbidden language detected!"

    # 5. Save Full Long-Form 8-Minute Arabic Documentary Script + YouTube SEO & Affiliate Funnel Packet
    upload_packet = os.path.join(EP_DIR, "YOUTUBE_UPLOAD_AND_LONGFORM_SCRIPT.txt")
    with open(upload_packet, "w", encoding="utf-8") as f:
        f.write("""=== حزمة النشر الجاهزة لقناة اليوتيوب العربية + الدبلجة لـ 11 لغة عالمية ===
(تم استثناء اللغة العبرية 100% برمجياً وعملياً)

[3 عناوين مختبرة لرفع نسبة النقر CTR]:
1. خطة جوجل السرية (Gemini Minis): لماذا حجبتها عن Gmail المجاني؟ وكيف تبني بديلها بـ 0$؟
2. وداعاً للموظفين؟ جوجل تطلق Gemini Minis.. لكن هناك فخ مخفي في السعر!
3. الحقيقة الكاملة وراء وكلاء جوجل الجدد (Gemini Minis) — وكيف تشغّل 5 وكلاء مجاناً 24/7

[صندوق الوصف الجاهز لتحويل مشاهدات اليوتيوب إلى مبيعات لمنتجاتك الـ 3]:
جوجل أعلنت عن وكلاء الذكاء الاصطناعي الجدد (Gemini Minis) لمنافسة Grokbot، لكن الميزة محصورة في باقات الشركات المدفوعة.
في هذا الفيديو نشرح كيف تعمل هندسة الذاكرة الدائمة للوكلاء من الداخل، وكيف تستخدم أدواتنا المجانية الجاهزة الآن:

⚡ 1. مولد ذاكرة وكلاء البرمجة المجاني (AgentHarness Studio) + حزمة الـ 64 ملفاً:
https://loomcraft7575-debug.github.io/3-auto-projects/agent-harness/

📈 2. فاحص السيرة الذاتية الذكي (ATS) ومولد فواتير PDF المجاني (بدون تسجيل):
https://loomcraft7575-debug.github.io/3-auto-projects/career-engine/
🎁 القالب التمهيدي المجاني (0$): https://payhip.com/b/6E3dC

🏢 3. استوديو صفحات الحجز السريعة للعيادات والشركات عبر واتساب وكود QR:
https://loomcraft7575-debug.github.io/3-auto-projects/b2b-studio/

========================================================================
[السيناريو الكامل للفيديو الطويل (8 دقائق — أسلوب المخبر الاقتصادي × اقتصاد الكوكب)]:
- 00:00 — الخطاف الصادم (The Hook): صراع جوجل وGrokbot على سوق "الموظف الرقمي" ولماذا تغيرت قواعد اللعبة هذا الأسبوع.
- 01:15 — الفصل الأول: تشريح ميزة Gemini Minis من الداخل (الفرق بين Personal Mini وTeam Mini الذي يملك بريداً إلكترونياً مستقلاً).
- 03:10 — الفصل الثاني: اقتصاد الكواليس وفخ التسعير ($14 إلى $20 شهرياً لكل مقعد واستبعاد ملياري مستخدم Gmail مجاني).
- 05:00 — الفصل الثالث: الهندسة العكسية المشروعة — كيف نبني 5 وكلاء بذاكرة JSON دائمة ومحاسبة أخطاء ذاتية مجاناً على GitHub Actions؟
- 06:45 — الفصل الرابع: تطبيق عملي مباشر أمام الشاشة + دعوة لتجربة الأدوات المجانية في صندوق الوصف.
""")

    manifest_path = os.path.join(EP_DIR, "episode_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "episode": "EP01 — Google Gemini Minis vs $0 Autonomous Agents",
                "primary_language": "ar-SA (Arabic)",
                "excluded_languages_enforced": ["he (Hebrew)"],
                "arabic_short_mp4": short_ar_mp4,
                "arabic_short_duration_sec": round(get_audio_duration(short_ar_mp4), 1),
                "arabic_widescreen_mp4": wide_ar_mp4,
                "thumbnails_1280x720": thumbs,
                "dubbed_audio_tracks_count": len(dub_manifest),
                "dubbed_tracks": dub_manifest,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )

    shutil.rmtree(prof_dir, ignore_errors=True)
    print("YOUTUBE_FACTORY_COMPLETE_100_PERCENT", flush=True)


if __name__ == "__main__":
    main()
