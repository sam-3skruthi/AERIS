"""Cached local Whisper transcriber (loaded once per Streamlit server process)."""

import streamlit as st

from missionstate.speech import Transcriber


@st.cache_resource(show_spinner=False)
def _transcriber() -> Transcriber:
    return Transcriber()


def transcribe(audio_bytes: bytes) -> str:
    return _transcriber().transcribe(audio_bytes)
