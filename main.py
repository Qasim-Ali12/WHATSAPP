import streamlit as st
import pandas as pd
import pywhatkit as kit
import time
import pyautogui
import tempfile
import os

st.set_page_config(page_title="WhatsApp Message Sender", page_icon="📱")

st.title("📱 WhatsApp Message Sender")
st.write("Upload an Excel file with a column **Phone** (in international format, e.g., 923001234567).")

uploaded_file = st.file_uploader("📄 Upload Excel File", type=["xlsx", "csv"])
uploaded_photo = st.file_uploader("📷 Upload Photo (optional)", type=["png", "jpg", "jpeg"])
custom_message = st.text_area("📝 Enter Custom Message")

if uploaded_file is not None:
    # Read Excel or CSV automatically
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.write("✅ Contacts loaded:")
    st.dataframe(df)

    if st.button("🚀 Send Messages"):
        if "Phone" not in df.columns:
            st.error("❌ Excel file must contain a column named 'Phone'")
        else:
            # Save uploaded photo temporarily
            temp_photo_path = None
            if uploaded_photo:
                temp_dir = tempfile.gettempdir()
                temp_photo_path = os.path.join(temp_dir, uploaded_photo.name)
                with open(temp_photo_path, "wb") as f:
                    f.write(uploaded_photo.read())

            for index, row in df.iterrows():
                phone_number = f"+{row['Phone']}"
                message = custom_message

                try:
                    if temp_photo_path:
                        # Send image with caption
                        kit.sendwhats_image(receiver=phone_number, img_path=temp_photo_path, caption=message)
                    else:
                        # Send text message only
                        kit.sendwhatmsg_instantly(phone_number, message, wait_time=10)
                        time.sleep(8)
                        pyautogui.press("enter")

                    st.success(f"✅ Message sent to {phone_number}")
                    time.sleep(5)

                except Exception as e:
                    st.error(f"❌ Failed to send message to {phone_number}: {e}")

