#!/usr/bin/env python3
"""
Zero-dependency Python 3.9+ quickstart for the Kling 25-Model Suite on APIMODELS.
Covers:
  1. kling-4.0 / kling-4.0-flash (Start-Middle-End Keyframes & @subject / @voice)
  2. kling-3.0-motion-control (Full-body + facial motion transfer from driving video)
  3. kling-lip-sync (Phoneme-accurate video lip-sync at $0.067 / 5s, $0 face detection)
  4. kling-avatar (Up to 300-second / 5-minute talking presenter avatar from 1 portrait + audio)

Docs & Playgrounds:
  https://apimodels.app/access/kling-api-pricing
  https://apimodels.app/models/kling-4.0
  https://apimodels.app/models/kling-motion-control
  https://apimodels.app/models/kling-lip-sync
  https://apimodels.app/models/kling-avatar
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE_URL = os.environ.get("APIMODELS_BASE_URL", "https://api.apimodels.app/v1")
API_KEY = os.environ.get("APIMODELS_API_KEY", "")


def api_request(method: str, path: str, payload: dict | None = None) -> dict:
    if not API_KEY:
        raise SystemExit("Set APIMODELS_API_KEY first (get $0.20 trial credit at https://apimodels.app)")
    url = f"{BASE_URL.rstrip('/')}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "apimodels-kling-suite-quickstart/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {err.code} on {path}: {body}") from err


def submit_and_poll(payload: dict, poll_interval: float = 5.0, max_wait: float = 600.0) -> dict:
    created = api_request("POST", "/video/generations", payload)
    task_id = created.get("id") or created.get("task_id")
    print(f"[submitted] model={payload['model']} task_id={task_id}")
    deadline = time.time() + max_wait
    while time.time() < deadline:
        status_obj = api_request("GET", f"/video/generations/{task_id}")
        status = (status_obj.get("status") or "").lower()
        if status in ("succeeded", "completed", "success"):
            print(f"[completed] url={status_obj.get('url') or status_obj.get('output')}")
            return status_obj
        if status in ("failed", "error", "canceled"):
            raise RuntimeError(f"Task {task_id} failed ($0.00 charged): {json.dumps(status_obj)}")
        time.sleep(poll_interval)
    raise TimeoutError(f"Task {task_id} still running after {max_wait}s; resume with GET /video/generations/{task_id}")


EXAMPLES = {
    "kling_4_0_flash": {
        "model": "kling-4.0-flash",
        "prompt": "Vertical 9:16 handheld neon street food closeup in Tokyo rain, shallow depth of field, natural steam and sizzling ambient audio",
        "duration": 5,
        "aspect_ratio": "9:16",
        "resolution": "720p",
    },
    "motion_control": {
        "model": "kling-3.0-motion-control",
        "prompt": "Keep character outfit and studio lighting consistent while transferring dance choreography",
        "image_url": "https://apimodels.app/samples/character-front.png",
        "video_url": "https://apimodels.app/samples/dance-driver-5s.mp4",
        "character_orientation": "video",
    },
    "lip_sync": {
        "model": "kling-lip-sync",
        "video_url": "https://apimodels.app/samples/presenter-720p.mp4",
        "audio_url": "https://apimodels.app/samples/en-voiceover-5s.mp3",
    },
    "avatar_5min": {
        "model": "kling-avatar",
        "prompt": "Calm founder speaking naturally to camera with subtle head nods",
        "image_url": "https://apimodels.app/samples/founder-portrait.png",
        "audio_url": "https://apimodels.app/samples/product-walkthrough-30s.mp3",
        "mode": "std",
    },
}


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "dry-run"
    if mode == "dry-run":
        print("Available Kling 25-Model payloads (pass key name to run live):")
        print(json.dumps(EXAMPLES, indent=2))
        sys.exit(0)
    if mode not in EXAMPLES:
        raise SystemExit(f"Unknown mode '{mode}'. Choose from: {', '.join(EXAMPLES)}")
    submit_and_poll(EXAMPLES[mode])
