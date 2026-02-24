# professional_pricing_app.py
import streamlit as st
import pandas as pd
import plotly.express as px

# ===== إعداد الصفحة =====
st.set_page_config(
    page_title="Business Analytics & Pricing Tool",
    page_icon="💼",
    layout="wide"
)

# ===== Sidebar - اختيار اللغة =====
lang = st.sidebar.radio("اختر اللغة / Select Language", ["العربية", "English"])

# ===== نصوص حسب اللغة =====
texts = {
    "العربية": {
        "title": "💼 تطبيق تحليل وتسعير المنتجات",
        "upload_file": "ارفع ملف بيانات المنتجات (CSV, XLSX, TXT)",
        "manual_input": "أدخل البيانات يدويًا",
        "product_name": "اسم المنتج",
        "cost": "التكلفة",
        "margin": "هامش الربح (%)",
        "calc_price": "حساب السعر",
        "suggested_price": "السعر المقترح",
        "products_table": "المنتجات والسعر المقترح",
        "download": "تحميل الملف CSV",
        "histogram": "توزيع الأعمدة الرقمية",
        "bar_chart": "مخطط الأعمدة"
    },
    "English": {
        "title": "💼 Business Analytics & Pricing Tool",
        "upload_file": "Upload Products Data (CSV, XLSX, TXT)",
        "manual_input": "Enter Products Manually",
        "product_name": "Product Name",
        "cost": "Cost",
        "margin": "Profit Margin (%)",
        "calc_price": "Calculate Price",
        "suggested_price": "Suggested Price",
        "products_table": "Products & Suggested Price",
        "download": "Download CSV",
        "histogram": "Numeric Columns Distribution",
        "bar_chart": "Bar Chart"
    }
}
t = texts[lang]

# ===== العنوان =====
st.markdown(f"<h1 style='text-align:center; color:#2E86C1;'>{t['title']}</h1>", unsafe_allow_html=True)
st.write("---")

# ===== رفع الملفات =====
uploaded_file = st.file_uploader(t["upload_file"], type=["csv", "xlsx", "txt"])
df = None
if uploaded_file:
    try:
        if uploaded_file.name.endswith(".csv") or uploaded_file.name.endswith(".txt"):
            df = pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)
        st.subheader("📊 البيانات من الملف / Data from File")
        st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error(f"خطأ في قراءة الملف / Error: {e}")

# ===== إدخال البيانات يدويًا =====
st.subheader(t["manual_input"])
if 'products' not in st.session_state:
    st.session_state.products = []

with st.form("manual_form"):
    product_name = st.text_input(t["product_name"])
    cost = st.number_input(t["cost"], min_value=0.0, value=10.0, step=0.5)
    margin = st.number_input(t["margin"], min_value=0, max_value=100, value=20, step=1)
    submitted = st.form_submit_button(t["calc_price"])
    if submitted:
        price = cost * (1 + margin/100)
        st.session_state.products.append({
            t["product_name"]: product_name,
            t["cost"]: cost,
            t["margin"]: margin,
            t["suggested_price"]: round(price, 2)
        })
        st.success(f"{t['suggested_price']}: {round(price,2)}")

# ===== عرض المنتجات =====
if st.session_state.products:
    st.subheader(t["products_table"])
    products_df = pd.DataFrame(st.session_state.products)
    st.dataframe(products_df, use_container_width=True)
    
    csv = products_df.to_csv(index=False).encode('utf-8')
    st.download_button(t["download"], data=csv, file_name="products_pricing.csv", mime="text/csv")

    # ===== الرسوم البيانية =====
    numeric_cols = products_df.select_dtypes(include='number').columns.tolist()
    if numeric_cols:
        st.subheader(t["histogram"])
        for col in numeric_cols:
            fig = px.histogram(products_df, x=col, nbins=10, color_discrete_sequence=['#2E86C1'])
            st.plotly_chart(fig, use_container_width=True)
        
        st.subheader(t["bar_chart"])
        fig2 = px.bar(products_df, x=t["product_name"], y=numeric_cols, barmode='group', color_discrete_sequence=px.colors.qualitative.Plotly)
        st.plotly_chart(fig2, use_container_width=True)
