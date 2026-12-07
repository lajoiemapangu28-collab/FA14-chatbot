"""Generate speech on the kiosk using its bundled Piper voices."""

import io
import wave
from functools import lru_cache
from pathlib import Path
from threading import Lock


VOICE_DIR = Path(__file__).resolve().parent / "voices"
MODELS = {"fr": "fr_FR-siwis-low.onnx", "en": "en_US-ljspeech-medium.onnx"}
SYNTHESIS_LOCK = Lock()


@lru_cache(maxsize=len(MODELS))
def load_voice(model):
    import onnxruntime
    from piper import PiperVoice

    onnxruntime.disable_telemetry_events()
    return PiperVoice.load(VOICE_DIR / model)


def synthesize(text, locale):
    model = MODELS.get(locale.split("-")[0].lower())
    if model is None:
        return None

    from piper import SynthesisConfig

    audio = io.BytesIO()
    with SYNTHESIS_LOCK:
        voice = load_voice(model)
        with wave.open(audio, "wb") as output:
            sample_rate = voice.config.sample_rate
            output.setparams((1, 2, sample_rate, 0, "NONE", "not compressed"))
            pause = bytes(round(sample_rate * .14) * 2)
            # Leave room at either end and between sentences for clean playback.
            output.writeframesraw(pause)
            spoken = False
            for chunk in voice.synthesize(text, SynthesisConfig(volume=.85)):
                output.writeframesraw(chunk.audio_int16_bytes)
                output.writeframesraw(pause)
                spoken = True
    return audio.getvalue() if spoken else None
