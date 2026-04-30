import streamlit as st
import pandas as pd

from insightforge import InsightForge
from rag_engine import RAGEngine

st.set_page_config(page_title="InsightForge AI", layout="wide")

st.title("InsightForge - AI Business Intelligence Assistant")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        st.success("✅ File uploaded successfully")

        st.subheader("Data Preview")
        st.dataframe(df.head())

        model = InsightForge(df)

        # ✅ FIX: Properly indented inside try block
        API_KEY = "AIzaSyA1yL6XzWbpAyMfgPwlAjke2SgfOYTMIGA"
        rag = RAGEngine(df)

        st.subheader("Statistical Summary")
        st.write(model.summary())

        st.subheader("Sales Trend")
        trend = model.sales_trend()
        st.write(trend)

        if isinstance(trend, pd.DataFrame):
            st.line_chart(trend)

        st.subheader("Product Analysis")
        st.write(model.product_analysis())

        st.subheader("Region Analysis")
        st.write(model.region_analysis())

        # AI CHAT
        st.subheader("💬 AI Business Assistant")

        user_question = st.text_input("Ask anything about your data:")

        if st.button("Ask AI"):
            if user_question:
                with st.spinner("Thinking..."):
                    answer = rag.ask(user_question)
                st.success(answer)
            else:
                st.warning("Please enter a question")

    except Exception as e:
        st.error(f"❌ Error loading file: {e}")

else:
    st.info("Please upload a CSV file to begin.")
