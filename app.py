"""
NextForm ♻️ — AI-Powered Waste Transformation & Sustainability Platform
Production-ready | Claude API (claude-sonnet-4-6) | Vision + Chat + Analysis
Deploy: Streamlit Community Cloud · Render · Hugging Face Spaces
"""

import streamlit as st
import anthropic
import base64
import json
import re
import os
import time
from typing import Optional

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(
    page_title="NextForm ♻️",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL CSS — Glassmorphism + enhanced AI card styles
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Inter:wght@300;400;600;700;800&display=swap');

/* ── Base ── */
.stApp {
    font-family: 'Inter', sans-serif;
    background:
        linear-gradient(rgba(9, 38, 23, 0.80), rgba(10, 60, 30, 0.55)),
        url("https://images.pexels.com/photos/3013440/pexels-photo-3013440.jpeg");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #f7fff7;
}

.block-container { padding-top: 28px; max-width: 1320px; }

/* ── Typography ── */
h1, h2, h3, h4, p, label, li { color: #f7fff7 !important; }

/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, rgba(255,255,255,0.18), rgba(255,255,255,0.07));
    padding: 55px 45px;
    border-radius: 34px;
    backdrop-filter: blur(22px);
    border: 1px solid rgba(255,255,255,0.30);
    box-shadow: 0 25px 60px rgba(0,0,0,0.30);
    min-height: 300px;
    display: flex; flex-direction: column; justify-content: center;
}
.brand {
    font-family: 'Playfair Display', serif;
    font-size: clamp(42px, 8vw, 72px);
    color: #f4fff3; line-height: 1;
}
.tagline { font-size: 24px; color: #dff6e5; font-weight: 800; margin-top: 18px; }
.quote   { font-size: 17px; color: #edfcef; margin-top: 16px; font-style: italic; }
.ai-badge {
    display: inline-block;
    background: linear-gradient(135deg, #52b788, #2d6a4f);
    color: #fff !important;
    padding: 6px 16px; border-radius: 20px;
    font-size: 13px; font-weight: 700;
    margin-top: 18px; letter-spacing: 0.5px;
}

/* ── Glass containers ── */
.glass {
    background: rgba(255,255,255,0.15);
    padding: 24px; border-radius: 24px;
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255,255,255,0.22);
    margin-top: 14px;
}

/* ── Score cards ── */
.score-grid {
    display: grid; grid-template-columns: repeat(4, 1fr);
    gap: 14px; margin: 20px 0;
}
.score-card {
    background: rgba(255,255,255,0.14);
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 20px;
    padding: 20px 16px; text-align: center;
    backdrop-filter: blur(12px);
}
.score-card .val {
    font-size: 36px; font-weight: 800;
    background: linear-gradient(135deg, #95d5b2, #52b788);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.score-card .lbl { font-size: 13px; color: #c8f7d8 !important; margin-top: 4px; }

/* ── Idea cards ── */
.idea-card {
    background: rgba(255,255,255,0.14);
    color: #ffffff !important;
    padding: 14px 20px; border-radius: 16px;
    margin: 10px 0;
    border: 1px solid rgba(255,255,255,0.22);
    backdrop-filter: blur(10px);
    font-weight: 600;
}

/* ── Inputs ── */
.stTextInput input, .stTextArea textarea {
    background: rgba(200,255,220,0.20) !important;
    color: white !important;
    border: 2px solid rgba(255,255,255,0.30) !important;
    border-radius: 16px !important; padding: 14px !important;
}
.stTextArea textarea { min-height: 90px !important; }

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    background: rgba(255,214,231,0.18) !important;
    border: 2px solid rgba(255,143,171,0.45) !important;
    border-radius: 20px !important; padding: 18px !important;
}
[data-testid="stFileUploaderDropzone"] {
    background: rgba(255,229,236,0.15) !important;
    border: 2px dashed rgba(255,143,171,0.55) !important;
    border-radius: 16px !important;
}
[data-testid="stFileUploaderDropzone"] * {
    color: #ffb3c6 !important; font-weight: 700 !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #d8f3dc, #95d5b2);
    color: #18392b;
    border-radius: 35px; border: none;
    padding: 14px 30px;
    font-weight: 800; font-size: 16px;
    transition: transform .15s, box-shadow .15s;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(82,183,136,0.45);
}

/* ── Chat bubbles ── */
.chat-user {
    background: rgba(82,183,136,0.25);
    border: 1px solid rgba(82,183,136,0.4);
    border-radius: 18px 18px 4px 18px;
    padding: 12px 18px; margin: 8px 0;
    max-width: 82%; margin-left: auto;
}
.chat-ai {
    background: rgba(255,255,255,0.13);
    border: 1px solid rgba(255,255,255,0.22);
    border-radius: 18px 18px 18px 4px;
    padding: 14px 18px; margin: 8px 0;
    max-width: 88%;
}
.chat-label { font-size: 11px; font-weight: 700;
    letter-spacing: .6px; margin-bottom: 5px; }
.chat-label.you { color: #95d5b2 !important; text-align: right; }
.chat-label.ai  { color: #c8f7d8 !important; }

/* ── Loading pulse ── */
@keyframes pulse-green {
    0%,100% { opacity:.6; transform: scale(1); }
    50% { opacity:1; transform: scale(1.06); }
}
.ai-thinking {
    display: inline-flex; align-items: center; gap: 10px;
    background: rgba(82,183,136,0.2);
    border: 1px solid rgba(82,183,136,0.35);
    border-radius: 14px; padding: 10px 18px;
    animation: pulse-green 1.6s ease-in-out infinite;
    font-weight: 600; color: #c8f7d8 !important;
}

/* ── SDG pills ── */
.sdg-pill {
    display: inline-block;
    background: rgba(82,183,136,0.25);
    border: 1px solid rgba(82,183,136,0.5);
    border-radius: 20px; padding: 5px 14px;
    font-size: 13px; font-weight: 700;
    margin: 4px 4px 4px 0;
    color: #c8f7d8 !important;
}

/* ── Sidebar API key ── */
[data-testid="stSidebar"] {
    background: rgba(9, 38, 23, 0.88) !important;
    backdrop-filter: blur(18px);
}
[data-testid="stSidebar"] * { color: #dff6e5 !important; }

/* ── Responsive ── */
@media (max-width: 768px) {
    .brand { font-size: 40px !important; }
    .tagline { font-size: 16px !important; }
    .hero { padding: 26px !important; min-height: auto !important; }
    .score-grid { grid-template-columns: repeat(2, 1fr) !important; }
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "last_analysis" not in st.session_state:
    st.session_state.last_analysis = None


# ─────────────────────────────────────────────────────────────────────────────
# API KEY RESOLUTION  (secrets → sidebar → env)
# ─────────────────────────────────────────────────────────────────────────────
def get_api_key() -> Optional[str]:
    """Return the Anthropic API key from whichever source is available."""
    # 1. Streamlit secrets (recommended for cloud deploy)
    try:
        return st.secrets["ANTHROPIC_API_KEY"]
    except (KeyError, FileNotFoundError):
        pass
    # 2. Environment variable (Render / HF Spaces)
    env_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if env_key:
        return env_key
    # 3. User-supplied in sidebar
    return st.session_state.get("user_api_key", "")


def build_client() -> Optional[anthropic.Anthropic]:
    key = get_api_key()
    if not key:
        return None
    return anthropic.Anthropic(api_key=key)


# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR — API key + quick tips
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Configuration")

    auto_key = bool(
        (lambda: st.secrets.get("ANTHROPIC_API_KEY") if hasattr(st, "secrets") else None)() or
        os.environ.get("ANTHROPIC_API_KEY")
    )
    if auto_key:
        st.success("✅ API key loaded from environment")
    else:
        raw = st.text_input(
            "Anthropic API Key",
            type="password",
            placeholder="sk-ant-...",
            help="Get yours at console.anthropic.com",
        )
        st.session_state["user_api_key"] = raw
        if raw:
            if raw.startswith("sk-ant-"):
                st.success("✅ Key accepted")
            else:
                st.error("⚠️ Key should start with sk-ant-")

    st.markdown("---")
    st.markdown("### 💬 Chat Prompts")
    examples = [
        "What can I make from old jeans?",
        "How profitable is recycling plastic bottles?",
        "Business ideas from coconut shells?",
        "Best upcycling ideas for newspapers?",
        "Which waste has the highest profit margin?",
    ]
    for ex in examples:
        if st.button(ex, key=f"ex_{ex[:20]}", use_container_width=True):
            st.session_state["prefill_chat"] = ex

    st.markdown("---")
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    st.markdown("---")
    st.markdown("""
    **Deploy on:**
    - [Streamlit Cloud](https://streamlit.io/cloud)
    - [Render](https://render.com)
    - [Hugging Face Spaces](https://huggingface.co/spaces)

    Set `ANTHROPIC_API_KEY` as an environment secret.
    """)


# ─────────────────────────────────────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────────────────────────────────────
hero_left, hero_right = st.columns([2, 4], gap="small")

with hero_left:
    greenlove = os.path.join(BASE_DIR, "greenlove.png")
    if os.path.exists(greenlove):
        st.image(greenlove, width=370)
    else:
        st.markdown(
            '<div style="font-size:120px;text-align:center;padding:40px 0;">♻️</div>',
            unsafe_allow_html=True,
        )

with hero_right:
    st.markdown("""
    <div class="hero">
        <div class="brand">NextForm</div>
        <div class="tagline">AI Waste Transformation & Opportunity Platform</div>
        <div class="quote">"Every discarded object holds the potential to take on a new form."</div>
        <div><span class="ai-badge">✦ Powered by Claude AI · Vision · Chat</span></div>
    </div>
    """, unsafe_allow_html=True)

st.write("")


# ─────────────────────────────────────────────────────────────────────────────
# AI CORE FUNCTIONS
# ─────────────────────────────────────────────────────────────────────────────

ANALYSIS_PROMPT = """You are NextForm, an expert sustainability and circular-economy AI assistant.
A user has provided a waste/discarded item. Analyze it deeply and return ONLY a valid JSON object — no markdown, no extra text.

JSON schema (fill every field):
{{
  "material_type": "string — primary material category",
  "reusability_score": integer 0-100,
  "sustainability_score": integer 0-100,
  "profitability_score": integer 0-100,
  "best_idea": "string — single best upcycled product name",
  "best_idea_description": "string — 2-sentence how-to for the best idea",
  "alternative_ideas": ["idea1", "idea2", "idea3", "idea4", "idea5"],
  "making_cost": "string — e.g. ₹40 – ₹90",
  "selling_price": "string — e.g. ₹150 – ₹300",
  "estimated_profit": "string — e.g. ₹80 – ₹200",
  "environmental_impact": "string — 2-3 sentences on eco benefit",
  "sdg_goals": ["SDG 12 – Responsible Consumption", "SDG X – ..."],
  "difficulty_level": "Beginner | Intermediate | Advanced",
  "time_to_make": "string — e.g. 1-2 hours",
  "tools_needed": ["tool1", "tool2", "tool3"]
}}

Item: {item}
"""

VISION_PROMPT = """You are NextForm, an AI sustainability assistant with computer-vision capability.
Examine this image of a discarded/waste item. Return ONLY a valid JSON object — no markdown, no extra text.
Identify the waste item, then give the same structured analysis as if you were given the item name.

JSON schema (fill every field):
{{
  "detected_item": "string — what item you see in the image",
  "material_type": "string — primary material",
  "reusability_score": integer 0-100,
  "sustainability_score": integer 0-100,
  "profitability_score": integer 0-100,
  "best_idea": "string — single best upcycled product name",
  "best_idea_description": "string — 2-sentence how-to",
  "alternative_ideas": ["idea1", "idea2", "idea3", "idea4", "idea5"],
  "making_cost": "string — e.g. ₹40 – ₹90",
  "selling_price": "string — e.g. ₹150 – ₹300",
  "estimated_profit": "string — e.g. ₹80 – ₹200",
  "environmental_impact": "string — 2-3 sentences on eco benefit",
  "sdg_goals": ["SDG 12 – Responsible Consumption", "SDG X – ..."],
  "difficulty_level": "Beginner | Intermediate | Advanced",
  "time_to_make": "string — e.g. 1-2 hours",
  "tools_needed": ["tool1", "tool2", "tool3"]
}}
"""

CHAT_SYSTEM = """You are NextForm AI, a friendly and expert sustainability assistant specialising in:
- Upcycling and waste transformation ideas
- Circular economy business opportunities
- Environmental impact and SDG alignment
- Cost and profitability estimates for waste-based products
- DIY step-by-step guidance for reuse projects

Respond in a warm, practical, and inspiring tone. Use bullet points and structure where helpful.
Always relate answers back to sustainability, community impact, and business potential.
Keep responses concise but rich — around 150-250 words unless more detail is requested."""


def safe_parse_json(raw: str) -> dict:
    """Strip markdown fences and parse JSON robustly."""
    text = re.sub(r"```(?:json)?", "", raw).strip().rstrip("`").strip()
    # Find first { ... last }
    start = text.find("{")
    end = text.rfind("}") + 1
    if start == -1 or end == 0:
        raise ValueError("No JSON object found in AI response.")
    return json.loads(text[start:end])


def analyze_item_text(client: anthropic.Anthropic, item_name: str) -> dict:
    """Send item name to Claude and get structured analysis."""
    prompt = ANALYSIS_PROMPT.format(item=item_name)
    resp = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1200,
        messages=[{"role": "user", "content": prompt}],
    )
    raw = resp.content[0].text
    return safe_parse_json(raw)


def analyze_item_image(client: anthropic.Anthropic, image_bytes: bytes, media_type: str, item_name: str = "") -> dict:
    """Send image (+ optional name) to Claude Vision and get structured analysis."""
    b64 = base64.standard_b64encode(image_bytes).decode("utf-8")
    content: list = [
        {
            "type": "image",
            "source": {"type": "base64", "media_type": media_type, "data": b64},
        },
        {"type": "text", "text": VISION_PROMPT + (f"\n\nUser also mentioned: {item_name}" if item_name else "")},
    ]
    resp = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1200,
        messages=[{"role": "user", "content": content}],
    )
    raw = resp.content[0].text
    return safe_parse_json(raw)


def chat_with_ai(client: anthropic.Anthropic, history: list, user_msg: str) -> str:
    """Multi-turn chat with NextForm AI."""
    messages = []
    for turn in history:
        messages.append({"role": "user", "content": turn["user"]})
        messages.append({"role": "assistant", "content": turn["assistant"]})
    messages.append({"role": "user", "content": user_msg})

    resp = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=800,
        system=CHAT_SYSTEM,
        messages=messages,
    )
    return resp.content[0].text


# ─────────────────────────────────────────────────────────────────────────────
# RESULT DISPLAY
# ─────────────────────────────────────────────────────────────────────────────

def display_analysis(data: dict):
    """Render full AI analysis result in the NextForm UI."""
    # Optional: show detected item name (vision mode)
    if "detected_item" in data:
        st.markdown(
            f'<div class="glass"><b>🔭 Detected item:</b> {data["detected_item"]}</div>',
            unsafe_allow_html=True,
        )
        st.write("")

    # Score cards
    rs = data.get("reusability_score", 0)
    ps = data.get("profitability_score", 0)
    ss = data.get("sustainability_score", 0)
    overall = round((rs + ps + ss) / 3)

    st.markdown(f"""
    <div class="score-grid">
        <div class="score-card"><div class="val">{rs}</div><div class="lbl">Reusability</div></div>
        <div class="score-card"><div class="val">{ps}</div><div class="lbl">Profitability</div></div>
        <div class="score-card"><div class="val">{ss}</div><div class="lbl">Sustainability</div></div>
        <div class="score-card"><div class="val">{overall}</div><div class="lbl">NextForm Score</div></div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.subheader("🔍 Item Understanding")
        st.markdown(f"**Material Type:** {data.get('material_type', '—')}")
        st.markdown(f"**Best Next Form:** {data.get('best_idea', '—')}")
        st.markdown(f"**Difficulty:** {data.get('difficulty_level', '—')}")
        st.markdown(f"**Time to Make:** {data.get('time_to_make', '—')}")

        if data.get("tools_needed"):
            st.markdown("**Tools Needed:** " + " · ".join(data["tools_needed"]))
        st.markdown('</div>', unsafe_allow_html=True)

        with st.expander("💡 How to make the best idea"):
            st.write(data.get("best_idea_description", "No description available."))

        st.subheader("♻️ Alternative Ideas")
        for idea in data.get("alternative_ideas", []):
            st.markdown(f'<div class="idea-card">♻️ {idea}</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.subheader("💰 Business Opportunity")
        st.markdown(f"**Making Cost:** {data.get('making_cost', '—')}")
        st.markdown(f"**Selling Price:** {data.get('selling_price', '—')}")
        st.markdown(f"**Estimated Profit:** {data.get('estimated_profit', '—')}")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="glass">', unsafe_allow_html=True)
        st.subheader("🌍 Environmental Impact")
        st.write(data.get("environmental_impact", "—"))

        st.subheader("🎯 SDG Alignment")
        for sdg in data.get("sdg_goals", []):
            st.markdown(f'<span class="sdg-pill">{sdg}</span>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Responsible Use Notice
    with st.expander("🤝 Responsible Use Notice"):
        st.write("""
        • AI analysis is for guidance only — verify costs with local market research.  
        • No user data is stored by NextForm.  
        • This platform supports SDG 12 (Responsible Consumption) and circular economy goals.  
        • Estimates vary by region, skill level, and materials availability.
        """)


# ─────────────────────────────────────────────────────────────────────────────
# SECTION 1 — INPUT + HOW IT WORKS
# ─────────────────────────────────────────────────────────────────────────────
left, right = st.columns([1, 1], gap="large")

with left:
    with st.container(border=True):
        st.subheader("🌱 Start Your Transformation")
        item_name = st.text_input(
            "Enter discarded item name",
            placeholder="e.g. old glass jar, plastic bottle, worn jeans",
        )
        uploaded_image = st.file_uploader(
            "Or upload an image of the item",
            type=["jpg", "jpeg", "png", "webp"],
        )
        if uploaded_image:
            st.image(uploaded_image, caption="Uploaded item", use_container_width=True)
        st.info("💡 The AI will detect waste type, suggest upcycled products, and estimate profit.")

with right:
    with st.container(border=True):
        st.subheader("⚙️ How It Works")
        st.write("""
        1. **Enter or upload** a discarded item.  
        2. **Claude AI** identifies the material type (text or image vision).  
        3. It suggests **5+ upcycled product ideas** with difficulty ratings.  
        4. Get **cost, selling price, and profit** estimates.  
        5. See **sustainability impact** and **UN SDG alignment**.  
        6. Ask follow-up questions in the **AI Chat** below.
        """)
        st.write("NextForm supports reuse, circular economy thinking, and responsible consumption.")

st.write("")

# ─────────────────────────────────────────────────────────────────────────────
# ANALYZE BUTTON
# ─────────────────────────────────────────────────────────────────────────────
if st.button("🔍 Analyze with AI", use_container_width=True, type="primary"):
    if not item_name and not uploaded_image:
        st.warning("Please enter an item name or upload an image.")
    else:
        client = build_client()
        if not client:
            st.error(
                "⚠️ No Anthropic API key found. "
                "Add one in the sidebar or set ANTHROPIC_API_KEY in your environment secrets."
            )
        else:
            loading_ph = st.empty()
            loading_ph.markdown(
                '<div class="ai-thinking">🤖 NextForm AI is analyzing your item…</div>',
                unsafe_allow_html=True,
            )
            try:
                if uploaded_image:
                    img_bytes = uploaded_image.read()
                    ext = uploaded_image.name.rsplit(".", 1)[-1].lower()
                    mime_map = {"jpg": "image/jpeg", "jpeg": "image/jpeg",
                                "png": "image/png", "webp": "image/webp"}
                    mime = mime_map.get(ext, "image/jpeg")
                    data = analyze_item_image(client, img_bytes, mime, item_name)
                else:
                    data = analyze_item_text(client, item_name)

                loading_ph.empty()
                st.session_state.last_analysis = data

                st.success("✅ AI Analysis Complete!")
                st.header("NextForm AI Analysis")
                display_analysis(data)

            except anthropic.AuthenticationError:
                loading_ph.empty()
                st.error("🔑 Invalid API key. Please check your key in the sidebar.")
            except anthropic.RateLimitError:
                loading_ph.empty()
                st.error("⏳ Rate limit reached. Please wait a moment and try again.")
            except anthropic.APIConnectionError:
                loading_ph.empty()
                st.error("🌐 Network error. Check your internet connection and retry.")
            except json.JSONDecodeError as e:
                loading_ph.empty()
                st.error(f"⚙️ AI returned an unexpected format. Try rephrasing the item name. ({e})")
            except Exception as e:
                loading_ph.empty()
                st.error(f"❌ Unexpected error: {e}")


st.divider()

# ─────────────────────────────────────────────────────────────────────────────
# SECTION 2 — AI CHAT
# ─────────────────────────────────────────────────────────────────────────────
st.subheader("🤖 NextForm AI Sustainability Assistant")
st.write("Ask anything about waste transformation, upcycling, or green business ideas.")

# Chat display
chat_container = st.container()
with chat_container:
    for turn in st.session_state.chat_history:
        st.markdown(
            f'<div class="chat-label you">YOU</div>'
            f'<div class="chat-user">{turn["user"]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="chat-label ai">✦ NEXTFORM AI</div>'
            f'<div class="chat-ai">{turn["assistant"]}</div>',
            unsafe_allow_html=True,
        )

# Prefill from sidebar example buttons
default_chat = st.session_state.pop("prefill_chat", "")

chat_input = st.text_area(
    "Your message",
    value=default_chat,
    placeholder="e.g. What can I make from old jeans? How profitable is recycling glass?",
    label_visibility="collapsed",
    key="chat_input_field",
)

chat_btn_col, _ = st.columns([1, 4])
with chat_btn_col:
    send_clicked = st.button("Send ✦", use_container_width=True)

if send_clicked and chat_input.strip():
    client = build_client()
    if not client:
        st.error("⚠️ API key required. Add one in the sidebar.")
    else:
        user_msg = chat_input.strip()
        thinking_ph = st.empty()
        thinking_ph.markdown(
            '<div class="ai-thinking">🤖 NextForm AI is thinking…</div>',
            unsafe_allow_html=True,
        )
        try:
            reply = chat_with_ai(client, st.session_state.chat_history, user_msg)
            thinking_ph.empty()
            st.session_state.chat_history.append({
                "user": user_msg,
                "assistant": reply,
            })
            st.rerun()

        except anthropic.AuthenticationError:
            thinking_ph.empty()
            st.error("🔑 Invalid API key.")
        except anthropic.RateLimitError:
            thinking_ph.empty()
            st.error("⏳ Rate limit hit. Please wait and try again.")
        except anthropic.APIConnectionError:
            thinking_ph.empty()
            st.error("🌐 Network error. Check your connection.")
        except Exception as e:
            thinking_ph.empty()
            st.error(f"❌ Chat error: {e}")


st.divider()

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; padding: 20px 0; opacity:.7; font-size:13px;">
    NextForm ♻️ · Powered by Claude AI · Built for circular economy & sustainability<br>
    Supporting UN SDG 12 — Responsible Consumption and Production
</div>
""", unsafe_allow_html=True)
