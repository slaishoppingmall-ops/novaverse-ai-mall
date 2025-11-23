@app.post("/tryon/sadtalker")
async def tryon_sadtalker(payload: dict):
    """
    Payload: { "image_path": "uploads/selfie.png", "audio_path": "uploads/voice.wav" }
    """
    import subprocess, os

    result_dir = "./uploads/talks"
    os.makedirs(result_dir, exist_ok=True)

    cmd = [
        "python", "../Sadtalker/SadTalker-main/inference.py",
        "--driven_audio", payload["audio_path"],
        "--source_image", payload["image_path"],
        "--preprocess", "full",
        "--still",
        "--result_dir", result_dir,
    ]
    subprocess.run(cmd, check=True)

    # find latest output
    files = sorted(os.listdir(result_dir))
    video_path = f"{result_dir}/{files[-1]}" if files else None
    return {"ok": True, "video_url": f"/{video_path}"}
