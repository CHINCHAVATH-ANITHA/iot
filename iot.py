import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# HTML-style header
st.markdown("""
    <h1 style='text-align: center; color: teal;'>🏠 Energy Dashboard for Housing Complex</h1>
    <hr style='border: 1px solid #ddd;' />
""", unsafe_allow_html=True)

# File upload
uploaded_file = st.file_uploader("📁 Upload your CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file is not None:
    st.success("✅ File uploaded successfully!")

    # Load data
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    # Strip whitespace from column names
    df.columns = df.columns.str.strip()

    # Show available columns
    st.write("📋 Available columns in dataset:", df.columns.tolist())

    # Check if 'area' column exists
    if "area" in df.columns:
        selected_area = st.sidebar.selectbox("📍 Select Area", ["All"] + sorted(df["area"].dropna().unique().tolist()))

        # Filter
        if selected_area != "All":
            df = df[df["area"] == selected_area]

        # Show filtered data
        st.subheader("🔍 Filtered Housing Data")
        st.dataframe(df)

        # Plot average price by area
        if "price" in df.columns:
            st.subheader("📊 Average Price by Area")
            plt.figure(figsize=(10, 5))
            avg_price = df.groupby("area")["price"].mean().reset_index()
            sns.barplot(x="area", y="price", data=avg_price)
            plt.xticks(rotation=45)
            st.pyplot(plt.gcf())
        else:
            st.warning("⚠️ 'price' column not found for plotting.")
    else:
        st.error("❌ Column 'area' not found in uploaded file.")
else:
    st.info("📂 Upload a dataset file to begin.")
