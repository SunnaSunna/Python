"""Extract 3 random frames from a specified video path and save them to ./extracted_frames.

Usage:
    python extract_demo_frames.py

It uses OpenCV. Install with:
    python -m pip install opencv-python numpy
"""
from __future__ import annotations

import os
import random
import tempfile
from typing import List, Optional

try:
    import cv2
except Exception:
    cv2 = None  # type: ignore

import numpy as np

VIDEO_PATH = r"C:\Users\31940\Videos\Captures\demo.mp4"
OUT_DIR = os.path.join(os.getcwd(), "extracted_frames")
NUM_FRAMES = 3


def _ensure_cv2() -> None:
    if cv2 is None:
        raise ModuleNotFoundError(
            "OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
        )


def extract_random_frames(video_path: str, num_frames: int = 3, out_dir: Optional[str] = None, seed: Optional[int] = None) -> List[str]:
    _ensure_cv2()

    if seed is not None:
        random.seed(seed)

    if not os.path.isfile(video_path):
        raise FileNotFoundError(f"Video file not found: {video_path}")

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        cap.release()
        raise IOError(f"Unable to open video: {video_path}")

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
    if frame_count <= 0:
        frame_count = 0
        while True:
            ret, _ = cap.read()
            if not ret:
                break
            frame_count += 1
        cap.release()
        cap = cv2.VideoCapture(video_path)

    if frame_count <= 0:
        cap.release()
        raise ValueError("Video contains no readable frames")

    k = min(num_frames, frame_count)
    indices = sorted(random.sample(range(frame_count), k=k))

    out_dir = out_dir or tempfile.mkdtemp(prefix="frames_")
    os.makedirs(out_dir, exist_ok=True)

    saved_paths = []

    for idx in indices:
        cap.set(cv2.CAP_PROP_POS_FRAMES, float(idx))
        ret, frame = cap.read()
        if not ret or frame is None:
            found = False
            for forward in range(1, 4):
                pos = min(idx + forward, frame_count - 1)
                cap.set(cv2.CAP_PROP_POS_FRAMES, float(pos))
                ret, frame = cap.read()
                if ret and frame is not None:
                    found = True
                    break
            if not found:
                continue

        out_path = os.path.join(out_dir, f"frame_{idx}.png")
        cv2.imwrite(out_path, frame)
        saved_paths.append(out_path)

    cap.release()
    return saved_paths


if __name__ == "__main__":
    try:
        paths = extract_random_frames(VIDEO_PATH, num_frames=NUM_FRAMES, out_dir=OUT_DIR, seed=None)
        if paths:
            print("Saved frames:")
            for p in paths:
                print(" -", p)
        else:
            print("No frames extracted (video too short or read error)")
    except ModuleNotFoundError as e:
        print(e)
        print("Install OpenCV: python -m pip install opencv-python")
    except Exception as e:
        print("Error:", e)
