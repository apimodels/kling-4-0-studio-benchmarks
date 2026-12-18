#!/usr/bin/env python3
"""
Zero-dependency Python 3.9+ quickstart for Kling 4.5 (Kling 4.5 Preview) on APIMODELS.
Verified against live production endpoint: POST / GET https://api.apimodels.app/v1/video/generations

Supported workflows on model "kling-4.5" (permanent alias "kling-4.5-preview"):
  1) Text-to-Video & 52k-char Storyboard (--resolution 480p at $0.04165/s, or 1080p at $0.16745/s)
  2) First-Frame / Last-Frame / Dual-Keyframe Image-to-Video (--first-frame, --last-frame)
  3) 14-day 480p Draft -> 1080p Final Upgrade (--upgrade-draft <completed_480p_taskId> at $0.25/s)
  4) Async Webhook notification (--callback-url https://your-app.example.com/webhooks/kling)

Examples:
  export APIMODELS_API_KEY="sk-..."
  # 3s 480p smoke test ($0.125, fits inside $0.20 trial or $10 prepaid balance)
  python3 run_kling45_prompt.py "2D anime swordsman draws blade under falling sakura" --duration 3 --resolution 480p

  # Image-to-Video with first frame + optional webhook
  python3 run_kling45_prompt.py "Smooth 360-degree orbit around the serum bottle" \
    --first-frame "https://your-cdn.example.com/bottle.png" --duration 10 --resolution 480p

  # Promote a winning 480p draft taskId to 1080p within 14 days ($0.25/s)
  python3 run_kling45_prompt.py --upgrade-draft cmm_your_completed_480p_task_id
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ENDPOINT = "https://api.apimodels.app/v1/video/generations"


def api_json(method: str, url: str, api_key: str, payload: dict | None = None) -> dict:
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "apimodels-kling45-prompts-starter/2.0",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def poll_until_done(api_key: str, task_id: str, interval_sec: int = 10) -> dict:
    query_url = f"{ENDPOINT}?{urllib.parse.urlencode({'task_id': task_id})}"
    print(f"Polling GET {query_url} ...")
    while True:
        res = api_json("GET", query_url, api_key)
        data = res.get("data") or {}
        state = data.get("state", "pending")
        print(f"  state={state}")
        if state == "completed":
            urls = data.get("resultUrls") or []
            if urls:
                print(f"MP4 URL: {urls[0]}")
            return data
        if state == "failed":
            fail_msg = data.get("failMsg") or "Generation failed (not charged)"
            fail_code = data.get("failCode") or "FAILED"
            sys.exit(f"Task {task_id} failed ({fail_code}, $0.00 charged): {fail_msg}")
        time.sleep(interval_sec)


def build_payload(args: argparse.Namespace) -> dict:
    if args.upgrade_draft:
        payload: dict = {
            "model": args.model,
            "draft_task_id": args.upgrade_draft,
        }
        if args.callback_url:
            payload["callback_url"] = args.callback_url
        return payload

    if not args.prompt and not args.first_frame and not args.last_frame:
        sys.exit("Error: provide a prompt, --first-frame / --last-frame, or --upgrade-draft <taskId>.")

    duration_val: int | str = "auto" if str(args.duration).lower() == "auto" else int(args.duration)
    payload = {
        "model": args.model,
        "resolution": args.resolution,
        "duration": duration_val,
    }
    if args.prompt:
        payload["prompt"] = args.prompt
    if args.first_frame:
        payload["first_frame_url"] = args.first_frame
    if args.last_frame:
        payload["last_frame_url"] = args.last_frame
    # aspect_ratio applies to text-to-video only; I2V inherits the input frame aspect ratio.
    if not args.first_frame and not args.last_frame:
        payload["aspect_ratio"] = args.aspect_ratio
    if args.callback_url:
        payload["callback_url"] = args.callback_url
    return payload


def main() -> None:
    p = argparse.ArgumentParser(description="Run Kling 4.5 (kling-4.5 / kling-4.5-preview) via APIMODELS")
    p.add_argument("prompt", nargs="?", default="", help="Prompt or timecoded storyboard (up to 52k EN / 22k CJK chars)")
    p.add_argument(
        "--model",
        default="kling-4.5",
        choices=["kling-4.5", "kling-4.5-preview"],
        help="Both kling-4.5 and permanent alias kling-4.5-preview select the same model",
    )
    p.add_argument(
        "--resolution",
        choices=["480p", "1080p"],
        default="480p",
        help="480p Sample Mode ($0.04165/s) or 1080p HD Final ($0.16745/s). Default: 480p",
    )
    p.add_argument(
        "--duration",
        default="5",
        help="Integer seconds 3..45, or 'auto' (note: 'auto' pre-holds 45s max and settles to actual output seconds)",
    )
    p.add_argument("--aspect-ratio", default="16:9", help="T2V aspect ratio: 16:9, 9:16, 1:1, 4:3, 3:4, 21:9, adaptive")
    p.add_argument("--first-frame", default="", help="Public HTTPS URL or base64 data URI for opening keyframe")
    p.add_argument("--last-frame", default="", help="Public HTTPS URL or base64 data URI for closing keyframe")
    p.add_argument("--upgrade-draft", default="", help="Completed 480p taskId (within 14 days) to render in 1080p ($0.25/s)")
    p.add_argument("--callback-url", default="", help="Optional public HTTPS webhook URL notified on completed/failed")
    p.add_argument("--dry-run", action="store_true", help="Print exact POST JSON payload and estimated cost without calling API")
    args = p.parse_args()

    payload = build_payload(args)
    if args.dry_run:
        rate = 0.25 if (args.upgrade_draft or args.resolution == "1080p") else 0.065
        if args.upgrade_draft:
            est = f"${rate:.2f}/s (inherits draft duration)"
        elif payload.get("duration") == "auto":
            est = f"${rate:.3f}/s (pre-holds 45s = ${45 * rate:.3f}, settles to actual output seconds)"
        else:
            secs = int(payload["duration"])
            est = f"${secs * rate:.3f} ({secs}s x ${rate:.3f}/s)"
        print(f"# POST {ENDPOINT}  |  Estimated cost: {est}")
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return

    api_key = os.environ.get("APIMODELS_API_KEY", "").strip()
    if not api_key:
        sys.exit("Error: set APIMODELS_API_KEY first (self-serve key at https://apimodels.app, no enterprise approval required).")

    created = api_json("POST", ENDPOINT, api_key, payload)
    if created.get("code") != 200:
        sys.exit(f"Rejected before billing ($0.00 charged): {json.dumps(created, ensure_ascii=False)}")

    task_id = created["data"]["taskId"]
    print(f"Submitted taskId={task_id}")
    if args.callback_url:
        print(f"Webhook registered: results will be POSTed to {args.callback_url}")
    done = poll_until_done(api_key, task_id)
    print(json.dumps(done, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
