# services/tts_edge.py
import os
import uuid
import asyncio
from pathlib import Path

try:
    import edge_tts
except ImportError as e:
    raise RuntimeError("edge-tts not installed in this venv. Run: pip install edge-tts") from e

AUDIO_DIR = Path(__file__).resolve().parent.parent / "static" / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)

DEFAULT_VOICE = os.getenv("NV_TTS_VOICE", "en-US-JennyNeural")
DEFAULT_RATE  = os.getenv("NV_TTS_RATE", "+5%")
DEFAULT_PITCH = os.getenv("NV_TTS_PITCH", "+2Hz")
DEFAULT_STYLE = os.getenv("NV_TTS_STYLE", "chat")  # chat | cheerful | calm | newscast-casual | assistant

# IMPORTANT: include SSML + mstts namespaces
SSML_TMPL = """<speak version="1.0" xml:lang="en-US"
    xmlns="http://www.w3.org/2001/10/synthesis"
    xmlns:mstts="https://www.w3.org/2001/mstts">
  <voice name="{voice}">
    <mstts:express-as style="{style}">
      <prosody rate="{rate}" pitch="{pitch}">
        {ssml_body}
      </prosody>
    </mstts:express-as>
  </voice>
</speak>"""

def _text_to_ssml_steps(text: str) -> str:
    # light sanitation for XML
    safe = (
        text.replace("&", "and")
            .replace("<", "")
            .replace(">", "")
    )
    # friendly pacing + extra line for warmth
    return f"""
      <p>
        <s>{safe.strip()}</s>
        <break time="350ms"/>
        <s>Take your time—soft, blended layers always look most natural.</s>
      </p>
    """

def _run_sync(coro):
    """Run an async coroutine safely even if an event loop exists (Windows/FastAPI)."""
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        loop = None

    if loop and loop.is_running():
        # run in a new dedicated loop
        new_loop = asyncio.new_event_loop()
        try:
            return new_loop.run_until_complete(coro)
        finally:
            new_loop.close()
    else:
        return asyncio.run(coro)

async def _synth_ssml_async(ssml: str, out_path: Path, voice: str):
    communicator = edge_tts.Communicate(ssml=ssml, voice=voice)
    await communicator.save(str(out_path))

def make_instructor_mp3(
    text: str,
    voice: str = DEFAULT_VOICE,
    style: str = DEFAULT_STYLE,
    rate: str = DEFAULT_RATE,
    pitch: str = DEFAULT_PITCH,
) -> str:
    # Build SSML
    body = _text_to_ssml_steps(text)
    ssml = SSML_TMPL.format(voice=voice, style=style, rate=rate, pitch=pitch, ssml_body=body)

    # Output path
    out = AUDIO_DIR / f"{uuid.uuid4().hex}.mp3"

    # Synthesize
    _run_sync(_synth_ssml_async(ssml, out, voice))

    # Optional: gentle loudness + filters via ffmpeg
    try:
        tmp = out.with_suffix(".tmp.mp3")
        # quieten logs on Windows
        os.system(
            f'ffmpeg -y -i "{out}" '
            f'-af "loudnorm=I=-18:TP=-1.5:LRA=11,highpass=f=80,lowpass=f=12000" '
            f'"{tmp}" > NUL 2>&1'
        )
        os.replace(tmp, out)
    except Exception:
        pass

    return f"/static/audio/{out.name}"

