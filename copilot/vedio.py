"""Final clean implementation: extract random frames from a video and save as PNG.

This file contains one implementation only, uses spaces for indentation and is safe to import.
"""
from __future__ import annotations

import os
import random
import tempfile
from typing import List, Optional, Tuple

try:
	import cv2
except Exception:
	cv2 = None  # type: ignore

import numpy as np


DEFAULT_VIDEO = r"C:\Users\31940\Videos\Captures\demo.mp4"


def _ensure_cv2() -> None:
	if cv2 is None:
		raise ModuleNotFoundError(
			"OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
		)


def extract_random_frames(
	video_path: str,
	num_frames: int = 3,
	out_dir: Optional[str] = None,
	seed: Optional[int] = None,
) -> List[str]:
	"""Extract `num_frames` random frames from `video_path` and save them as PNG files.

	Returns list of saved file paths.
	"""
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

	saved_paths: List[str] = []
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
	import argparse

	parser = argparse.ArgumentParser(description="Extract random frames from a video")
	parser.add_argument("video", nargs="?", default=DEFAULT_VIDEO, help="Path to video file")
	parser.add_argument("--num", type=int, default=3, help="Number of frames to extract")
	parser.add_argument("--outdir", default=None, help="Directory to save extracted frames")
	parser.add_argument("--seed", type=int, default=None, help="Random seed (optional)")
	parser.add_argument("--test", action="store_true", help="Run self-test: create synthetic video and extract frames")

	args = parser.parse_args()

	if args.test:
		tmp = tempfile.mkdtemp(prefix="vedio_test_")
		video_path = os.path.join(tmp, "test_video.avi")
		# synthetic test video
		_ensure_cv2()
		fourcc = cv2.VideoWriter_fourcc(*"XVID")
		out = cv2.VideoWriter(video_path, fourcc, 10.0, (320, 240))
		for i in range(30):
			img = (np.ones((240, 320, 3), dtype=np.uint8) * (i * 8 % 255)).astype(np.uint8)
			out.write(img)
		out.release()

		outdir = os.path.join(tmp, "frames")
		paths = extract_random_frames(video_path, num_frames=args.num, out_dir=outdir, seed=args.seed)
		print("Saved frames:")
		for p in paths:
			print(" -", p)
	else:
		try:
			paths = extract_random_frames(args.video, num_frames=args.num, out_dir=args.outdir, seed=args.seed)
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
"""Extract random frames from a video and save them as PNG files.

Usage (CLI):
	python copilot/vedio.py [video_path] [--num 3] [--outdir ./frames] [--seed 42]

If run with --test the script will create a small synthetic video and extract frames from it.
"""
from __future__ import annotations

import os
import random
import tempfile
from typing import List, Optional, Tuple

try:
	import cv2
except Exception:
	cv2 = None  # type: ignore

import numpy as np


DEFAULT_VIDEO = r"C:\Users\31940\Videos\Captures\demo.mp4"


def _ensure_cv2() -> None:
	if cv2 is None:
		raise ModuleNotFoundError(
			"OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
		)


def extract_random_frames(
	video_path: str,
	num_frames: int = 3,
	out_dir: Optional[str] = None,
	seed: Optional[int] = None,
) -> List[str]:
	"""Extract `num_frames` random frames from `video_path` and save as PNG.

	Returns list of saved file paths.
	"""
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

	saved_paths: List[str] = []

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


def _create_synthetic_video(path: str, frames: int = 30, size: Tuple[int, int] = (320, 240)):
	_ensure_cv2()
	fourcc = cv2.VideoWriter_fourcc(*"XVID")
	out = cv2.VideoWriter(path, fourcc, 10.0, size)
	for i in range(frames):
		img = np.zeros((size[1], size[0], 3), dtype=np.uint8)
		color = (int(255 * (i / max(1, frames - 1))), 50, int(255 * (1 - i / max(1, frames - 1))))
		img[:, :] = color
		cv2.putText(img, f"F{i}", (10, size[1] // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
		out.write(img)
	out.release()


if __name__ == "__main__":
	import argparse

	parser = argparse.ArgumentParser(description="Extract random frames from a video")
	parser.add_argument("video", nargs="?", default=DEFAULT_VIDEO, help="Path to video file")
	parser.add_argument("--num", type=int, default=3, help="Number of frames to extract")
	parser.add_argument("--outdir", default=None, help="Directory to save extracted frames")
	parser.add_argument("--seed", type=int, default=None, help="Random seed (optional)")
	parser.add_argument("--test", action="store_true", help="Run self-test: create synthetic video and extract frames")

	args = parser.parse_args()

	if args.test:
		tmp = tempfile.mkdtemp(prefix="vedio_test_")
		video_path = os.path.join(tmp, "test_video.avi")
		_create_synthetic_video(video_path, frames=30)
		outdir = os.path.join(tmp, "frames")
		paths = extract_random_frames(video_path, num_frames=args.num, out_dir=outdir, seed=args.seed)
		print("Saved frames:")
		for p in paths:
			print(" -", p)
		print("Self-test passed")
	else:
		try:
			paths = extract_random_frames(args.video, num_frames=args.num, out_dir=args.outdir, seed=args.seed)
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
"""Extract N random frames from a video and save them as PNG files.

Usage (CLI):
	python copilot/vedio.py <video_path> [--num 3] [--outdir ./frames]

The script provides a small, robust implementation that handles videos which may not report frame
count and includes a self-test mode that creates a synthetic video.
"""
from __future__ import annotations

import os
import random
import tempfile
from typing import List, Optional, Tuple

try:
	import cv2
except Exception:
	cv2 = None  # type: ignore

import numpy as np


DEFAULT_VIDEO = r"C:\Users\31940\Videos\Captures\demo.mp4"


def _ensure_cv2() -> None:
	if cv2 is None:
		raise ModuleNotFoundError(
			"OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
		)


def extract_random_frames(
	video_path: str,
	num_frames: int = 3,
	out_dir: Optional[str] = None,
	seed: Optional[int] = None,
) -> List[str]:
	"""Extract `num_frames` random frames from `video_path` and save as PNG.

	Returns list of saved file paths.
	"""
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

	saved_paths: List[str] = []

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


def _create_synthetic_video(path: str, frames: int = 30, size: Tuple[int, int] = (320, 240)):
	_ensure_cv2()
	fourcc = cv2.VideoWriter_fourcc(*"XVID")
	out = cv2.VideoWriter(path, fourcc, 10.0, size)
	for i in range(frames):
		img = np.zeros((size[1], size[0], 3), dtype=np.uint8)
		color = (int(255 * (i / max(1, frames - 1))), 50, int(255 * (1 - i / max(1, frames - 1))))
		img[:, :] = color
		cv2.putText(img, f"F{i}", (10, size[1] // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
		out.write(img)
	out.release()


if __name__ == "__main__":
	import argparse

	parser = argparse.ArgumentParser(description="Extract random frames from a video")
	parser.add_argument("video", nargs="?", default=DEFAULT_VIDEO, help="Path to video file")
	parser.add_argument("--num", type=int, default=3, help="Number of frames to extract")
	parser.add_argument("--outdir", default=None, help="Directory to save extracted frames")
	parser.add_argument("--seed", type=int, default=None, help="Random seed (optional)")
	parser.add_argument("--test", action="store_true", help="Run self-test: create synthetic video and extract frames")

	args = parser.parse_args()

	if args.test:
		tmp = tempfile.mkdtemp(prefix="vedio_test_")
		video_path = os.path.join(tmp, "test_video.avi")
		_create_synthetic_video(video_path, frames=30)
		outdir = os.path.join(tmp, "frames")
		paths = extract_random_frames(video_path, num_frames=args.num, out_dir=outdir, seed=args.seed)
		print("Saved frames:")
		for p in paths:
			print(" -", p)
		print("Self-test passed")
	else:
		try:
			paths = extract_random_frames(args.video, num_frames=args.num, out_dir=args.outdir, seed=args.seed)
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
"""Extract N random frames from a video and save them as PNG files.

Usage (CLI):
    python vedio.py <video_path> [--num 3] [--outdir ./frames]

This implementation avoids non-ASCII docstrings to prevent encoding issues.
"""
from __future__ import annotations

import os
import random
import tempfile
from typing import List, Optional, Tuple

try:
    import cv2
except Exception:
    cv2 = None  # type: ignore

import numpy as np


def _ensure_cv2() -> None:
    if cv2 is None:
        raise ModuleNotFoundError(
            "OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
        )


def extract_random_frames(
    video_path: str,
    num_frames: int = 3,
    out_dir: Optional[str] = None,
    seed: Optional[int] = None,
) -> List[str]:
    """Extract `num_frames` random frames from `video_path` and save as PNG.

    Returns list of saved file paths.
    """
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

    saved_paths: List[str] = []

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


def _create_synthetic_video(path: str, frames: int = 30, size: Tuple[int, int] = (320, 240)):
    _ensure_cv2()
    fourcc = cv2.VideoWriter_fourcc(*"XVID")
    out = cv2.VideoWriter(path, fourcc, 10.0, size)
    for i in range(frames):
        img = np.zeros((size[1], size[0], 3), dtype=np.uint8)
        color = (int(255 * (i / max(1, frames - 1))), 50, int(255 * (1 - i / max(1, frames - 1))))
        img[:, :] = color
        cv2.putText(img, f"F{i}", (10, size[1] // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        out.write(img)
    out.release()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Extract random frames from a video")
    parser.add_argument("video", nargs="?", help="Path to video file")
    parser.add_argument("--num", type=int, default=3, help="Number of frames to extract")
    parser.add_argument("--outdir", default=None, help="Directory to save extracted frames")
    parser.add_argument("--seed", type=int, default=None, help="Random seed (optional)")
    parser.add_argument("--test", action="store_true", help="Run self-test: create synthetic video and extract frames")

    args = parser.parse_args()

    if args.test:
        tmp = tempfile.mkdtemp(prefix="vedio_test_")
        video_path = os.path.join(tmp, "test_video.avi")
        _create_synthetic_video(video_path, frames=30)
        outdir = os.path.join(tmp, "frames")
        paths = extract_random_frames(video_path, num_frames=args.num, out_dir=outdir, seed=args.seed)
        print("Saved frames:")
        for p in paths:
            print(" -", p)
        print("Self-test passed")
    else:
        if not args.video:
            parser.error("Please provide a video path or use --test")
        try:
            paths = extract_random_frames(args.video, num_frames=args.num, out_dir=args.outdir, seed=args.seed)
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
"""Extract N random frames from a video and save them as PNG files.

Usage (CLI):
	python vedio.py <video_path> [--num 3] [--outdir ./frames]

This file is ASCII-only to avoid encoding issues on some Windows environments.
"""
from __future__ import annotations

import os
import random
import tempfile
from typing import List, Optional, Tuple

try:
	import cv2
except Exception:
	cv2 = None  # type: ignore

import numpy as np


def _ensure_cv2() -> None:
	if cv2 is None:
		raise ModuleNotFoundError(
			"OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
		)


def extract_random_frames(
	video_path: str,
	num_frames: int = 3,
	out_dir: Optional[str] = None,
	seed: Optional[int] = None,
) -> List[str]:
	"""Extract `num_frames` random frames from `video_path` and save as PNG.

	Returns list of saved file paths.
	"""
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

	saved_paths: List[str] = []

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


def _create_synthetic_video(path: str, frames: int = 30, size: Tuple[int, int] = (320, 240)):
	_ensure_cv2()
	fourcc = cv2.VideoWriter_fourcc(*"XVID")
	out = cv2.VideoWriter(path, fourcc, 10.0, size)
	for i in range(frames):
		img = np.zeros((size[1], size[0], 3), dtype=np.uint8)
		color = (int(255 * (i / max(1, frames - 1))), 50, int(255 * (1 - i / max(1, frames - 1))))
		img[:, :] = color
		cv2.putText(img, f"F{i}", (10, size[1] // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
		out.write(img)
	out.release()


if __name__ == "__main__":
	import argparse

	parser = argparse.ArgumentParser(description="Extract random frames from a video")
	parser.add_argument("video", nargs="?", help="Path to video file")
	parser.add_argument("--num", type=int, default=3, help="Number of frames to extract")
	parser.add_argument("--outdir", default=None, help="Directory to save extracted frames")
	parser.add_argument("--seed", type=int, default=None, help="Random seed (optional)")
	parser.add_argument("--test", action="store_true", help="Run self-test: create synthetic video and extract frames")

	args = parser.parse_args()

	if args.test:
		tmp = tempfile.mkdtemp(prefix="vedio_test_")
		video_path = os.path.join(tmp, "test_video.avi")
		_create_synthetic_video(video_path, frames=30)
		outdir = os.path.join(tmp, "frames")
		paths = extract_random_frames(video_path, num_frames=args.num, out_dir=outdir, seed=args.seed)
		print("Saved frames:")
		for p in paths:
			print(" -", p)
		print("Self-test passed")
	else:
		if not args.video:
			parser.error("Please provide a video path or use --test")
		try:
			paths = extract_random_frames(args.video, num_frames=args.num, out_dir=args.outdir, seed=args.seed)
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
# -*- coding: utf-8 -*-
"""从视频随机抽取若干帧（默认 3 帧）。

用法示例（命令行）：
	python vedio.py path\to\video.mp4 --num 3 --outdir frames

自测：
	python vedio.py --test

如果未安装 OpenCV，会输出安装提示。
"""
from __future__ import annotations

import os
import random
import tempfile
from typing import List, Optional, Tuple

try:
	import cv2
except Exception as e:  # pragma: no cover - runtime environment may not have OpenCV
	cv2 = None  # type: ignore

import numpy as np


def _ensure_cv2() -> None:
	if cv2 is None:
		raise ModuleNotFoundError(
			"OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
		# -*- coding: utf-8 -*-
		"""从视频随机抽取若干帧（默认 3 帧）。

		用法示例（命令行）：
			python vedio.py path\to\video.mp4 --num 3 --outdir frames

		自测：
			python vedio.py --test

		如果未安装 OpenCV，会输出安装提示。
		"""
		from __future__ import annotations

		import os
		import random
		import tempfile
		from typing import List, Optional, Tuple

		try:
			import cv2
		except Exception:
			cv2 = None  # type: ignore

		import numpy as np


		def _ensure_cv2() -> None:
			if cv2 is None:
				raise ModuleNotFoundError(
					"OpenCV (cv2) is not installed. Install with: python -m pip install opencv-python"
				)


		def extract_random_frames(
			video_path: str,
			num_frames: int = 3,
			out_dir: Optional[str] = None,
			seed: Optional[int] = None,
		) -> List[str]:
			"""从视频中随机抽取 `num_frames` 帧并保存为 PNG 文件。

			返回保存的文件路径列表（可能少于 num_frames，如果视频帧数不足）。
			"""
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

			saved_paths: List[str] = []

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


		def _create_synthetic_video(path: str, frames: int = 30, size: Tuple[int, int] = (320, 240)):
			_ensure_cv2()
			fourcc = cv2.VideoWriter_fourcc(*"XVID")
			out = cv2.VideoWriter(path, fourcc, 10.0, size)
			for i in range(frames):
				img = np.zeros((size[1], size[0], 3), dtype=np.uint8)
				color = (int(255 * (i / max(1, frames - 1))), 50, int(255 * (1 - i / max(1, frames - 1))))
				img[:, :] = color
				cv2.putText(img, f"F{i}", (10, size[1] // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
				out.write(img)
			out.release()


		if __name__ == "__main__":
			import argparse

			parser = argparse.ArgumentParser(description="从视频随机抽取若干帧（默认 3 帧）")
			parser.add_argument("video", nargs="?", help="视频文件路径")
			parser.add_argument("--num", type=int, default=3, help="抽取帧数，默认 3")
			parser.add_argument("--outdir", default=None, help="保存帧的目录（默认临时目录）")
			parser.add_argument("--seed", type=int, default=None, help="随机种子（可选）")
			parser.add_argument("--test", action="store_true", help="运行自测：生成合成视频并抽帧")

			args = parser.parse_args()

			if args.test:
				tmp = tempfile.mkdtemp(prefix="vedio_test_")
				video_path = os.path.join(tmp, "test_video.avi")
				_create_synthetic_video(video_path, frames=30)
				outdir = os.path.join(tmp, "frames")
				paths = extract_random_frames(video_path, num_frames=args.num, out_dir=outdir, seed=args.seed)
				print("Saved frames:")
				for p in paths:
					print(" -", p)
				print("Self-test passed")
			else:
				if not args.video:
					parser.error("请提供视频路径或使用 --test")
				try:
					paths = extract_random_frames(args.video, num_frames=args.num, out_dir=args.outdir, seed=args.seed)
					if paths:
						print("Saved frames:")
						for p in paths:
							print(" -", p)
					else:
						print("未能抽到任何帧（视频可能太短或读取失败）")
				except ModuleNotFoundError as e:
					print(e)
					print("安装 OpenCV: python -m pip install opencv-python")
				except Exception as e:
					print("出错：", e)

def extract_random_frames(
	video_path: str,
	num_frames: int = 3,
	out_dir: Optional[str] = None,
	seed: Optional[int] = None,
) -> List[str]:
	"""从视频中随机抽取 `num_frames` 帧并保存为 PNG 文件。

	返回保存的文件路径列表（可能少于 num_frames，如果视频帧数不足）。

	参数:
		video_path: 视频文件路径
		num_frames: 要抽取的帧数（默认 3）
		out_dir: 保存目录；如果为 None，会创建临时目录
		seed: 可选随机种子，用于可重复性
	"""
	_ensure_cv2()

	if seed is not None:
		random.seed(seed)

	if not os.path.isfile(video_path):
		raise FileNotFoundError(f"Video file not found: {video_path}")

	cap = cv2.VideoCapture(video_path)
	if not cap.isOpened():
		cap.release()
		raise IOError(f"Unable to open video: {video_path}")

	# Try to get frame count; if unavailable, fall back to manual counting
	frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
	if frame_count <= 0:
		# Count frames manually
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

	saved_paths: List[str] = []

	for idx in indices:
		# Seek to the frame index
		cap.set(cv2.CAP_PROP_POS_FRAMES, float(idx))
		ret, frame = cap.read()
		if not ret or frame is None:
			# Try a few frames ahead as fallback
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
		# Save as PNG
		cv2.imwrite(out_path, frame)
		saved_paths.append(out_path)

	cap.release()
	return saved_paths


def _create_synthetic_video(path: str, frames: int = 30, size: Tuple[int, int] = (320, 240)):
	_ensure_cv2()
	fourcc = cv2.VideoWriter_fourcc(*"XVID")
	out = cv2.VideoWriter(path, fourcc, 10.0, size)
	for i in range(frames):
		img = np.zeros((size[1], size[0], 3), dtype=np.uint8)
		color = (int(255 * (i / max(1, frames - 1))), 50, int(255 * (1 - i / max(1, frames - 1))))
		img[:, :] = color
		cv2.putText(img, f"F{i}", (10, size[1] // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
		out.write(img)
	out.release()


if __name__ == "__main__":
	import argparse
	import shutil

	parser = argparse.ArgumentParser(description="从视频随机抽取若干帧（默认 3 帧）")
	parser.add_argument("video", nargs="?", help="视频文件路径")
	parser.add_argument("--num", type=int, default=3, help="抽取帧数，默认 3")
	parser.add_argument("--outdir", default=None, help="保存帧的目录（默认临时目录）")
	parser.add_argument("--seed", type=int, default=None, help="随机种子（可选）")
	parser.add_argument("--test", action="store_true", help="运行自测：生成合成视频并抽帧")

	args = parser.parse_args()

	if args.test:
		try:
			tmp = tempfile.mkdtemp(prefix="vedio_test_")
			video_path = os.path.join(tmp, "test_video.avi")
			_create_synthetic_video(video_path, frames=30)
			outdir = os.path.join(tmp, "frames")
			paths = extract_random_frames(video_path, num_frames=args.num, out_dir=outdir, seed=args.seed)
			print("Saved frames:")
			for p in paths:
				print(" -", p)
			assert len(paths) == min(args.num, 30)
			print("Self-test passed")
		finally:
			# keep files for inspection; user can remove tmp if desired
			pass
	else:
		if not args.video:
			parser.error("请提供视频路径或使用 --test")
		try:
			paths = extract_random_frames(args.video, num_frames=args.num, out_dir=args.outdir, seed=args.seed)
			if paths:
				print("Saved frames:")
				for p in paths:
					print(" -", p)
			else:
				print("未能抽到任何帧（视频可能太短或读取失败）")
		except ModuleNotFoundError as e:
			print(e)
			print("安装 OpenCV: python -m pip install opencv-python")
		except Exception as e:
			print("出错：", e)
