# services/tts.py

import asyncio

from pathlib import Path



def synth_tts(text: str, out_wav: Path, voice: str = "en-US-JennyNeural"):

    import edge_tts  # pip install edge-tts

    async def run():

        tts = edge_tts.Communicate(text, voice=voice)

        await tts.save(str(out_wav))

    asyncio.get_event_loop().run_until_complete(run())

