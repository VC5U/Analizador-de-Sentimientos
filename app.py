import streamlit as st
from textblob import TextBlob
import speech_recognition as sr

# ---------------- CONFIGURACIÓN ----------------
st.set_page_config(page_title="NLP Básico", page_icon="🧠")

st.title("🧠 Analizador de Sentimientos")
st.markdown(
    "Escribe un texto **o sube un audio en inglés (.wav)** "
    "para analizar el sentimiento usando IA y NLP."
)

# ---------------- TEXTO ----------------
texto_usuario = st.text_area(
    "✍️ Ingresa tu texto:",
    "I love programming in Python, it makes me feel powerful!"
)

# ---------------- AUDIO ----------------
st.subheader("🎧 Analizar audio (.wav)")
audio_file = st.file_uploader(
    "Sube un archivo de audio en inglés",
    type=["wav"]
)

if audio_file is not None:
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)

    try:
        texto_usuario = recognizer.recognize_google(audio, language="en-US")
        st.success(f"Texto reconocido: {texto_usuario}")
    except sr.UnknownValueError:
        st.error("No se pudo entender el audio.")
    except sr.RequestError:
        st.error("Error al procesar el audio.")

# ---------------- NLP ----------------
if st.button("📊 Analizar Sentimiento"):
    if texto_usuario:
        blob = TextBlob(texto_usuario)

        polaridad = blob.sentiment.polarity
        subjetividad = blob.sentiment.subjectivity

        st.write("---")
        st.subheader("Resultados:")

        if polaridad > 0:
            st.success(f"😊 Sentimiento Positivo ({polaridad:.2f})")
        elif polaridad < 0:
            st.error(f"😠 Sentimiento Negativo ({polaridad:.2f})")
        else:
            st.warning(f"😐 Sentimiento Neutral ({polaridad:.2f})")

        st.info(
            f"🧐 Subjetividad: {subjetividad:.2f} "
            "(0 = hecho, 1 = opinión)"
        )

        with st.expander("🔍 Detalles técnicos"):
            st.json(blob.sentiment)
    else:
        st.warning("Ingresa texto o audio para analizar.")

st.write("---")
st.caption("Proyecto académico – IA y NLP con Streamlit")
