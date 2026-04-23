import streamlit as st
import pandas as pd
import plotly.express as px
import re

# ================= PAGE CONFIG =================
st.set_page_config(page_title="Big Data Dashboard", layout="wide")

st.markdown("""
    <h1 style='text-align: center; color: #00C9A7;'>🚀 Log Analyzer</h1>
""", unsafe_allow_html=True)

st.markdown("---")

# ================= FILE UPLOAD =================
uploaded_file = st.file_uploader("📂 Upload Log File", type=["log", "txt"])

# ================= LOG PARSER =================
def parse_log(file):
    data = []
    lines = file.read().decode("utf-8").splitlines()

    for line in lines:
        match = re.search(
            r'(\d+\.\d+\.\d+\.\d+).*\"(GET|POST|PUT|DELETE) (.*?) HTTP.*\" (\d+) (\d+)',
            line
        )
        if match:
            data.append({
                "ip": match.group(1),
                "method": match.group(2),
                "endpoint": match.group(3),
                "status": match.group(4),
                "size": int(match.group(5))
            })

    return pd.DataFrame(data)

# ================= RUN =================
if uploaded_file:

    df = parse_log(uploaded_file)

    if df.empty:
        st.warning("⚠️ No valid data found")
        st.stop()

    st.success("✅ File Uploaded & Processed")

    # ================= METRICS =================
    col1, col2, col3 = st.columns(3)

    col1.metric("📊 Total Requests", len(df))
    col2.metric("🔗 Unique Endpoints", df['endpoint'].nunique())
    col3.metric("🌐 Unique IPs", df['ip'].nunique())

    st.divider()

    # ================= CHARTS =================
    st.subheader("📊 Analytics Dashboard")

    col4, col5 = st.columns(2)

    # Status Chart
    with col4:
        status_counts = df['status'].value_counts().reset_index()
        status_counts.columns = ['Status', 'Count']

        fig1 = px.pie(status_counts, values='Count', names='Status',
                      title="Status Code Distribution")
        st.plotly_chart(fig1, use_container_width=True)

    # Endpoint Chart
    with col5:
        top_endpoints = df['endpoint'].value_counts().head(10).reset_index()
        top_endpoints.columns = ['Endpoint', 'Count']

        fig2 = px.bar(top_endpoints, x='Count', y='Endpoint',
                      orientation='h', title="Top Endpoints")
        st.plotly_chart(fig2, use_container_width=True)

    # ================= ERROR =================
    st.subheader("🚨 Error Detection (404)")
    errors = df[df['status'] == '404']

    if errors.empty:
        st.info("No 404 errors found ✅")
    else:
        st.dataframe(errors, use_container_width=True)

    # ================= EXTRA =================
    st.subheader("📈 Insights")

    col6, col7 = st.columns(2)

    with col6:
        st.write("### 🌐 Top IPs")
        st.dataframe(df['ip'].value_counts().head(10))

    with col7:
        st.write("### ⚙️ Methods")
        st.dataframe(df['method'].value_counts())

    st.success("🎉 Dashboard Ready!")