"""Optional local speech-to-text (Whisper via ``faster-whisper``).

Transcription only: the text is shown to the operator, may be edited, and is then
submitted through the *same* ``MissionOrchestrator.submit`` path as typed text
(``input_source="voice"``). Nothing here touches mission state.
"""

import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DEFAULT_WHISPER_MODEL = "tiny.en"


class SpeechUnavailableError(RuntimeError):
    """faster-whisper is not installed or the model cannot be loaded."""


@dataclass
class Transcriber:
    model_size: str = DEFAULT_WHISPER_MODEL
    _model: Any = None

    def _load(self) -> Any:
        if self._model is None:
            try:
                from faster_whisper import WhisperModel
            except ImportError as err:
                raise SpeechUnavailableError(
                    "faster-whisper is not installed (optional extra 'speech')"
                ) from err
            try:
                self._model = WhisperModel(self.model_size, device="cpu", compute_type="int8")
            except Exception as err:
                raise SpeechUnavailableError(f"cannot load Whisper model: {err}") from err
        return self._model

    def transcribe(self, audio_bytes: bytes) -> str:
        model = self._load()
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as fh:
            fh.write(audio_bytes)
            path = Path(fh.name)
        try:
            segments, _info = model.transcribe(str(path), language="en", beam_size=1)
            return " ".join(seg.text.strip() for seg in segments).strip()
        finally:
            path.unlink(missing_ok=True)
