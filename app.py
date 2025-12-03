import streamlit as st
import pandas as pd
import requests 
from io import StringIO
import time # Added time for simulation

# Set the page configuration for a nice, wide layout
st.set_page_config(
    page_title="EasyOrders Price Updater Dashboard",
    layout="wide",
    menu_items={'About': "A Streamlit app for updating prices via file upload and API push."}
)

# --- Application Title and Introduction ---
st.title("💰 EasyOrders Price Updater Dashboard")

st.markdown("""
Welcome to the price management tool. Use this interface to manage product prices efficiently.
Follow the steps below to upload new data, review changes, and securely push updates to the EasyOrders system.
""")

# --- Section 1: Data Upload ---
st.header("1. Upload Price Data")

# Use st.file_uploader to allow users to select their data file
uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file containing your product SKUs and new prices.",
    type=['csv', 'xlsx']
)

# Placeholder logic for handling the uploaded data
if uploaded_file is not None:
    # Read the file based on its type
    try:
        if uploaded_file.name.endswith('.csv'):
            # Use pandas to read CSV data
            df = pd.read_csv(uploaded_file)
        else: # Assumes .xlsx (Excel)
            # pandas can read the raw BytesIO from the uploader directly for Excel
            df = pd.read_excel(uploaded_file)

        st.success(f"Successfully loaded **{len(df)}** records for review!")
        st.subheader("Preview of Uploaded Data (First 5 Rows)")
        
        # Display the DataFrame to the user
        st.dataframe(df.head(), use_container_width=True)

        # Store the DataFrame in Streamlit's session state so it persists across user interactions
        st.session_state['data_to_update'] = df

    except Exception as e:
        st.error(f"⚠️ Error loading file: Please ensure the file format is correct and try again. Details: {e}")
else:
    st.info("💡 Tip: Your file should ideally contain 'SKU' and 'New Price' columns.")


# --- Section 2: Review and Push Update ---
st.header("2. Review & Push Update")

# Check if data exists in the session state before displaying the review section
if 'data_to_update' in st.session_state:
    df_update = st.session_state['data_to_update']
    
    # Use columns to neatly display metrics
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Records Ready", len(df_update))
    with col2:
        # Simple data quality check placeholder
        missing_values_count = df_update.isnull().any(axis=1).sum()
        st.metric("Potential Issues Found", missing_values_count, delta="Check for missing data", delta_color="off")
        
    st.markdown("---")
    
    if st.button("🚀 Push Prices to EasyOrders System", type="primary"):
        # This is the critical step where you would integrate with your API
        
        # 1. Show a loading state
        with st.spinner('Connecting to EasyOrders API and initiating update...'):
            
            # --- REAL API CALL Placeholder using 'requests' ---
            
            # Simulated process success/failure logic
            time.sleep(3) # Simulate network delay
            
            # In a real application, you would send the data via POST:
            # api_endpoint = 'https://easyorders.com/api/v1/update-prices'
            # payload = df_update.to_json(orient='records')
            # response = requests.post(api_endpoint, data=payload, headers={'Authorization': 'Bearer YOUR_TOKEN'})
            
            # Simulated success
            st.balloons()
            st.success(f"✅ **SUCCESS!** Update successful for {len(df_update)} items.")
            st.text("The price changes are now live in the EasyOrders database.")
            # Clear the data after successful push
            del st.session_state['data_to_update']
            st.rerun() # Refresh the app to clear the review section
            
        # ---------------------------------------------------
        
else:
    st.text("⬆️ Upload a file in Section 1 to enable the review and update process.")
