import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Loan System", layout="wide")

# ----------------------------------
# SIDEBAR MENU
# ----------------------------------
st.sidebar.title("Menu")
option = st.sidebar.selectbox(
    "Select Option",
    ["Loan Eligibility", "Excel & Data Tools"]
)

# ==================================
# OPTION 1: LOAN ELIGIBILITY
# ==================================
if option == "Loan Eligibility":

    st.title("🏦 Loan Eligibility Prediction System")
    st.write("Real-life rule-based loan eligibility check.")

    gender = st.selectbox("Gender", ["Male", "Female"])
    marital_status = st.selectbox("Marital Status", ["Married", "Not Married"])
    age = st.number_input("Age", min_value=18, max_value=70)
    employment = st.selectbox(
        "Employment Type",
        ["Salaried", "Self-Employed", "Unemployed"]
    )
    monthly_income = st.number_input("Monthly Income (₹)", min_value=0)
    loan_amount = st.number_input("Requested Loan Amount (₹)", min_value=0)
    credit_score = st.number_input(
        "Credit Score (300 - 850)",
        min_value=300,
        max_value=850
    )
    existing_loans = st.selectbox("Existing Loans", ["Yes", "No"])

    def check_eligibility():
        if age < 21:
            return "❌ Loan Not Approved", "Applicant below minimum age."
        if employment == "Unemployed":
            return "❌ Loan Not Approved", "Applicant is unemployed."
        if credit_score < 700:
            return "❌ Loan Not Approved", "Low credit score."
        if marital_status == "Not Married" and loan_amount > monthly_income * 15:
            return "❌ Loan Not Approved", "High loan amount for unmarried applicant."
        if marital_status == "Married" and loan_amount > monthly_income * 20:
            return "❌ Loan Not Approved", "Loan exceeds eligible limit."
        if existing_loans == "Yes" and credit_score < 750:
            return "❌ Loan Not Approved", "Existing loan risk."
        return "✅ Loan Approved", "All conditions satisfied."

    if st.button("Check Loan Eligibility"):
        result, reason = check_eligibility()
        if "Approved" in result:
            st.success(result)
        else:
            st.error(result)
        st.info(reason)

# ==================================
# OPTION 2: EXCEL & DATA TOOLS + GRAPHS
# ==================================
elif option == "Excel & Data Tools":

    st.title("📁 Excel & Data Tools & EDA")
    st.write("Upload Excel/CSV file, analyze data, and visualize insights.")

    uploaded_file = st.file_uploader(
        "Upload Excel or CSV file",
        type=["csv", "xlsx"]
    )

    if uploaded_file:
        # Load dataset
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        # -----------------------------
        # Dataset Preview
        # -----------------------------
        st.subheader("📄 Dataset Preview")
        st.dataframe(df)

        # -----------------------------
        # Dataset Info
        # -----------------------------
        st.subheader("ℹ️ Dataset Information")
        col1, col2, col3 = st.columns(3)
        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])
        col3.metric("Missing Values", df.isnull().sum().sum())

        # -----------------------------
        # Column Details
        # -----------------------------
        st.subheader("📌 Column Details")
        st.dataframe(pd.DataFrame({
            "Column Name": df.columns,
            "Data Type": df.dtypes.astype(str)
        }))

        # -----------------------------
        # Filter Data
        # -----------------------------
        st.subheader("🔍 Filter Data")
        selected_column = st.selectbox("Select column", df.columns)
        unique_values = df[selected_column].dropna().unique()
        selected_value = st.selectbox("Select value", unique_values)

        filtered_df = df[df[selected_column] == selected_value]
        st.dataframe(filtered_df)

        # -----------------------------
        # Download Filtered Data
        # -----------------------------
        st.subheader("⬇️ Download Filtered Data")
        csv = filtered_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download CSV",
            csv,
            "filtered_data.csv",
            "text/csv"
        )

        # -----------------------------
        # 📊 DATA VISUALIZATION
        # -----------------------------
        st.subheader("📊 Data Visualization")

        numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
        categorical_cols = df.select_dtypes(include=["object"]).columns

        # Histogram
        if len(numeric_cols) > 0:
            st.write("### 🔢 Histogram")
            col = st.selectbox("Select numeric column", numeric_cols)
            fig, ax = plt.subplots()
            ax.hist(df[col].dropna(), bins=20)
            ax.set_xlabel(col)
            ax.set_ylabel("Frequency")
            st.pyplot(fig)

        # Box Plot
        if len(numeric_cols) > 0:
            st.write("### 📦 Box Plot")
            col = st.selectbox("Select column for box plot", numeric_cols, key="box")
            fig, ax = plt.subplots()
            sns.boxplot(x=df[col], ax=ax)
            st.pyplot(fig)

        # -----------------------------
        # 📈 LINE CHART (NO MATPLOTLIB)
        # -----------------------------
        st.subheader("📈 Line Chart")

        numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns

        if len(numeric_cols) >= 2:
            x_col = st.selectbox("Select X-axis", numeric_cols)
            y_col = st.selectbox("Select Y-axis", numeric_cols)

            line_df = df[[x_col, y_col]].dropna()

            st.line_chart(line_df.set_index(x_col)[y_col])
        else:
            st.warning("Need at least two numeric columns for line chart.")

        # Correlation Heatmap
        if len(numeric_cols) > 1:
            st.write("### 🔥 Correlation Heatmap")
            fig, ax = plt.subplots(figsize=(8, 5))
            sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
            st.pyplot(fig)




