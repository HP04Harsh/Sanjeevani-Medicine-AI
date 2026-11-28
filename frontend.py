import requests
import streamlit as st

# FastAPI Backend ka address
BACKEND_URL = "http://127.0.0.1:8000/api/v1/scan-medicine"

# 1. Page ki Heading
st.set_page_config(page_title="Sanjeevani Vision AI", page_icon="💊")
st.title("💊 Sanjeevani Vision AI")
st.subheader(
    "Kisi bhi Dawa (Medicine) ki photo upload karein aur uski poori jankari payein!"
)

# 2. Photo Upload karne ka Box
uploaded_file = st.file_uploader(
    "Dawa ke patte (Strip) ya Bottle ki saaf photo chunein:",
    type=["jpg", "jpeg", "png", "webp"],
)

# Agar user ne photo daal di hai:
if uploaded_file is not None:
    # Screen par photo dikhao
    st.image(uploaded_file, caption="Uploaded Medicine", width=300)

    # 3. Button dabane par FastAPI ko bhejo
    if st.button("🔍 Dawa ki Jankari Nikalein"):
        with st.spinner(
            "🤖 AI Pharmacist dawa check kar raha hai... Kripya rukein..."
        ):
            try:
                # File ko pack karke FastAPI ke paas bhejna
                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        uploaded_file.type,
                    )
                }
                response = requests.post(BACKEND_URL, files=files)

                # Agar FastAPI ne 200 OK (Sahi jawab) diya:
                if response.status_code == 200:
                    data = response.json()
                    st.success("✅ Jankari Mil Gayi!")
                    st.markdown(data["medicine_info"])
                else:
                    # Agar FastAPI ne koi Error (400 ya 500) bheja:
                    error_msg = response.json().get("detail", "Kuch galti hui!")
                    st.error(f"❌ Error: {error_msg}")

            except Exception as e:
                st.error(
                    "🚨 FastAPI Server band hai! Pehle terminal mein Uvicorn chalu karein."
                )