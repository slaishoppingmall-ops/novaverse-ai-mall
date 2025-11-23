import os
from typing import Iterable, Iterator, List, Optional, Tuple, Union

import cv2
import torch
from tqdm import tqdm

from src.utils.videoio import load_video_to_cv2

# ----------------------------- Optional deps -----------------------------
# GFPGAN can fail to install on Windows / Py3.13. Make it optional.
try:
    from gfpgan import GFPGANer  # type: ignore
    _HAS_GFPGAN = True
except Exception:
    GFPGANer = None  # type: ignore
    _HAS_GFPGAN = False


# ----------------------------- Helpers -----------------------------
class _GeneratorWithLen:
    """Wrap a generator and expose __len__ so callers can use len()."""

    def __init__(self, gen: Iterator, length: int):
        self._gen = gen
        self._len = length

    def __len__(self) -> int:
        return self._len

    def __iter__(self) -> Iterator:
        return self._gen


def _ensure_frames(
    images: Union[str, List],
) -> Tuple[List, Optional[int]]:
    """
    Accept either:
      - path to a video file (string)
      - list of RGB numpy frames
    Returns (frames_list, original_len_if_known)
    """
    if isinstance(images, str) and os.path.isfile(images):
        frames = load_video_to_cv2(images)  # returns a Python list (RGB)
        return frames, len(frames)
    if isinstance(images, list):
        return images, len(images)
    # Fallback: try to iterate once and store (ensures we have length)
    frames = list(images)  # type: ignore
    return frames, len(frames)


def _find_model_path(
    model_name: str,
    url: str,
) -> str:
    """
    Resolve checkpoint path in common locations, else fall back to URL.
    Search order:
      - gfpgan/weights/<model_name>.pth
      - checkpoints/<model_name>.pth
      - checkpoints/gfpgan/<model_name>.pth
      - <url> (let GFPGANer download)
    """
    candidates = [
        os.path.join("gfpgan", "weights", f"{model_name}.pth"),
        os.path.join("checkpoints", f"{model_name}.pth"),
        os.path.join("checkpoints", "gfpgan", f"{model_name}.pth"),
    ]
    for p in candidates:
        if os.path.isfile(p):
            return p
    return url


def _maybe_build_bg_upsampler(bg_upsampler: str):
    """
    Build a RealESRGAN background upsampler if CUDA + deps available.
    Gracefully return None otherwise.
    """
    if bg_upsampler.lower() != "realesrgan":
        return None

    if not torch.cuda.is_available():
        # On CPU, RealESRGAN is too slow; skip silently.
        return None

    # Import heavy deps lazily & guard failures.
    try:
        from basicsr.archs.rrdbnet_arch import RRDBNet  # type: ignore
        from realesrgan import RealESRGANer  # type: ignore
    except Exception:
        return None

    try:
        model = RRDBNet(
            num_in_ch=3,
            num_out_ch=3,
            num_feat=64,
            num_block=23,
            num_grow_ch=32,
            scale=2,
        )
        upsampler = RealESRGANer(
            scale=2,
            model_path=(
                "https://github.com/xinntao/Real-ESRGAN/"
                "releases/download/v0.2.1/RealESRGAN_x2plus.pth"
            ),
            model=model,
            tile=400,
            tile_pad=10,
            pre_pad=0,
            half=True,  # CUDA fp16
        )
        return upsampler
    except Exception:
        return None


# ----------------------------- Public API -----------------------------
def enhancer_list() -> List[str]:
    """
    Return available face enhancer methods at runtime.
    Currently only 'gfpgan' is supported, and only if import succeeded.
    """
    return ["gfpgan"] if _HAS_GFPGAN else []


def enhancer_generator_with_len(
    images: Union[str, List],
    method: str = "gfpgan",
    bg_upsampler: str = "realesrgan",
):
    """
    Same as enhancer_generator_no_len, but exposes __len__ for progress bars.
    """
    frames, n = _ensure_frames(images)
    gen = enhancer_generator_no_len(frames, method=method, bg_upsampler=bg_upsampler)
    return _GeneratorWithLen(gen, n if n is not None else 0)


def enhancer_generator_no_len(
    images: Union[str, List],
    method: str = "gfpgan",
    bg_upsampler: str = "realesrgan",
) -> Iterator:
    """
    Generator that enhances frames one-by-one to save RAM.

    - images: list of RGB numpy arrays OR path to a video file
    - method: 'gfpgan' | 'none'
    - bg_upsampler: 'realesrgan' | 'none'
    """
    print("face enhancer…")

    frames, n = _ensure_frames(images)

    # Fast path: explicit 'none' or unavailable GFPGAN -> no-op passthrough
    if method is None or str(method).lower() in ("none", "", "null"):
        for f in tqdm(frames, desc="Face Enhancer (no-op)"):
            yield f
        return

    if method.lower() != "gfpgan" or not _HAS_GFPGAN or GFPGANer is None:
        # Method unsupported or GFPGAN missing -> no-op
        for f in tqdm(frames, desc="Face Enhancer (skipped)"):
            yield f
        return

    # ------------------------ set up GFPGAN restorer ------------------------
    # Defaults mirror common SadTalker configs
    arch = "clean"
    channel_multiplier = 2
    model_name = "GFPGANv1.4"
    url = (
        "https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/"
        "GFPGANv1.4.pth"
    )

    model_path = _find_model_path(model_name, url)

    # ------------------------ set up background upsampler ------------------------
    upsampler = _maybe_build_bg_upsampler(bg_upsampler)

    restorer = GFPGANer(  # type: ignore
        model_path=model_path,
        upscale=2,
        arch=arch,
        channel_multiplier=channel_multiplier,
        bg_upsampler=upsampler,
    )

    # ------------------------ restore ------------------------
    for img in tqdm(frames, desc="Face Enhancer"):
        # Expect RGB frames. GFPGAN expects BGR (OpenCV).
        bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

        # restore faces and background if necessary
        # returns: cropped_faces, restored_faces, restored_img
        _, _, restored_bgr = restorer.enhance(  # type: ignore
            bgr,
            has_aligned=False,
            only_center_face=False,
            paste_back=True,
        )

        restored_rgb = cv2.cvtColor(restored_bgr, cv2.COLOR_BGR2RGB)
        yield restored_rgb
