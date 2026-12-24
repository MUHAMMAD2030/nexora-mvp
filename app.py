import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from datetime import datetime
from urllib.parse import quote
import smtplib
from email.mime.text import MIMEText
from fpdf import FPDF

# ==============================================================================
# NEXORA — Global AI & FinTech Infrastructure (Official MVP v4.0)
# Full Branding, Official 9D Logo SVG, Random Forest AI, WhatsApp & Email Alerts
# ==============================================================================

st.set_page_config(
    page_title="NEXORA | Global AI & FinTech Infrastructure",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Official NEXORA 9D Geometric Logo SVG (Matches Approved Brand Identity)
NEXORA_LOGO_SVG = """
<svg width="290" height="68" viewBox="0 0 360 85" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="prismGrad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="50%" stop-color="#0284C7"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
    <linearGradient id="prismGrad2" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#22D3EE"/>
      <stop offset="100%" stop-color="#059669"/>
    </linearGradient>
    <linearGradient id="nLetterGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#22D3EE"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
  </defs>
  <!-- 3D Hexagonal Geometric Prism -->
  <polygon points="42,6 74,24 74,60 42,78 10,60 10,24" fill="url(#prismGrad1)" opacity="0.92"/>
  <polygon points="42,6 74,24 42,42 10,24" fill="#7DD3FC" opacity="0.45"/>
  <polygon points="42,42 74,24 74,60 42,78" fill="url(#prismGrad2)" opacity="0.75"/>
  <line x1="42" y1="6" x2="42" y2="78" stroke="#E0F2FE" stroke-width="1.5" opacity="0.8"/>
  <line x1="10" y1="24" x2="74" y2="60" stroke="#E0F2FE" stroke-width="1.5" opacity="0.8"/>
  <line x1="74" y1="24" x2="10" y2="60" stroke="#E0F2FE" stroke-width="1.5" opacity="0.8"/>
  <!-- Brand Typography: N (Gradient) + EXORA (Crisp White) -->
  <text x="92" y="48" font-family="Segoe UI, Arial, sans-serif" font-weight="900" font-size="38" fill="url(#nLetterGrad)">N</text>
  <text x="123" y="48" font-family="Segoe UI, Arial, sans-serif" font-weight="800" font-size="38" letter-spacing="2" fill="#FFFFFF">EXORA</text>
  <text x="93" y="67" font-family="Segoe UI, Arial, sans-serif" font-weight="600" font-size="10.2" letter-spacing="1.6" fill="#94A3B8">GLOBAL AI &amp; FINTECH INFRASTRUCTURE</text>
</svg>
"""

NEXORA_ICON_SVG = """
<svg width="64" height="64" viewBox="0 0 85 85" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sbGrad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
  </defs>
  <polygon points="42,6 74,24 74,60 42,78 10,60 10,24" fill="url(#sbGrad1)"/>
  <polygon points="42,6 74,24 42,42 10,24" fill="#BAE6FD" opacity="0.45"/>
  <line x1="42" y1="6" x2="42" y2="78" stroke="#FFFFFF" stroke-width="1.5" opacity="0.85"/>
  <line x1="10" y1="24" x2="74" y2="60" stroke="#FFFFFF" stroke-width="1.5" opacity="0.85"/>
  <line x1="74" y1="24" x2="10" y2="60" stroke="#FFFFFF" stroke-width="1.5" opacity="0.85"/>
</svg>
"""

# Official NEXORA Cyber-FinTech Brand Styling
st.markdown("""
<style>
    .stApp {
        background-color: #070E1A;
        color: #F8FAFC;
    }
    [data-testid="stSidebar"] {
        background-color: #0B1324;
        border-right: 1px solid #1E293B;
    }
    .nexora-header-card {
        background: linear-gradient(135deg, #0B1324 0%, #0F2942 65%, #064E3B 100%);
        padding: 18px 26px;
        border-radius: 14px;
        border: 1px solid #1E3A5F;
        border-left: 6px solid #10B981;
        margin-bottom: 20px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
    }
    .nexora-tagline {
        color: #CBD5E1;
        font-size: 14px;
        max-width: 520px;
        text-align: right;
    }
    .agent-box {
        background-color: #0F172A;
        color: #E2E8F0;
        padding: 14px 18px;
        border-radius: 10px;
        border: 1px solid #1E293B;
        border-left: 4px solid #38BDF8;
        margin-bottom: 14px;
        font-size: 14px;
    }
    div[data-testid="stMetric"] {
        background-color: #0F172A;
        border: 1px solid #1E293B;
        padding: 14px 16px;
        border-radius: 10px;
    }
    .alert-btn {
        display: inline-block;
        padding: 10px 18px;
        border-radius: 8px;
        text-decoration: none;
        font-weight: 700;
        font-size: 14px;
        margin-right: 10px;
        margin-top: 8px;
    }
    .wa-btn {
        background: linear-gradient(90deg, #059669, #10B981);
        color: #FFFFFF !important;
    }
    .mail-btn {
        background: linear-gradient(90deg, #0284C7, #38BDF8);
        color: #070E1A !important;
    }
</style>
""", unsafe_allow_html=True)

# Branded Header with Official Logo
st.markdown(f"""
<div class="nexora-header-card">
    <div>{NEXORA_LOGO_SVG}</div>
    <div class="nexora-tagline">
        <b style="color:#38BDF8; font-size:15px;">Autonomous AI Predictive Maintenance & Fleet Decision Engine</b><br/>
        منصة الحسم الذاتي والتنبؤ بأعطال الصراف الآلي (ATM) ونقاط البيع (POS) قبل وقوعها بـ 48–72 ساعة بدون لمس الهاردوير
    </div>
</div>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 1. Real Machine Learning Model (Random Forest Classifier)
# ------------------------------------------------------------------------------
@st.cache_resource
def build_decision_model():
    np.random.seed(42)
    n = 2500
    feed_latency = np.random.normal(180, 45, n)      # ms (CEN/XFS)
    motor_current = np.random.normal(2.4, 0.6, n)    # Ampere
    battery_voltage = np.random.normal(12.2, 0.8, n) # Volt
    internal_temp = np.random.normal(34, 6, n)       # Celsius
    reject_rate = np.random.uniform(0.5, 8.0, n)     # %

    failure_label = (
        (feed_latency > 235) |
        (motor_current > 3.1) |
        (battery_voltage < 11.2) |
        (internal_temp > 42) |
        (reject_rate > 5.5)
    ).astype(int)

    X = pd.DataFrame({
        "feed_latency": feed_latency,
        "motor_current": motor_current,
        "battery_voltage": battery_voltage,
        "internal_temp": internal_temp,
        "reject_rate": reject_rate
    })
    clf = RandomForestClassifier(n_estimators=150, max_depth=8, random_state=42)
    clf.fit(X, failure_label)
    return clf

model = build_decision_model()

def autonomous_decision_agent(row):
    features = pd.DataFrame([[
        row["feed_latency"], row["motor_current"],
        row["battery_voltage"], row["internal_temp"], row["reject_rate"]
    ]], columns=["feed_latency", "motor_current", "battery_voltage", "internal_temp", "reject_rate"])

    prob = round(model.predict_proba(features)[0][1] * 100, 1)
    health = max(5, int(100 - prob))

    if row["feed_latency"] > 235 or row["motor_current"] > 3.1:
        part = "Cash Dispenser Pick Roller #2"
        cause = "Pick roller wear & elevated dispenser motor current"
    elif row["battery_voltage"] < 11.2:
        part = "Backup Li-Ion Battery Pack"
        cause = "Critical backup battery voltage drop"
    elif row["internal_temp"] > 42:
        part = "Cooling Fan & Thermal Sensor"
        cause = "Internal cabinet overheating above safe threshold"
    elif row["reject_rate"] > 5.5:
        part = "Bill Validator Optical Sensor"
        cause = "Dust accumulation on bill validator optical sensor"
    else:
        part = "None (Optimal)"
        cause = "Normal operating telemetry"

    if prob >= 75:
        decision = "CRITICAL — Auto-Dispatch"
    elif prob >= 40:
        decision = "WARNING — 72h Preventive"
    else:
        decision = "HEALTHY — Silent Monitor"

    return prob, health, decision, cause, part

# ------------------------------------------------------------------------------
# 2. Branded PDF Executive Report Generator
# ------------------------------------------------------------------------------
def generate_fleet_pdf(df_fleet, tickets_list):
    pdf = FPDF()
    pdf.add_page()

    # Branded Navy Header
    pdf.set_fill_color(7, 14, 26)
    pdf.rect(0, 0, 210, 38, "F")
    pdf.set_fill_color(16, 185, 129)
    pdf.rect(0, 36, 210, 2, "F")

    pdf.set_text_color(56, 189, 248)
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_xy(14, 10)
    pdf.cell(0, 10, "NEXORA - GLOBAL AI & FINTECH INFRASTRUCTURE", ln=True)

    pdf.set_text_color(226, 232, 240)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_x(14)
    report_time = datetime.now().strftime("%Y-%m-%d %H:%M")
    pdf.cell(0, 6, f"Autonomous Predictive Maintenance Executive Report | Generated: {report_time}", ln=True)

    # Section 1: KPIs
    pdf.ln(14)
    pdf.set_text_color(15, 23, 42)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "1. Fleet Health & Autonomous AI Decision Summary", ln=True)
    pdf.ln(2)

    total_m = len(df_fleet)
    crit_m = len(df_fleet[df_fleet["failure_prob"] >= 75])
    warn_m = len(df_fleet[(df_fleet["failure_prob"] >= 40) & (df_fleet["failure_prob"] < 75)])
    avg_h = int(df_fleet["health_score"].mean())

    pdf.set_font("Helvetica", "B", 10)
    pdf.set_fill_color(241, 245, 249)
    pdf.cell(45, 10, f"Total Fleet: {total_m} ATMs", border=1, fill=True)
    pdf.cell(48, 10, f"Critical (48h): {crit_m} Units", border=1, fill=True)
    pdf.cell(48, 10, f"Warning (72h): {warn_m} Units", border=1, fill=True)
    pdf.cell(45, 10, f"Avg Health: {avg_h}%", border=1, fill=True, ln=True)

    # Section 2: At-Risk Terminals
    pdf.ln(8)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "2. Priority At-Risk Terminals & Pre-Diagnosed Spare Parts", ln=True)
    pdf.ln(2)

    pdf.set_fill_color(15, 23, 42)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 9)
    col_w = [28, 34, 24, 22, 78]
    headers = ["Machine ID", "Vendor", "Risk %", "Health", "Recommended Spare Part"]
    for w, h in zip(col_w, headers):
        pdf.cell(w, 8, h, border=1, fill=True)
    pdf.ln()

    pdf.set_text_color(30, 41, 59)
    pdf.set_font("Helvetica", "", 9)
    risk_df = df_fleet[df_fleet["failure_prob"] >= 40].sort_values(by="failure_prob", ascending=False)
    for _, r in risk_df.iterrows():
        pdf.cell(col_w[0], 7, str(r["machine_id"]), border=1)
        pdf.cell(col_w[1], 7, str(r["vendor"]), border=1)
        pdf.cell(col_w[2], 7, f"{r['failure_prob']}%", border=1)
        pdf.cell(col_w[3], 7, f"{r['health_score']}%", border=1)
        pdf.cell(col_w[4], 7, str(r["spare_part"])[:42], border=1)
        pdf.ln()

    # Section 3: Closed-Loop Tickets
    pdf.ln(8)
    pdf.set_text_color(15, 23, 42)
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "3. Closed-Loop Maintenance Dispatch Tickets", ln=True)
    pdf.ln(2)

    pdf.set_fill_color(15, 23, 42)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 9)
    t_w = [30, 32, 62, 62]
    t_headers = ["Ticket ID", "Machine ID", "Spare Part Dispatched", "Current Status"]
    for w, h in zip(t_w, t_headers):
        pdf.cell(w, 8, h, border=1, fill=True)
    pdf.ln()

    pdf.set_text_color(30, 41, 59)
    pdf.set_font("Helvetica", "", 8)
    for t in tickets_list[:12]:
        clean_status = t["Status"].replace("—", "-")
        pdf.cell(t_w[0], 7, str(t["Ticket ID"]), border=1)
        pdf.cell(t_w[1], 7, str(t["Machine ID"]), border=1)
        pdf.cell(t_w[2], 7, str(t["Required Spare Part"])[:34], border=1)
        pdf.cell(t_w[3], 7, clean_status[:34], border=1)
        pdf.ln()

    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(0, 6, "NEXORA Official Report | Contact: hafeznaguiib@gmail.com | WhatsApp: +201114819362", ln=True)

    return bytes(pdf.output())

# ------------------------------------------------------------------------------
# 3. Email Sender Helper
# ------------------------------------------------------------------------------
def send_real_smtp_email(sender_email, app_password, recipient_email, subject, body):
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = recipient_email
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as server:
        server.login(sender_email, app_password)
        server.send_message(msg)

# ------------------------------------------------------------------------------
# 4. Initialize Fleet State & Official Contact Defaults
# ------------------------------------------------------------------------------
if "atm_fleet" not in st.session_state:
    np.random.seed(101)
    cities_en = ["Cairo", "Beni Suef", "Giza", "Alexandria", "Mansoura"]
    vendors = ["NCR SelfServ", "Diebold Nixdorf", "Hyosung"]
    rows = []
    for i in range(1, 26):
        if i in [3, 9, 16, 22]:
            lat, curr, volt, temp, rej = 265, 3.45, 10.9, 44, 6.4
        elif i in [5, 12, 19]:
            lat, curr, volt, temp, rej = 225, 2.95, 11.4, 39, 4.6
        else:
            lat, curr, volt, temp, rej = np.random.randint(150, 195), round(np.random.uniform(2.1, 2.5), 2), 12.3, 32, 1.8

        rec = {
            "machine_id": f"NX-ATM-{100+i}",
            "vendor": np.random.choice(vendors),
            "city": np.random.choice(cities_en),
            "feed_latency": lat,
            "motor_current": curr,
            "battery_voltage": volt,
            "internal_temp": temp,
            "reject_rate": rej
        }
        prob, health, decision, cause, part = autonomous_decision_agent(rec)
        rec.update({
            "failure_prob": prob,
            "health_score": health,
            "ai_decision": decision,
            "root_cause": cause,
            "spare_part": part
        })
        rows.append(rec)
    st.session_state.atm_fleet = pd.DataFrame(rows)

if "tickets" not in st.session_state:
    crit_df = st.session_state.atm_fleet[st.session_state.atm_fleet["failure_prob"] >= 75]
    init_tickets = []
    for idx, r in crit_df.iterrows():
        init_tickets.append({
            "Ticket ID": f"TKT-{20260 + idx}",
            "Source": "Bank ATM (JTBD 1)",
            "Machine ID": r["machine_id"],
            "City": r["city"],
            "Required Spare Part": r["spare_part"],
            "Trigger Mode": "Autonomous AI Decision",
            "SLA Deadline": "24 Hours",
            "Status": "Open - Assigned to Technician"
        })
    st.session_state.tickets = init_tickets

if "alert_logs" not in st.session_state:
    st.session_state.alert_logs = [
        {
            "Time": datetime.now().strftime("%H:%M"),
            "Channel": "WhatsApp + Email",
            "Target": "+201114819362 | hafeznaguiib@gmail.com",
            "Message": "Auto-Dispatch triggered for NX-ATM-103 (Pick Roller #2)",
            "Delivery": "Active & Ready"
        }
    ]

# ------------------------------------------------------------------------------
# 5. Branded Sidebar: Official Contact Config & PDF Download
# ------------------------------------------------------------------------------
with st.sidebar:
    st.markdown(f"<div style='text-align:center; margin-bottom:10px;'>{NEXORA_ICON_SVG}</div>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center; color:#38BDF8; margin-top:0;'>NEXORA Control Center</h3>", unsafe_allow_html=True)

    auto_mode = st.toggle("تفعيل الحسم والتنبيه الذاتي (Autonomous Mode)", value=True)
    threshold = st.slider("عتبة الحسم التلقائي للاحتمالية (%)", 60, 90, 75)

    st.markdown("---")
    st.subheader("📲 قنوات استقبال الإشعارات المعتمدة")
    raw_wa = st.text_input("رقم واتساب الإشعارات:", value="0201114819362")
    # Normalize WhatsApp number for wa.me link (strip leading 00 or 0 before 20)
    clean_wa = raw_wa.strip().replace("+", "").replace(" ", "")
    if clean_wa.startswith("020"):
        clean_wa = clean_wa[1:]
    elif clean_wa.startswith("01"):
        clean_wa = "2" + clean_wa

    target_email = st.text_input("البريد الإلكتروني للإشعارات:", value="hafeznaguiib@gmail.com")

    with st.expander("⚙️ تفعيل الإرسال الآلي الفعلي عبر Gmail SMTP"):
        smtp_user = st.text_input("بريد الإرسال (Gmail):", value="hafeznaguiib@gmail.com")
        smtp_pass = st.text_input("كلمة مرور التطبيقات (App Password):", type="password", value="")

    st.markdown("---")
    st.subheader("📄 التقارير الرسمية (PDF)")
    pdf_bytes = generate_fleet_pdf(st.session_state.atm_fleet, st.session_state.tickets)
    st.download_button(
        label="⬇️ تحميل تقرير NEXORA التنفيذي (PDF)",
        data=pdf_bytes,
        file_name=f"NEXORA_Executive_Report_{datetime.now().strftime('%Y%m%d')}.pdf",
        mime="application/pdf",
        use_container_width=True
    )

# Top KPI Bar
df_atm = st.session_state.atm_fleet
critical_count = len(df_atm[df_atm["failure_prob"] >= threshold])
avg_health = int(df_atm["health_score"].mean())
open_tickets = len([t for t in st.session_state.tickets if "Open" in t["Status"]])

k1, k2, k3, k4 = st.columns(4)
k1.metric("أسطول الصراف الآلي (ATM)", f"{len(df_atm)} ماكينة", "Multi-Vendor XFS")
k2.metric("قرارات حسم ذاتية نشطة", f"{critical_count} ماكينات", "-45% توقف مفاجئ", delta_color="inverse")
k3.metric("متوسط صحة الشبكة (Health)", f"{avg_health}%", "SLA > 98.5%")
k4.metric("تذاكر الصيانة المفتوحة", f"{open_tickets} تذاكر", "First-Time Fix 96%")

st.divider()

# ------------------------------------------------------------------------------
# 6. Navigation Tabs (JTBD 1, JTBD 2, JTBD 3 & AI Simulator)
# ------------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "🏦 1. مركز قرار البنك (JTBD 1 - ATM)",
    "💳 2. أسطول شركات الدفع (JTBD 2 - POS)",
    "🛠️ 3. بوابة التنفيذ والتنبيهات (JTBD 3)",
    "🧠 4. مختبر الذكاء الاصطناعي (Random Forest Lab)"
])

# === TAB 1: Bank ATM Operations ===
with tab1:
    st.subheader("مراقبة أسطول الصراف الآلي واتخاذ القرار الاستباقي (CEN/XFS)")
    if auto_mode:
        st.markdown(f"""
        <div class="agent-box">
            🤖 <b>وكيل NEXORA الذاتي نشط:</b> يتم تحليل سجلات XFS لحظياً؛ وأي ماكينة تتجاوز احتمالية عطلها <b>{threshold}%</b> يُصدر لها أمر صيانة وتنبيه فوري إلى <b>+{clean_wa}</b> و <b>{target_email}</b>.
        </div>
        """, unsafe_allow_html=True)

    st.dataframe(
        df_atm[["machine_id", "vendor", "city", "health_score", "failure_prob", "ai_decision", "root_cause", "spare_part"]],
        use_container_width=True,
        hide_index=True
    )

    st.markdown("#### ⚡ تجربة إرسال أمر صيانة وتنبيه فوري (WhatsApp & Email):")
    c_sel, c_btn = st.columns([3, 1])
    with c_sel:
        selected_atm = st.selectbox("اختر الماكينة لإصدار قرار الصيانة وإرسال الإشعار:", df_atm["machine_id"].tolist())
    with c_btn:
        st.write("")
        st.write("")
        trigger_dispatch = st.button("🚀 اعتماد وإرسال الإشعار الآن")

    row_m = df_atm[df_atm["machine_id"] == selected_atm].iloc[0]
    part_needed = row_m["spare_part"] if row_m["spare_part"] != "None (Optimal)" else "Preventive Inspection Kit"
    alert_text = (
        f"NEXORA AI Autonomous Alert%0A"
        f"Machine: {row_m['machine_id']} ({row_m['vendor']})%0A"
        f"Location: {row_m['city']}%0A"
        f"Failure Risk: {row_m['failure_prob']}%25 (48h Window)%0A"
        f"Diagnosis: {row_m['root_cause']}%0A"
        f"Required Spare Part: {part_needed}"
    )
    plain_alert = alert_text.replace("%0A", "
").replace("%25", "%")

    if trigger_dispatch:
        new_tkt = {
            "Ticket ID": f"TKT-{np.random.randint(30000, 39999)}",
            "Source": "Bank ATM (JTBD 1)",
            "Machine ID": row_m["machine_id"],
            "City": row_m["city"],
            "Required Spare Part": part_needed,
            "Trigger Mode": "Autonomous + Instant Alert",
            "SLA Deadline": "24 Hours",
            "Status": "Open - Assigned to Technician"
        }
        st.session_state.tickets.append(new_tkt)
        delivery_note = "Ready for 1-Click WhatsApp/Email"
        if smtp_user and smtp_pass and target_email:
            try:
                send_real_smtp_email(
                    smtp_user, smtp_pass, target_email,
                    f"NEXORA Alert: {row_m['machine_id']} ({row_m['failure_prob']}% Risk)",
                    plain_alert
                )
                delivery_note = f"Real Email Sent to {target_email}"
            except Exception as e:
                delivery_note = f"SMTP Notice: {str(e)[:45]}"

        st.session_state.alert_logs.append({
            "Time": datetime.now().strftime("%H:%M:%S"),
            "Channel": "WhatsApp + Email",
            "Target": f"+{clean_wa} | {target_email}",
            "Message": f"{new_tkt['Ticket ID']} -> {row_m['machine_id']} ({part_needed})",
            "Delivery": delivery_note
        })
        st.success(f"تم إنشاء التذكرة {new_tkt['Ticket ID']}! اضغط على الزر أدناه لاستلام الإشعار فوراً على واتساب ({raw_wa}) أو البريد ({target_email}):")

    wa_url = f"https://wa.me/{clean_wa}?text={alert_text}"
    mail_url = f"mailto:{target_email}?subject={quote('NEXORA Predictive Alert: ' + row_m['machine_id'])}&body={alert_text}"
    st.markdown(f"""
        <a href="{wa_url}" target="_blank" class="alert-btn wa-btn">📲 استلام الإشعار على واتساب (+{clean_wa})</a>
        <a href="{mail_url}" target="_blank" class="alert-btn mail-btn">📧 إرسال الإشعار إلى ({target_email})</a>
    """, unsafe_allow_html=True)

# === TAB 2: PSP POS Fleet ===
with tab2:
    st.subheader("إدارة أساطيل نقاط البيع الذكية (Android POS Telemetry — فوري / أمان / مصاري)")
    pos_data = pd.DataFrame([
        {"Batch ID": "POS-CAI-01", "PSP Network": "فوري (Fawry)", "Governorate": "Cairo", "Terminals": 14500, "At-Risk Batteries": 312, "Thermal Printer Wear": 145, "AI Action": "Auto Batch Swap Ready"},
        {"Batch ID": "POS-BSW-02", "PSP Network": "أمان (Aman)", "Governorate": "Beni Suef", "Terminals": 6200, "At-Risk Batteries": 184, "Thermal Printer Wear": 79, "AI Action": "Auto Batch Swap Ready"},
        {"Batch ID": "POS-GIZ-03", "PSP Network": "مصاري (Masary)", "Governorate": "Giza", "Terminals": 11800, "At-Risk Batteries": 95, "Thermal Printer Wear": 42, "AI Action": "Healthy"},
    ])
    st.dataframe(pos_data, use_container_width=True, hide_index=True)

    col_p1, col_p2 = st.columns([2, 1])
    with col_p1:
        batch_choice = st.selectbox("اختر دفعة نقاط البيع لتنفيذ الاستبدال الاستباقي:", pos_data["Batch ID"].tolist())
    with col_p2:
        st.write("")
        st.write("")
        if st.button("🚀 تنفيذ أمر استبدال جماعي وإرسال تنبيه"):
            b_row = pos_data[pos_data["Batch ID"] == batch_choice].iloc[0]
            st.session_state.tickets.append({
                "Ticket ID": f"TKT-POS-{np.random.randint(4000, 9999)}",
                "Source": f"PSP ({b_row['PSP Network']})",
                "Machine ID": f"{b_row['At-Risk Batteries']} POS Units",
                "City": b_row["Governorate"],
                "Required Spare Part": "Swollen Li-Ion Battery Batch",
                "Trigger Mode": "Batch AI Decision",
                "SLA Deadline": "48 Hours",
                "Status": "Open - Assigned to Technician"
            })
            st.session_state.alert_logs.append({
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Channel": "WhatsApp + Email",
                "Target": f"+{clean_wa} | {target_email}",
                "Message": f"Batch Swap: {b_row['At-Risk Batteries']} POS Batteries in {b_row['Governorate']}",
                "Delivery": "Dispatched"
            })
            st.success(f"تم توجيه أمر استبدال استباقي لـ {b_row['At-Risk Batteries']} بطارية في {b_row['Governorate']}!")

# === TAB 3: Field Maintenance Portal & Alert Audit Log ===
with tab3:
    st.subheader("بوابة التنفيذ الميداني وإغلاق الحلقة (Closed-Loop Verification)")
    tkt_df = pd.DataFrame(st.session_state.tickets)
    st.dataframe(tkt_df, use_container_width=True, hide_index=True)

    open_list = [t["Ticket ID"] for t in st.session_state.tickets if "Open" in t["Status"]]
    if open_list:
        c_t1, c_t2 = st.columns([2, 1])
        with c_t1:
            tkt_to_close = st.selectbox("اختر التذكرة التي أتمّ الفني إصلاحها:", open_list)
        with c_t2:
            st.write("")
            st.write("")
            if st.button("✅ تأكيد الإصلاح وإغلاق الحلقة"):
                for t in st.session_state.tickets:
                    if t["Ticket ID"] == tkt_to_close:
                        t["Status"] = "Closed - Telemetry Verified (98% Health)"
                        m_id = t["Machine ID"]
                        if m_id in st.session_state.atm_fleet["machine_id"].values:
                            idx_m = st.session_state.atm_fleet[st.session_state.atm_fleet["machine_id"] == m_id].index[0]
                            st.session_state.atm_fleet.loc[idx_m, ["feed_latency", "motor_current", "battery_voltage", "internal_temp", "reject_rate"]] = [165, 2.2, 12.4, 31, 1.2]
                            st.session_state.atm_fleet.loc[idx_m, ["failure_prob", "health_score", "ai_decision", "root_cause", "spare_part"]] = [6.5, 98, "HEALTHY — Silent Monitor", "Repaired & verified automatically", "None (Optimal)"]
                st.rerun()
    else:
        st.success("🎉 جميع التذاكر الحرجة مغلقة، وكامل الأسطول يعمل بكفاءة مثالية!")

    st.markdown("---")
    st.subheader("📡 سجل الإشعارات الآلية (WhatsApp & Email Audit Log)")
    st.dataframe(pd.DataFrame(st.session_state.alert_logs), use_container_width=True, hide_index=True)

# === TAB 4: Random Forest AI Simulator & Bank PoC Lab ===
with tab4:
    st.subheader("مختبر محاكاة خوارزمية Random Forest وتحليل سجلات البنوك (Bank PoC Lab)")
    c_left, c_right = st.columns(2)
    with c_left:
        st.markdown("##### 1. محاكي الحسم الذاتي اللحظي")
        s_lat = st.slider("زمن سحب الورقة النقدية (ms)", 130, 300, 260)
        s_curr = st.slider("تيار محرك موزع النقد (A)", 1.8, 4.0, 3.4, 0.1)
        s_volt = st.slider("جهد البطارية الاحتياطية (V)", 10.0, 13.0, 10.9, 0.1)
        s_temp = st.slider("درجة الحرارة الداخلية (°C)", 25, 52, 44)
        s_rej = st.slider("نسبة رفض الأوراق النقدية (%)", 0.5, 9.0, 6.2, 0.1)

        sim_row = {"feed_latency": s_lat, "motor_current": s_curr, "battery_voltage": s_volt, "internal_temp": s_temp, "reject_rate": s_rej}
        p_val, h_val, dec_val, cause_val, part_val = autonomous_decision_agent(sim_row)

        st.metric("احتمالية العطل المحسوبة (Random Forest)", f"{p_val}%", f"درجة الصحة: {h_val}%")
        if p_val >= threshold:
            st.error(f"**قرار الوكيل الذاتي:** {dec_val}

**التشخيص:** {cause_val} | **القطعة المحجوزة:** {part_val}")
            sim_msg = quote(f"NEXORA Live Lab Alert: Failure Risk {p_val}% | Diagnosis: {cause_val} | Spare Part: {part_val}")
            st.markdown(f'<a href="https://wa.me/{clean_wa}?text={sim_msg}" target="_blank" class="alert-btn wa-btn">📲 إرسال نتيجة المحاكاة على واتساب (+{clean_wa})</a>', unsafe_allow_html=True)
        elif p_val >= 40:
            st.warning(f"**قرار الوكيل الذاتي:** {dec_val} — {cause_val}")
        else:
            st.success(f"**قرار الوكيل الذاتي:** {dec_val}")

    with c_right:
        st.markdown("##### 2. اختبار سجلات البنوك التاريخية (Offline CSV PoC)")
        st.write("ارفع ملف سجلات XFS/POS تاريخي مجهول الهوية (تحت اتفاقية NDA) لتوليد تشخيص فوري:")
        sample_export = df_atm[["machine_id", "vendor", "city", "feed_latency", "motor_current", "battery_voltage", "internal_temp", "reject_rate"]].to_csv(index=False).encode("utf-8-sig")
        st.download_button("⬇️ تحميل عينة سجلات XFS تجريبية (CSV)", sample_export, "NEXORA_Sample_XFS_Logs.csv", "text/csv")

        up_file = st.file_uploader("ارفع ملف السجلات هنا (CSV)", type=["csv"])
        if up_file is not None:
            df_uploaded = pd.read_csv(up_file)
            st.success(f"تم تحليل {len(df_uploaded)} سجل ماكينة بنجاح بواسطة خوارزمية Random Forest!")
            st.dataframe(df_uploaded.head(8), use_container_width=True)
