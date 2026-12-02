import streamlit as st
from PIL import Image
from io import BytesIO
from services.ai_service import analyze_space

st.set_page_config(page_title="Vastu AI | Understand Your Space", page_icon="🏡", layout="wide")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {background: linear-gradient(180deg,#f8f7f2 0%,#f3f5f1 100%);}
.block-container {max-width: 1120px; padding-top: 2.2rem; padding-bottom: 3rem;}
.hero {padding: 2.4rem 2.5rem; border-radius: 24px; background: linear-gradient(120deg,#173d32,#326a52); color: white; margin-bottom: 1.4rem;}
.hero h1 {color:white; font-size:3rem; margin-bottom:.5rem;}
.hero p {color:#e1eee5; font-size:1.15rem; max-width:800px;}
.small-note {color:#647067; font-size:.9rem;}
.stButton button {border-radius:12px; min-height:3rem; font-weight:600;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>Vastu AI 🏡</h1><p>Upload a photo or floor plan of your space and explore guidance based on traditional Vastu principles.</p></div>', unsafe_allow_html=True)

left, right = st.columns([1.1, 0.9], gap="large")
with left:
    st.subheader("1 · Upload your space")
    uploaded = st.file_uploader("Upload a room photo or floor plan", type=["jpg", "jpeg", "png", "webp"], help="Images are sent to the AI provider for analysis and are not saved by this demo app.")
    if uploaded:
        try:
            image = Image.open(uploaded)
            st.image(image, caption="Your uploaded image", use_container_width=True)
        except Exception:
            st.warning("We couldn't preview this file. Try a JPG or PNG image.")

with right:
    st.subheader("2 · Tell us about the space")
    room_type = st.selectbox("What are you analysing?", ["Bedroom", "Kitchen", "Living room", "Main entrance", "Bathroom", "Office / commercial space", "Plot", "Full floor plan", "Other"])
    direction = st.selectbox("Orientation / direction (if known)", ["Not sure", "North", "South", "East", "West", "North-East", "North-West", "South-East", "South-West"])
    property_stage = st.selectbox("Property stage", ["Existing space", "Under construction", "Planning / design stage", "Considering purchasing"])
    concern = st.text_area("What would you like guidance on? (optional)", placeholder="e.g. furniture placement, entrance, room layout…", height=110)

st.markdown("---")
st.subheader("3 · AI analysis")
st.caption("The AI identifies visible features and offers suggestions framed as traditional Vastu guidance. It cannot verify compass directions from a photo alone.")

if st.button("✨ Analyse my space", type="primary", use_container_width=True):
    if not uploaded:
        st.error("Please upload an image first.")
    else:
        try:
            img = Image.open(uploaded).convert("RGB")
            if img.width * img.height > 20_000_000:
                st.error("This image is very large. Please upload an image with 20 megapixels or less.")
            else:
                with st.spinner("AI is examining the image and preparing guidance…"):
                    image_bytes = BytesIO()
                    img.save(image_bytes, format="JPEG", quality=85)
                    report = analyze_space(
                        image_bytes=image_bytes.getvalue(),
                        room_type=room_type,
                        direction=direction,
                        property_stage=property_stage,
                        concern=concern,
                    )
                st.markdown("## Your Vastu AI report")
                st.markdown(report)
                st.download_button("⬇️ Download report as text", report, file_name="vastu_ai_report.txt", mime="text/plain")
        except Exception as e:
            st.error(f"Analysis failed: {e}")
            st.info("Check that your API key is configured, your API account has access and billing is enabled, and your internet connection is working.")

st.markdown("---")
st.markdown('<p class="small-note">Vastu AI provides informational guidance based on traditional Vastu frameworks. It does not guarantee health, financial, relationship, or other life outcomes, and it is not a substitute for architectural, engineering, or medical advice. Your image is sent to the AI provider for processing; this demo does not persist it.</p>', unsafe_allow_html=True)
