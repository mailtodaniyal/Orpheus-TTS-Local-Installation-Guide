import streamlit as st
import pyttsx3
import tempfile
import os

st.set_page_config(page_title="Orpheus TTS (Lite)", layout="centered", page_icon="🗣️")

st.markdown("""
    <style>
    .stTextArea textarea {
        font-size: 1.1rem;
        padding: 1rem;
        background-color: #f9f9f9;
        border-radius: 10px;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        font-size: 1rem;
        padding: 0.6em 1.2em;
        border-radius: 10px;
        font-weight: bold;
        border: none;
    }
    .stSlider > div[data-baseweb="slider"] {
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🗣️ Orpheus TTS ")

text = st.text_area("Enter text to synthesize into speech", value="Hello! This is a lightweight version of Orpheus TTS that runs offline.", height=200)

engine = pyttsx3.init()
voices = engine.getProperty('voices')
voice_names = [v.name for v in voices]
voice_map = {v.name: v.id for v in voices}
selected_voice = st.selectbox("Choose Voice", voice_names)

rate = st.slider("Speech Rate", min_value=100, max_value=300, value=150, step=10)
volume = st.slider("Volume", min_value=0.0, max_value=1.0, value=1.0, step=0.1)

generate = st.button("🎤 Generate Speech")

if generate and text.strip():
    engine.setProperty('voice', voice_map[selected_voice])
    engine.setProperty('rate', rate)
    engine.setProperty('volume', volume)

    with st.spinner("Synthesizing speech..."):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            temp_path = f.name
        engine.save_to_file(text, temp_path)
        engine.runAndWait()

    st.success("Speech generation complete!")
    st.audio(temp_path, format="audio/mp3")

    with open(temp_path, "rb") as file:
        st.download_button("📥 Download Audio", file, file_name="orpheus_tts.mp3", mime="audio/mp3")

    os.remove(temp_path)
