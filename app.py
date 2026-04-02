import streamlit as st
import pandas as pd

st.title("Data Cleaning App (Pandas + Streamlit)")

# Upload file
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader(" Raw Data")
    st.dataframe(df.head())

    # Cleaning starts here
    df.columns = df.columns.str.strip()

    if 'CustomerID' in df.columns:
        df.dropna(subset=['CustomerID'], inplace=True)

    df.fillna({
        'Discount_pct': 0,
        'Coupon_Code': "No Coupon"
    }, inplace=True)

    df.drop_duplicates(inplace=True)

    if 'Location' in df.columns:
        df['Location'] = df['Location'].str.lower().str.strip()

    if 'Transaction_Date' in df.columns:
        df['Transaction_Date'] = pd.to_datetime(df['Transaction_Date'], errors='coerce')

    # Optional: Outlier handling
    if 'Quantity' in df.columns:
        df = df[df['Quantity'] < 100]

    # Show cleaned data
    st.subheader(" Cleaned Data")
    st.dataframe(df.head())

    # Download button
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Cleaned Data",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )