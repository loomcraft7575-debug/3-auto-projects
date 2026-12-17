#!/usr/bin/env python3
"""
Standalone 3D Blender + Pure Foley Sound Design (ZERO MUSIC, ZERO ADS) Cloud Factory
Runs 100% inside GitHub Actions (`ubuntu-latest`) consuming 0.00 MB of local Egypt internet:
1. Synthesizes crisp Arabic storytelling narration (`ar-EG-ShakirNeural`) + English/Global dubs (0% Hebrew).
2. Runs REAL Headless Blender 3D (`xvfb-run -a blender -b -P blender_3d_pilot_scene.py`) at 24fps across 4 distinct 3D animated shots.
3. Synthesizes 100% NON-MUSICAL Physical Foley Sound Effects (`air_whoosh`, `mechanical_clicks`, `impact_thud`, `underwater_sonar_tick`, `ocean_air_rumble` — ZERO musical instruments, chords, or melodies!).
4. Overlays clean broadcast word-synced lower-third Arabic subtitles over the full-bleed 1080x1920 3D Blender world.
5. Renders a real 3D Blender 1280x720 Thumbnail and publishes to GitHub Release `cloud-youtube-3d-v1`.
"""
import asyncio
import json
import math
import os
import random
import shutil
import struct
import subprocess
import tempfile
import wave
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENE_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blender_3d_pilot_scene.py")
WORK_DIR = "/tmp/blender_3d_pilot" if os.name != "nt" else os.path.join(tempfile.gettempdir(), "blender_3d_pilot")
os.makedirs(WORK_DIR, exist_ok=True)

FORBIDDEN_LANGS = {"he", "iw", "he-il", "hebrew"}

SHOTS = [
    {
        "id": 1,
        "sfx_type": "whoosh",
        "narration": "الصندوق الأسود للطائرة ليس أسود اللون أصلاً، بل يُطلى ببرتقالي صارخ! لكن المعجزة الهندسية الحقيقية تختبئ داخل جدرانه المدرعة.",
        "captions": [
            "الصندوق الأسود ليس أسود اللون!",
            "بل برتقالي فاقع لرؤيته وسط الحطام",
            "لكن السر الحقيقي داخل جدرانه المدرعة",
        ],
    },
    {
        "id": 2,
        "sfx_type": "mechanical_open",
        "narration": "إذا شرحناه من الداخل، سنجد غلافاً من التيتانيوم الصلب يحيط بعازل حراري من السيليكا، يحمي شرائح الذاكرة من نيران تصل حرارتها إلى ألف ومئة درجة مئوية!",
        "captions": [
            "غلاف خارجي من التيتانيوم الصلب",
            "وعازل سيليكا يصد نيراناً بحرارة 1100°C",
            "ليحمي شرائح الذاكرة الإلكترونية بالمركز",
        ],
    },
    {
        "id": 3,
        "sfx_type": "heavy_impact",
        "narration": "وقبل اعتماده للطيران، يُقذف الصندوق في جدار خرساني بسرعة مذهلة ليتحمل قوة اصطدام تعادل ثلاثة آلاف وأربعمئة ضعف الجاذبية الأرضية دون أن تتلف شريحة واحدة.",
        "captions": [
            "يُختبر بقوة اصطدام 3,400 ضعف الجاذبية!",
            "يمتص الغلاف الأسطواني صدمة الانفجار",
            "دون أن تتلف شريحة ذاكرة واحدة",
        ],
    },
    {
        "id": 4,
        "sfx_type": "deep_ocean_sonar",
        "narration": "وحتى لو استقر في ظلام المحيط على عمق ستة آلاف متر، تستشعر منارته الصوتية الماء فوراً وتطلق نبضات فوق صوتية لمدة ثلاثين يوماً حتى تعثر عليه فرق الإنقاذ.",
        "captions": [
            "وعلى عمق 6,000 متر في قاع المحيط",
            "تطلق منارته نبضات صوتية كل ثانية",
            "لمدة 30 يوماً متواصلة لترشد فرق الإنقاذ",
        ],
    },
]


async def edge_tts_save(text, voice, out_mp3):
    import edge_tts
    await edge_tts.Communicate(text, voice, rate="+5%").save(out_mp3)


def generate_voice(lang_code, voice, text, out_mp3):
    norm = lang_code.lower().strip()
    if norm in FORBIDDEN_LANGS or norm.startswith("he") or norm.startswith("iw"):
        raise ValueError("Forbidden language blocked by Zero-Hebrew rule.")
    for _ in range(3):
        try:
            asyncio.run(edge_tts_save(text, voice, out_mp3))
            if os.path.exists(out_mp3) and os.path.getsize(out_mp3) > 1500:
                return
        except Exception as e:
            print("WARN edge-tts:", e, flush=True)
    from gtts import gTTS
    gTTS(text=text, lang=norm.split("-")[0]).save(out_mp3)


def probe_duration(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path
    ], text=True).strip()
    return max(3.0, float(out))


def synthesize_pure_foley_wav(sfx_type, duration_sec, out_wav, sr=44100):
    """
    Generates 100% NON-MUSICAL physical acoustic Foley sound effects (air rush, mechanical latch clicks,
    non-tonal impact shock impulse, deep water air rumble + short ultrasonic locator tick).
    ZERO musical notes, chords, instruments, or melodies.
    """
    n_samples = int(duration_sec * sr)
    rng = random.Random(42 + len(sfx_type))
    buf = [0.0] * n_samples

    # Low-level natural room/air atmosphere (filtered brownian air movement, non-tonal)
    prev = 0.0
    for i in range(n_samples):
        white = rng.uniform(-1.0, 1.0)
        prev = 0.96 * prev + 0.04 * white
        buf[i] = prev * 0.08

    if sfx_type == "whoosh":
        # Aerodynamic air whoosh during 3D camera dolly-in (band-shaped noise envelope)
        center = int(0.22 * sr)
        width = int(0.35 * sr)
        lp = 0.0
        for i in range(max(0, center - width), min(n_samples, center + width)):
            env = math.exp(-((i - center) ** 2) / (2.0 * (width * 0.42) ** 2))
            lp = 0.82 * lp + 0.18 * rng.uniform(-1.0, 1.0)
            buf[i] += lp * env * 0.55

    elif sfx_type == "mechanical_open":
        # 3 crisp mechanical latch clicks + pneumatic air slide as the 3 titanium/silica shells separate
        for click_t in (0.25, 0.75, 1.25):
            idx0 = int(click_t * sr)
            for k in range(int(0.035 * sr)):
                if idx0 + k < n_samples:
                    decay = math.exp(-k / (0.006 * sr))
                    buf[idx0 + k] += rng.uniform(-1.0, 1.0) * decay * 0.65
        # Pneumatic slide hiss between 0.3s and 2.2s
        lp = 0.0
        for i in range(int(0.3 * sr), min(n_samples, int(2.4 * sr))):
            lp = 0.75 * lp + 0.25 * rng.uniform(-1.0, 1.0)
            buf[i] += lp * 0.16

    elif sfx_type == "heavy_impact":
        # Heavy 3,400G non-musical physical thud at 42% of shot duration (matching Blender impact_f!)
        imp_idx = int(duration_sec * 0.42 * sr)
        # Pre-impact falling air rush
        for i in range(max(0, imp_idx - int(0.45 * sr)), imp_idx):
            prog = (i - (imp_idx - 0.45 * sr)) / (0.45 * sr)
            buf[i] += rng.uniform(-1.0, 1.0) * max(0.0, prog) * 0.28
        # Physical broadband shock impulse + decaying rubble rumble
        lp = 0.0
        for k in range(int(0.65 * sr)):
            if imp_idx + k < n_samples:
                t_k = k / sr
                shock_decay = math.exp(-t_k * 11.0)
                lp = 0.91 * lp + 0.09 * rng.uniform(-1.0, 1.0)
                impulse = (1.0 if k < int(0.012 * sr) else 0.0) * rng.uniform(-0.9, 0.9)
                buf[imp_idx + k] += (lp * 1.4 + impulse * 0.7) * shock_decay

    elif sfx_type == "deep_ocean_sonar":
        # Deep underwater hydrophone rumble + 3 short crisp 2ms acoustic locator ticks (non-musical)
        lp = 0.0
        for i in range(n_samples):
            lp = 0.985 * lp + 0.015 * rng.uniform(-1.0, 1.0)
            buf[i] += lp * 0.25
        for p_idx in range(3):
            tick_t = (4.0 / 24.0) + p_idx * (duration_sec / 3.2)
            idx0 = int(tick_t * sr)
            # Short 12ms technical click/pulse (not a musical chime)
            for k in range(int(0.018 * sr)):
                if idx0 + k < n_samples:
                    env = math.exp(-k / (0.004 * sr))
                    pulse = math.sin(2.0 * math.pi * 2400.0 * (k / sr)) * 0.35 + rng.uniform(-0.3, 0.3)
                    buf[idx0 + k] += pulse * env * 0.55

    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()
        for s in buf:
            clamped = max(-0.95, min(0.95, s))
            frames.extend(struct.pack("<h", int(clamped * 32767)))
        wf.writeframes(bytes(frames))


def write_ass_subtitles(captions_timeline, out_ass):
    """Generates broadcast-clean Arabic ASS kinetic subtitles over the 1080x1920 3D render."""
    header = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: BroadcastAR,Noto Sans Arabic,58,&H00FFFFFF,&H0000FFFF,&H00101010,&H88000000,-1,0,0,0,100,100,0,0,1,5,2,2,60,60,290,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    def fmt_ts(sec):
        h = int(sec // 3600)
        m = int((sec % 3600) // 60)
        s = sec % 60
        return f"{h}:{m:02d}:{s:05.2f}"

    lines = [header]
    for t0, t1, txt in captions_timeline:
        # Pop-in scale tag (\fscx92\fscy92\t(0,110,\fscx100\fscy100)) for snappy kinetic feel
        anim_tag = r"{\fscx90\fscy90\t(0,110,\fscx100\fscy100)}"
        lines.append(f"Dialogue: 0,{fmt_ts(t0)},{fmt_ts(t1)},BroadcastAR,,0,0,0,,{anim_tag}{txt}")

    with open(out_ass, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def run_blender_shot(shot_id, num_frames, frames_dir):
    os.makedirs(frames_dir, exist_ok=True)
    env = os.environ.copy()
    env["LIBGL_ALWAYS_SOFTWARE"] = "1"
    cmd = [
        "xvfb-run", "-a", "-s", "-screen 0 1280x1920x24 +extension GLX +render -noreset",
        "blender", "-b", "-noaudio", "-P", SCENE_SCRIPT, "--",
        str(shot_id), str(num_frames), frames_dir, "anim"
    ]
    subprocess.run(cmd, env=env, check=True)


def compose_3d_thumbnail(out_png):
    thumb_dir = os.path.join(WORK_DIR, "thumb3d")
    os.makedirs(thumb_dir, exist_ok=True)
    env = os.environ.copy()
    env["LIBGL_ALWAYS_SOFTWARE"] = "1"
    subprocess.run([
        "xvfb-run", "-a", "-s", "-screen 0 1280x720x24 +extension GLX +render -noreset",
        "blender", "-b", "-noaudio", "-P", SCENE_SCRIPT, "--",
        "2", "60", thumb_dir, "thumb"
    ], env=env, check=True)

    raw_3d = os.path.join(thumb_dir, "thumb_raw_3d.png")
    # Overlay crisp 3-word Arabic mystery hook via headless Chrome while keeping the real 3D Blender exploded render dominant
    chrome = shutil.which("google-chrome") or shutil.which("chromium-browser") or "google-chrome"
    html_p = os.path.join(thumb_dir, "overlay.html")
    raw_url = "file://" + raw_3d
    html = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@900&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{
    width:1280px; height:720px; overflow:hidden; position:relative;
    background:#0B0D11 url('{raw_url}') center/cover no-repeat;
    font-family:'Cairo',sans-serif;
  }}
  .grad {{
    position:absolute; inset:0;
    background: linear-gradient(270deg, rgba(10,12,16,0.88) 0%, rgba(10,12,16,0.35) 48%, rgba(10,12,16,0.0) 100%);
  }}
  .copy {{
    position:absolute; right:54px; top:50%; transform:translateY(-50%);
    text-align:right;
  }}
  .l1 {{ font-size:92px; font-weight:900; color:#FFFFFF; line-height:1.05; text-shadow:0 8px 24px rgba(0,0,0,0.8); }}
  .l2 {{ font-size:104px; font-weight:900; color:#FF6B1A; line-height:1.05; text-shadow:0 8px 24px rgba(0,0,0,0.8); }}
</style></head><body>
  <div class="grad"></div>
  <div class="copy">
    <div class="l1">ماذا يوجد داخل</div>
    <div class="l2">الصندوق الأسود؟</div>
  </div>
</body></html>"""
    with open(html_p, "w", encoding="utf-8") as f:
        f.write(html)
    subprocess.run([
        chrome, "--headless=new", "--no-sandbox", "--disable-gpu",
        "--disable-dev-shm-usage", "--hide-scrollbars",
        "--window-size=1280,720", "--virtual-time-budget=2500",
        f"--screenshot={out_png}", "file://" + html_p
    ], check=True)


def main():
    seg_mp4s = []
    captions_timeline = []
    cursor_t = 0.0

    for sh in SHOTS:
        sid = sh["id"]
        s_dir = os.path.join(WORK_DIR, f"shot_{sid}")
        os.makedirs(s_dir, exist_ok=True)

        vo_mp3 = os.path.join(s_dir, "vo.mp3")
        sfx_wav = os.path.join(s_dir, "foley.wav")
        frames_dir = os.path.join(s_dir, "frames")
        seg_mp4 = os.path.join(WORK_DIR, f"seg_{sid}.mp4")

        generate_voice("ar-EG", "ar-EG-ShakirNeural", sh["narration"], vo_mp3)
        dur = probe_duration(vo_mp3) + 0.20
        num_frames = max(48, int(math.ceil(dur * 24)))
        exact_dur = num_frames / 24.0

        print(f"[SHOT {sid}] Rendering {num_frames} real 3D Blender frames ({exact_dur:.2f}s)...", flush=True)
        run_blender_shot(sid, num_frames, frames_dir)
        synthesize_pure_foley_wav(sh["sfx_type"], exact_dur, sfx_wav)

        # Build caption timings across this shot
        caps = sh["captions"]
        slice_d = exact_dur / len(caps)
        for idx, c_txt in enumerate(caps):
            captions_timeline.append((cursor_t + idx * slice_d + 0.05, cursor_t + (idx + 1) * slice_d - 0.05, c_txt))
        cursor_t += exact_dur

        # Mix Voiceover (100%) + Pure Physical Foley SFX (-13dB, ZERO MUSIC) & encode 1080x1920 segment
        subprocess.run([
            "ffmpeg", "-y",
            "-start_number", "1", "-framerate", "24", "-i", os.path.join(frames_dir, "frame_%04d.png"),
            "-i", vo_mp3,
            "-i", sfx_wav,
            "-filter_complex",
            "[0:v]scale=1080:1920:flags=lanczos,format=yuv420p[v];"
            "[1:a]volume=1.0[vo];[2:a]volume=0.28[sfx];"
            "[vo][sfx]amix=inputs=2:duration=first:dropout_transition=0[a]",
            "-map", "[v]", "-map", "[a]",
            "-t", f"{exact_dur:.2f}",
            "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-c:a", "aac", "-b:a", "160k",
            seg_mp4
        ], check=True)
        seg_mp4s.append(seg_mp4)

    concat_list = os.path.join(WORK_DIR, "concat.txt")
    with open(concat_list, "w", encoding="utf-8") as f:
        for sm in seg_mp4s:
            f.write(f"file '{sm}'\n")

    raw_joined = os.path.join(WORK_DIR, "joined_raw.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_list,
        "-c", "copy", raw_joined
    ], check=True)

    ass_path = os.path.join(WORK_DIR, "subtitles.ass")
    write_ass_subtitles(captions_timeline, ass_path)

    final_mp4 = os.path.join(WORK_DIR, "Standalone_3D_Pilot_BlackBox_1080x1920.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_joined,
        "-vf", f"ass={ass_path}",
        "-c:v", "libx264", "-preset", "fast", "-crf", "20",
        "-c:a", "copy", "-movflags", "+faststart",
        final_mp4
    ], check=True)

    final_thumb = os.path.join(WORK_DIR, "Standalone_3D_Pilot_Thumb_1280x720.png")
    compose_3d_thumbnail(final_thumb)

    # English & Spanish Dubs (0% Hebrew, 0% Ads)
    en_dub = os.path.join(WORK_DIR, "Standalone_3D_Pilot_Dub_en-US.mp3")
    generate_voice(
        "en-US", "en-US-AndrewMultilingualNeural",
        "A plane's black box isn't actually black—it's painted bright safety orange! Slice open its armor and you'll find solid titanium surrounding high-temperature silica insulation, shielding the memory chips inside from eleven-hundred-degree fireballs and thirty-four-hundred Gs of impact. Even six thousand meters deep on the ocean floor, its ultrasonic beacon pulses every second for thirty straight days to guide rescue crews.",
        en_dub
    )

    assets_txt = os.path.join(WORK_DIR, "ASSETS_3D.txt")
    with open(assets_txt, "w", encoding="utf-8") as f:
        for p in (final_mp4, final_thumb, en_dub):
            f.write(p + "\n")

    repo = os.environ.get("GITHUB_REPOSITORY", "loomcraft7575-debug/3-auto-projects")
    manifest = {
        "release_tag": "cloud-youtube-3d-v1",
        "rendered_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "engine": "Blender 3D Headless (bpy + EEVEE + Xvfb) + Physical Foley SFX (0% Music)",
        "product_ads_included": False,
        "music_included": False,
        "local_bandwidth_mb": 0.0,
        "mp4_bytes": os.path.getsize(final_mp4),
        "mp4_url": f"https://github.com/{repo}/releases/download/cloud-youtube-3d-v1/Standalone_3D_Pilot_BlackBox_1080x1920.mp4",
        "thumb_url": f"https://github.com/{repo}/releases/download/cloud-youtube-3d-v1/Standalone_3D_Pilot_Thumb_1280x720.png",
        "en_dub_url": f"https://github.com/{repo}/releases/download/cloud-youtube-3d-v1/Standalone_3D_Pilot_Dub_en-US.mp3",
    }
    m_path = os.path.join(ROOT, "docs", "data", "cloud_blender_3d_pilot.json")
    os.makedirs(os.path.dirname(m_path), exist_ok=True)
    with open(m_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print("BLENDER_3D_PILOT_COMPLETE:", json.dumps(manifest, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
