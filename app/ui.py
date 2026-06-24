import streamlit as st
from pathlib import Path
from app.main import run
from app.config import PRESETS, DEFAULT_INPUT_DIR

st.set_page_config(page_title="FileFlow Automation Pro", page_icon="📁", layout="centered")

st.title("FileFlow Automation Pro")
st.caption("Premium file workflow automation for organizing, renaming, backing up, and reporting on messy folders.")

preset = st.selectbox("Choose a preset", list(PRESETS.keys()))
input_dir = st.text_input("Input directory", str(DEFAULT_INPUT_DIR))

if st.button("Run workflow"):
    summary = run(preset, Path(input_dir))
    st.success("Workflow completed.")
    st.json(summary)
    st.write("Outputs are written to the output folder.")
