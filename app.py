import streamlit as st
import re

st.set_page_config(page_title="Phishing Detector", page_icon="🔐", layout="centered")

st.markdown("""
<style>
.pill {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 500;
    margin: 3px;
}
.metric-row {
    display: flex;
    gap: 12px;
    margin: 1rem 0;
}
.metric-card {
    flex: 1;
    background: "#1e40af;
    border-radius: 10px;
    padding: 14px 16px;
    text-align: center;
}
.metric-label {
    font-size: 11px;
    color: #888;
    letter-spacing: 0.05em;
    margin-bottom: 4px;
}
.metric-value {
    font-size: 26px;
    font-weight: 600;
    color: #111;
}
</style>
""", unsafe_allow_html=True)

KEYWORDS = [
    {"w": "urgent",              "weight": 1},
    {"w": "verify",              "weight": 1},
    {"w": "password",            "weight": 2},
    {"w": "bank",                "weight": 1},
    {"w": "login",               "weight": 1},
    {"w": "click here",          "weight": 1},
    {"w": "account suspended",   "weight": 2},
    {"w": "confirm your",        "weight": 1},
    {"w": "security alert",      "weight": 2},
    {"w": "update now",          "weight": 1},
    {"w": "expires",             "weight": 1},
    {"w": "winner",              "weight": 1},
    {"w": "congratulations",     "weight": 1},
    {"w": "free",                "weight": 1},
    {"w": "claim your",          "weight": 2},
    {"w": "verify your identity","weight": 2},
    {"w": "unusual activity",    "weight": 2},
    {"w": "limited time",        "weight": 1},
    {"w": "act now",             "weight": 1},
]

SAMPLE_EMAIL = """Subject: URGENT: Your account has been suspended!

Dear Customer,

We have detected unusual activity on your bank account. You must verify your identity immediately or your account will be permanently closed.

Click here to confirm your details: http://secure-bank-verify.ru/login

Your account expires in 24 hours. Act now to avoid losing access.

Congratulations — you may also claim your free $500 prize!

Security Alert Team"""

st.title("🔐 Phishing Detector")
st.caption("Paste email content below to analyze for phishing indicators.")

col1, col2 = st.columns([4, 1])
with col2:
    if st.button("Load sample"):
        st.session_state["email_text"] = SAMPLE_EMAIL

email_text = st.text_area(
    "📧 Email content",
    value=st.session_state.get("email_text", ""),
    height=180,
    placeholder="Paste the full email here — headers, body, links...",
    key="email_input"
)

col_a, col_b = st.columns([3, 1])
with col_a:
    analyze = st.button("🔍 Analyze email", use_container_width=True, type="primary")
with col_b:
    if st.button("Clear", use_container_width=True):
        st.session_state["email_text"] = ""
        st.rerun()

if analyze and email_text.strip():
    lower = email_text.lower()
    score = 0
    hits = []

    for kw in KEYWORDS:
        if kw["w"] in lower:
            score += kw["weight"]
            hits.append(kw)

    urls = re.findall(r'https?://\S+', email_text, re.IGNORECASE)
    wwws = re.findall(r'www\.\S+', email_text, re.IGNORECASE)
    all_links = list(set(urls + wwws))
    suspicious = [u for u in all_links if re.search(r'\.(ru|xyz|tk|ml|cf|ga|gq)\b', u, re.I) or re.search(r'\d{4,}', u)]

    if all_links:
        score += min(len(all_links) * 2, 6)
    if suspicious:
        score += len(suspicious) * 2

    st.divider()

    if score == 0:
        st.success("✅ No threats detected — this email appears safe.")
    elif score <= 3:
        st.warning("⚠️ Moderate risk — some suspicious signals found. Proceed carefully.")
    elif score < 8:
        st.error("🚨 High risk — multiple phishing indicators detected.")
    else:
        st.error("🚨 Phishing (high confidence) — do NOT click links or provide any information.")

    st.markdown(
        f"""
        <div class="metric-row">
            <div class="metric-card">
                <div class="metric-label">RISK SCORE</div>
                <div class="metric-value">{score}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">KEYWORDS</div>
                <div class="metric-value">{len(hits)}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">LINKS</div>
                <div class="metric-value">{len(all_links)}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">CHARS</div>
                <div class="metric-value">{len(email_text)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Detected indicators")
    if not hits and not all_links:
        st.write("None found.")
    else:
        pills_html = ""
        for kw in hits:
            color = "#ffe0e0" if kw["weight"] >= 2 else "#fff3cd"
            text_color = "#a32d2d" if kw["weight"] >= 2 else "#854f0b"
            pills_html += f'<span class="pill" style="background:{color};color:{text_color};">{kw["w"]}</span>'
        for link in all_links:
            is_sus = link in suspicious
            color = "#ffe0e0" if is_sus else "#dbeafe"
            text_color = "#a32d2d" if is_sus else "#1e40af"
            display = link[:40] + "…" if len(link) > 40 else link
            pills_html += f'<span class="pill" style="background:{color};color:{text_color};">🔗 {display}</span>'
        st.markdown(pills_html, unsafe_allow_html=True)

    st.subheader("Recommendations")
    if score == 0:
        st.write("No action needed — this email looks clean.")
    elif score <= 3:
        st.write("• Verify the sender address matches the official domain.")
        st.write("• Hover over any links before clicking to check the real URL.")
        st.write("• When in doubt, contact the organization directly.")
    else:
        st.write("• Do not click any links or download attachments.")
        st.write("• Do not reply or provide personal information.")
        st.write("• Report this as phishing to your email provider.")
        st.write("• Delete the email immediately.")

elif analyze:
    st.warning("Please paste some email text first.")  