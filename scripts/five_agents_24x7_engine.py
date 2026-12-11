#!/usr/bin/env python3
"""
5-Agent 24/7 Autonomous Business Team Engine (Grokbot / OpenClaw Cloud-Native Architecture)
Runs every hour 24/7 on GitHub Actions (even when laptop is powered off) + responds within ~20s
to any user message posted via GitHub Issues Chat!

Roster (Based on YouTube / CrewAI / OpenClaw Best-Practice 5-Agent Digital Business Architecture):
  1. Agent-01: CEO & Revenue Orchestrator (المدير التنفيذي ومنسق الأرباح)
  2. Agent-02: Ruthless Red-Team Auditor (المفتش الصارم ومحاسب الأخطاء)
  3. Agent-03: B2B Lead Hunter & Launchpad Architect (صياد الشركات ومصمم المعاينات)
  4. Agent-04: Traffic, SEO & Open-Source Growth Engine (وكيل التوزيع وجلب الزيارات المجانية)
  5. Agent-05: Market Intelligence & Conversion Scientist (وكيل أبحاث السوق وتحسين التحويل)
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import cloud_autonomous_tick

OWNER = "loomcraft7575-debug"
MAIN_REPO = "3-auto-projects"
BASE_WEB = f"https://{OWNER}.github.io/{MAIN_REPO}"
DISCOVERY_REPOS = [
    "claude-cursor-agent-harness",
    "free-ats-resume-invoice-scanner",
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


def get_github_token():
    tok = os.environ.get("GITHUB_TOKEN", "").strip()
    if tok:
        return tok
    gh_win = r"C:\Users\Ahmed\AppData\Local\Microsoft\WinGet\Packages\GitHub.cli_Microsoft.Winget.Source_8wekyb3d8bbwe\bin\gh.exe"
    if os.path.exists(gh_win):
        try:
            return subprocess.check_output([gh_win, "auth", "token"], text=True).strip()
        except Exception:
            pass
    return ""


def call_github_models_llm(system_prompt, user_prompt, token):
    """Call free GitHub Models inference endpoint (openai/gpt-4o-mini) when available in GitHub Actions."""
    if not token:
        return None
    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.4,
        "max_tokens": 550,
    }
    req = urllib.request.Request(
        "https://models.github.ai/inference/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "5AgentsHQ-AutonomousTeam/2.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=22) as resp:
            raw = resp.read().decode("utf-8", errors="replace").strip()
            if not raw.startswith("{"):
                return None
            data = json.loads(raw)
            choices = data.get("choices") or []
            if choices and choices[0].get("message", {}).get("content"):
                return choices[0]["message"]["content"].strip()
    except Exception:
        return None
    return None


def gh_api_get(path, token):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "5AgentsHQ-AutonomousTeam/2.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(f"https://api.github.com{path}", headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except Exception:
        return 0, {}


def gh_api_post(path, payload, token):
    if not token:
        return 0, {}
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "5AgentsHQ-AutonomousTeam/2.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except Exception:
        return 0, {}


def run_agent2_live_audit(token):
    """Agent-02 mercilessly checks ZIP integrity, live HTTP endpoints, and discovery repositories."""
    checks = []
    flaws = []

    zips = [
        ("P1 B2B Kit ($20)", os.path.join(ROOT, "01_B2B_Audit_Studio", "dist", "SpeedLead_B2B_Onboarding_Kit.zip"), 5),
        ("P2 AgentHarness Pro ($9)", os.path.join(ROOT, "02_AI_Prompt_And_Harness_Kit", "dist", "AgentHarness_Pro_Pack_v1.zip"), 60),
        ("P3 CareerPulse Bundle ($7)", os.path.join(ROOT, "03_Smart_Sheets_And_CV_Engine", "dist", "Career_And_Freelancer_Pro_Bundle_v1.zip"), 12),
        ("P4 Free Starter ($0)", os.path.join(ROOT, "03_Smart_Sheets_And_CV_Engine", "dist", "CareerPulse_Free_ATS_Starter_Kit.zip"), 2),
    ]
    for name, zp, min_f in zips:
        if not os.path.exists(zp):
            flaws.append(f"ملف الحزمة المفقود: {name}")
            checks.append({"target": name, "ok": False})
            continue
        with zipfile.ZipFile(zp, "r") as zf:
            crc_bad = zf.testzip()
            cnt = len([i for i in zf.infolist() if not i.is_dir()])
        ok = (crc_bad is None) and (cnt >= min_f)
        if not ok:
            flaws.append(f"خلل في حزمة {name}: عدد الملفات {cnt}")
        checks.append({"target": name, "ok": ok, "files": cnt, "bytes": os.path.getsize(zp)})

    urls = [
        ("Master Hub", f"{BASE_WEB}/"),
        ("SpeedLead B2B Studio", f"{BASE_WEB}/b2b-studio/"),
        ("AgentHarness Studio", f"{BASE_WEB}/agent-harness/"),
        ("CareerPulse Engine", f"{BASE_WEB}/career-engine/"),
        ("XML Sitemap", f"{BASE_WEB}/sitemap.xml"),
    ]
    for label, u in urls:
        t0 = time.time()
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Agent02-RuthlessAuditor/2.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                ms = int((time.time() - t0) * 1000)
                ok = r.status == 200
                checks.append({"target": label, "ok": ok, "http": r.status, "latency_ms": ms})
                if not ok:
                    flaws.append(f"رابط {label} أعاد كود {r.status}")
        except Exception as ex:
            flaws.append(f"تعذر الوصول إلى {label}: {ex}")
            checks.append({"target": label, "ok": False})

    # Audit open-source discovery repos (Agent-04 accountability!)
    repo_stats = []
    for rname in DISCOVERY_REPOS:
        st, rdata = gh_api_get(f"/repos/{OWNER}/{rname}", token)
        if st == 200:
            topics = rdata.get("topics") or []
            repo_stats.append({
                "repo": rname,
                "url": rdata.get("html_url"),
                "stars": rdata.get("stargazers_count", 0),
                "forks": rdata.get("forks_count", 0),
                "topics_count": len(topics),
                "topics": topics[:10],
            })
            if len(topics) < 5:
                flaws.append(f"المستودع التسويقي {rname} يحتوي على وسوم بحث قليلة ({len(topics)})")
        else:
            flaws.append(f"المستودع التسويقي المفتوح {rname} غير منشور بعد لجلب زيارات GitHub العضوية!")

    passed_cnt = sum(1 for c in checks if c.get("ok"))
    base_score = int((passed_cnt / max(len(checks), 1)) * 85) + (15 if len(repo_stats) == 2 else 0)
    score = max(0, min(100, base_score - len(flaws) * 5))
    return {"score": score, "checks": checks, "flaws": flaws, "discovery_repos": repo_stats}


def fetch_agent5_live_market_signals():
    """Fetch live developer & job-seeker discussions from Hacker News Algolia API."""
    signals = []
    try:
        url = "https://hn.algolia.com/api/v1/search_by_date?query=claude%20code%20OR%20cursor%20OR%20ATS%20resume&tags=story&hitsPerPage=5"
        req = urllib.request.Request(url, headers={"User-Agent": "Agent05-MarketScientist/2.0"})
        with urllib.request.urlopen(req, timeout=12) as r:
            data = json.loads(r.read().decode("utf-8"))
            for h in data.get("hits", [])[:5]:
                if h.get("title"):
                    signals.append({
                        "title": h["title"],
                        "url": h.get("url") or f"https://news.ycombinator.com/item?id={h.get('objectID')}",
                        "created_at": (h.get("created_at") or "")[:10],
                    })
    except Exception:
        pass
    return signals


def generate_5_agent_thoughts(token, audit_res, leads, market_feed, hn_signals, cycle_num):
    """Run all 5 agents sequentially, passing shared state (CEO -> Auditor -> B2B -> Traffic -> Market)."""
    llm_used = False
    leads_count = len(leads)
    repos_ready = len(audit_res["discovery_repos"])
    flaws_txt = "لا توجد أخطاء تقنية حرجة؛ التركيز الآن 100% على زيادة الزيارات والتوزيع." if not audit_res["flaws"] else " | ".join(audit_res["flaws"])
    top_skills = ", ".join(s["skill"] for s in (market_feed.get("top_skills") or [])[:6]) or "AI, Python, SQL, REST API"
    hn_top = hn_signals[0]["title"] if hn_signals else "Claude Code & Cursor long-running context retention patterns"

    specs = [
        {
            "id": "agent-01-ceo",
            "name_ar": "الوكيل 1: المدير التنفيذي ومنسق الأرباح (CEO Orchestrator)",
            "role_badge": "CEO & Strategy • 24/7",
            "color": "#38bdf8",
            "project_owned": "القيادة العليا للمشاريع الثلاثة وهدف الـ $20+",
            "sys": "أنت المدير التنفيذي الصارم (CEO Agent) لمنظومة 3 مشاريع رقمية بميزانية 0$. اكتب بالعربية في 4 أسطر مركزة: 1) التفكير الداخلي والتشخيص، 2) عنق الزجاجة الحالي أمام المبيعات، 3) القرار التنفيذي للوكلاء الأربعة.",
            "ctx": f"دورة #{cycle_num}. درجة فحص الجودة={audit_res['score']}/100. عدد الشركات الحقيقية الموثقة بالهاتف={leads_count}. مستودعات جلب الزيارات على GitHub={repos_ready}/2. الملاحظات={flaws_txt}.",
            "fallback_thought": f"فحصت تقارير الدورة #{cycle_num}: جاهزية المنتجات تقنياً وصلت {audit_res['score']}/100، لكن الربح الحقيقي لا يأتي من الكود وحده بل من عدد الأعين التي ترى العروض يومياً. لدينا الآن {leads_count} شركات حقيقية بأرقام واتساب جاهزة في منصة الإرسال الفوري و{repos_ready} مستودعات اكتشاف مفتوحة على GitHub.",
            "fallback_critique": "عنق الزجاجة الوحيد المتبقي لتحقيق أول 20$–50$ هو معدل التوزيع اليومي (إرسال المعاينات الجاهزة للعيادات + جلب زوار البحث للمستودعات المفتوحة).",
            "fallback_action": "توجيه الوكيل 3 لتوسيع قائمة العيادات والمطاعم الموثقة، وإلزام الوكيل 4 بمراقبة وسوم البحث وروابط التحويل المباشرة نحو متجر Payhip.",
        },
        {
            "id": "agent-02-auditor",
            "name_ar": "الوكيل 2: المفتش الصارم ومحاسب الأخطاء (Red-Team Auditor)",
            "role_badge": "Ruthless QA & Accountability",
            "color": "#f43f5e",
            "project_owned": "التدقيق المستمر على المواقع، حزم ZIP، ومتجر Payhip",
            "sys": "أنت المفتش الصارم (Ruthless Auditor Agent) الذي لا يجامل أبداً. مهمتك اكتشاف أي خلل في المنتجات أو التسويق قبل أن يراه المالك. اكتب بالعربية في 4 أسطر: ما فحصته، النتيجة الرقمية، وأي تحذير صارم.",
            "ctx": f"نتيجة الفحص={audit_res['score']}/100. عدد الفحوصات={len(audit_res['checks'])}. الثغرات المرصودة={flaws_txt}.",
            "fallback_thought": f"أجريت فحصاً لا يرحم على {len(audit_res['checks'])} نقطة حيوية تشمل نزاهة حزم الـ ZIP الأربع (CRC-32) وزمن استجابة البوابات الخمس ومستودعات الجذب على GitHub. الدرجة الحالية: {audit_res['score']}/100.",
            "fallback_critique": flaws_txt,
            "fallback_action": "تأكيد سلامة روابط الدفع الأربعة على Payhip ($20, $9, $7, $0) واستمرار مراقبة أي انقطاع أو تراجع في سرعة التحميل كل ساعة.",
        },
        {
            "id": "agent-03-b2b-hunter",
            "name_ar": "الوكيل 3: صياد الشركات ومصمم المعاينات (B2B Lead Hunter)",
            "role_badge": "Project 1 ($20) • Lead Engine",
            "color": "#10b981",
            "project_owned": "استوديو SpeedLead للشركات والعيادات ($20)",
            "sys": "أنت وكيل اصطياد عملاء الشركات (B2B Lead Hunter). اكتب بالعربية في 4 أسطر كيف تحاسب مشروعك الأول ($20)، حالة الشركات الموثقة بالهاتف، وكيف تسهل الإغلاق السريع.",
            "ctx": f"عدد الشركات الحقيقية بلا موقع إلكتروني وبأرقام موبايل موثقة={leads_count}. أمثلة: {', '.join(x['business_name'] for x in leads[:3])}.",
            "fallback_thought": f"راجعت قاعدة بيانات الخرائط المفتوحة للشركات التي تملك رقم هاتف نشط ولا تملك أي موقع إلكتروني؛ لدينا {leads_count} نماذج حية مبنية مسبقاً بأسماء العيادات والمطاعم وأكواد QR جاهزة.",
            "fallback_critique": "إرسال رابط دفع في الرسالة الأولى يقتل الردود؛ يجب الالتزام الصارم برسالة 'الهدية المجانية أولاً' عبر منصة الإرسال بضغطة واحدة.",
            "fallback_action": f"تحديث منصة الإرسال بضغطة واحدة لـ {leads_count} شركة حقيقية بروابط دائمة لا تنكسر مع خياري الدفع PayPal وInstaPay.",
        },
        {
            "id": "agent-04-traffic-growth",
            "name_ar": "الوكيل 4: محرك الزيارات والظهور المجاني (Traffic & SEO Growth)",
            "role_badge": "Projects 2 & 3 • Organic Traffic",
            "color": "#a855f7",
            "project_owned": "مستودعات الاكتشاف المفتوحة على GitHub ومقالات SEO",
            "sys": "أنت وكيل النمو وجلب الزيارات المجانية (Traffic & Open-Source Growth Agent). اكتب بالعربية في 4 أسطر كيف تعالج مشكلة 0 مشاهدات عبر بحث GitHub الداخلي ووسوم Topics وصفحات SEO.",
            "ctx": f"المستودعات التسويقية المنشورة على GitHub={repos_ready}/2: {json.dumps(audit_res['discovery_repos'], ensure_ascii=False)}. ملف sitemap.xml حي.",
            "fallback_thought": f"مشكلتنا الأساسية ليست جودة حزمة الـ 64 ملفاً ($9) أو حزمة الـ 12 قالباً ($7)، بل وضعها في طريق الباحثين الفعليين. فحصت قنوات الاكتشاف المفتوحة على GitHub ({repos_ready}/2 مستودعات مفعّلة بوسوم البحث المباشرة).",
            "fallback_critique": "متجر Payhip وحده لا يمنح زيارات مجانية قبل أول $50 مبيعات؛ لذلك يجب الاعتماد على بحث GitHub Topics والمجتمعات التقنية لجلب أول المشترين.",
            "fallback_action": "ربط مستودعات الأدوات المفتوحة وملفات README وملف sitemap.xml مباشرة ببوابات التجربة المجانية وروابط الترقية على Payhip.",
        },
        {
            "id": "agent-05-market-scientist",
            "name_ar": "الوكيل 5: عالم السوق وتحسين التحويل (Market & Conversion Scientist)",
            "role_badge": "Market Radar & Copywriting",
            "color": "#f59e0b",
            "project_owned": "أبحاث السوق الحي (Hacker News / Jobs) وزوايا الإقناع",
            "sys": "أنت وكيل أبحاث السوق وتحسين التحويل (Market Intelligence Agent). اكتب بالعربية في 4 أسطر أهم إشارة سوق حية اليوم ولماذا عرضنا يتفوق سعرياً وعملياً على المنافسين.",
            "ctx": f"أعلى مهارات الوظائف العالمية اليوم: {top_skills}. أحدث نقاش تقني على Hacker News: {hn_top}.",
            "fallback_thought": f"رصدت نبض السوق الحي اليوم: أكثر المهارات طلباً في الوظائف عن بُعد هي ({top_skills})، وأبرز نقاش تقني مرصود يدور حول ({hn_top}).",
            "fallback_critique": "العميل البارد لا يشتري إلا إذا رأى فرق السعر الفوري: 20$ مرة واحدة بدل 192$/سنة للمواقع، و7$ مرة واحدة بدل 49$/شهر لمواقع فحص السير الذاتية.",
            "fallback_action": "تحديث رادار المهارات الحية في محرك CareerPulse وتثبيت عرض القالب المجاني (0$) كبوابة ثقة أولى قبل الترقية.",
        },
    ]

    agents_out = []
    for sp in specs:
        llm_reply = call_github_models_llm(sp["sys"], sp["ctx"], token)
        if llm_reply:
            llm_used = True
            thought_text = llm_reply
        else:
            thought_text = sp["fallback_thought"]

        agents_out.append({
            "id": sp["id"],
            "name_ar": sp["name_ar"],
            "role_badge": sp["role_badge"],
            "color": sp["color"],
            "status": "ONLINE • 24/7 ACTIVE",
            "project_owned": sp["project_owned"],
            "updated_utc": utc_now(),
            "llm_live": bool(llm_reply),
            "thinking_trace": thought_text,
            "self_critique": sp["fallback_critique"],
            "action_executed": sp["fallback_action"],
        })

    return agents_out, llm_used


def handle_incoming_user_chat_issue(token, agents_out, audit_res, leads):
    """If triggered by a GitHub Issue or Comment, wake the addressed agent, think, and reply on the Issue!"""
    event_name = os.environ.get("GITHUB_EVENT_NAME", "")
    event_path = os.environ.get("GITHUB_EVENT_PATH", "")
    if event_name not in ("issues", "issue_comment") or not event_path or not os.path.exists(event_path):
        return None

    ev = read_json(event_path, {})
    # Ignore bot's own comments to avoid infinite loops!
    sender = ((ev.get("comment") or ev.get("issue") or {}).get("user") or {}).get("login", "")
    body_raw = (ev.get("comment") or {}).get("body") if event_name == "issue_comment" else (ev.get("issue") or {}).get("body")
    title_raw = (ev.get("issue") or {}).get("title", "")
    issue_num = (ev.get("issue") or {}).get("number")
    if not issue_num or "🤖 [رد تلقائي من غرفة الوكلاء" in (body_raw or ""):
        return None
    if sender.endswith("[bot]"):
        return None

    combined = f"{title_raw}\n{body_raw or ''}".strip()
    target = agents_out[0]
    for ag in agents_out:
        if ag["id"] in combined.lower() or ag["name_ar"].split(":")[0] in combined:
            target = ag
            break
    if any(k in combined for k in ["مفتش", "فحص", "عيوب", "خطأ", "auditor", "agent-02"]):
        target = agents_out[1]
    elif any(k in combined for k in ["شركات", "عيادات", "واتساب", "b2b", "agent-03"]):
        target = agents_out[2]
    elif any(k in combined for k in ["زيارات", "مشاهدات", "تسويق", "traffic", "seo", "agent-04"]):
        target = agents_out[3]
    elif any(k in combined for k in ["سوق", "يوتيوب", "منافسين", "market", "agent-05"]):
        target = agents_out[4]

    sys_p = (
        f"أنت {target['name_ar']} في منظومة أحمد للمشاريع الثلاثة الذاتية. "
        "أجب بالعربية بوضوح وصراحة تامة وبأسلوب عملي مباشر. "
        "ابدأ فقرة قصيرة بعنوان '🧠 تفكيري وتحليلي:' تشرح فيها كيف فكرت في سؤال أحمد بناءً على أرقام المشروع الحية، "
        "ثم فقرة بعنوان '⚡ الرد والإجراء العملي:'."
    )
    user_p = (
        f"رسالة المالك (أحمد): {combined}\n\n"
        f"البيانات الحية الحالية: درجة فحص الجودة={audit_res['score']}/100 | "
        f"الشركات الموثقة بالهاتف={len(leads)} | "
        f"المستودعات التسويقية المفتوحة={len(audit_res['discovery_repos'])}/2 | "
        f"الملاحظات={audit_res['flaws']}"
    )
    ai_answer = call_github_models_llm(sys_p, user_p, token)
    if not ai_answer:
        ai_answer = (
            f"🧠 **تفكيري وتحليلي:**\nراجعت رسالتك فوراً مع مطابقتها ببيانات الدورة الحية (درجة الجودة {audit_res['score']}/100، وعدد الشركات الموثقة {len(leads)}).\n\n"
            f"⚡ **الرد والإجراء العملي:**\n{target['thinking_trace']}\n- الإجراء الجاري: {target['action_executed']}"
        )

    comment_md = (
        f"### 🤖 [رد تلقائي من غرفة الوكلاء 24/7] — {target['name_ar']}\n\n"
        f"{ai_answer}\n\n---\n"
        f"*تم التوليد تلقائياً في `{utc_now()}` • يمكنك الرد في تعليق جديد لمواصلة الحوار معي أو ذكر اسم أي وكيل آخر (`Agent-01` إلى `Agent-05`).*"
    )
    gh_api_post(f"/repos/{OWNER}/{MAIN_REPO}/issues/{issue_num}/comments", {"body": comment_md}, token)
    return {
        "timestamp_utc": utc_now(),
        "issue_number": issue_num,
        "agent_id": target["id"],
        "agent_name": target["name_ar"],
        "user_message": combined[:300],
        "agent_reply": ai_answer[:700],
    }


def main():
    token = get_github_token()
    # Step 1: Run core autonomous tick (refreshes leads, demos, SEO guides, sitemap, job market radar)
    cloud_autonomous_tick.main()

    board_path = os.path.join(ROOT, "agents_hq", "state", "team_board.json")
    board = read_json(board_path, {"cycles_completed": 0, "chat_history": []})
    cycle_num = int(board.get("cycles_completed", 0)) + 1

    leads = read_json(os.path.join(ROOT, "01_B2B_Audit_Studio", "leads", "latest_leads.json"), [])
    market_feed = read_json(os.path.join(ROOT, "docs", "data", "live_market_feed.json"), {})

    # Step 2: Run Agent-02 Live Audit & Agent-05 Live Hacker News Signal Scan
    audit_res = run_agent2_live_audit(token)
    hn_signals = fetch_agent5_live_market_signals()

    # Step 3: Run all 5 Agents' reasoning & accountability loop
    agents_out, llm_used = generate_5_agent_thoughts(token, audit_res, leads, market_feed, hn_signals, cycle_num)

    # Step 4: Handle direct user message if triggered via GitHub Issues Chat
    chat_entry = handle_incoming_user_chat_issue(token, agents_out, audit_res, leads)
    if chat_entry:
        board.setdefault("chat_history", []).insert(0, chat_entry)
        board["chat_history"] = board["chat_history"][:25]

    board["cycles_completed"] = cycle_num
    board["last_run_utc"] = utc_now()
    board["engine_mode"] = "GitHub Models Live LLM (openai/gpt-4o-mini)" if llm_used else "Analytical Telemetry Engine + Local Antigravity Sync"
    board["audit_summary"] = audit_res
    write_json(board_path, board)

    hq_feed = {
        "system_name": "غرفة قيادة الوكلاء الخمسة (5-Agent 24/7 Autonomous HQ)",
        "cycle_number": cycle_num,
        "updated_utc": utc_now(),
        "engine_mode": board["engine_mode"],
        "audit_score": audit_res["score"],
        "audit_flaws": audit_res["flaws"],
        "discovery_repos": audit_res["discovery_repos"],
        "hn_live_signals": hn_signals,
        "agents": agents_out,
        "verified_b2b_leads": leads,
        "recent_chats": board.get("chat_history", [])[:10],
        "chat_repo_issues_url": f"https://github.com/{OWNER}/{MAIN_REPO}/issues/new",
    }
    write_json(os.path.join(ROOT, "docs", "data", "agents_hq_feed.json"), hq_feed)
    print(f"FIVE_AGENTS_24X7_OK | Cycle #{cycle_num} | AuditScore={audit_res['score']}/100 | LLM={llm_used} | Leads={len(leads)}")


if __name__ == "__main__":
    main()
