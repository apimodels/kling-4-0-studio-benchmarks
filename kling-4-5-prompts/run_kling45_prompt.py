#!/usr/bin/env python3
"""
Zero-dependency Python quickstart for Kling 4.5 Preview on APIMODELS.
Demonstrates the two-stage Sample ($0.065/s 480p) -> 14-day draft_task_id 1080p Upgrade ($0.25/s) workflow.

Usage:
  export APIMODELS_API_KEY="sk-..."
  python3 run_kling45_prompt.py "Shot 1 (0-5s): ..." --duration 10
  python3 run_kling45_prompt.py --upgrade-draft <taskId>
"""
import argparse
import json
import os
import sys
import time
import urllib.request

BASE = "https://api.apimodels.app/v1"


def api_call(method: str, path: str, payload=None):
    key = os.environ.get("APIMODELS_API_KEY")
    if not key:
        sys.exit("Error: set APIMODELS_API_KEY environment variable first (get one at https://apimodels.app).")
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        f"{BASE}{path}",
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "apimodels-kling45-prompts-starter/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def poll(task_id: str):
    print(f"Polling task {task_id} ...")
    while True:
        res = api_call("GET", f"/video/generations/{task_id}")
        status = (res.get("status") or res.get("data", {}).get("status") or "").lower()
        print(f"  status={status}")
        if status in ("succeeded", "completed", "done"):
            return res
        if status in ("failed", "error", "canceled"):
            sys.exit(f"Task failed (charged $0.00): {json.dumps(res, ensure_ascii=False)}")
        time.sleep(5)


def main():
    p = argparse.ArgumentParser(description="Run Kling 4.5 Preview via APIMODELS")
    p.add_argument("prompt", nargs="?", default="", help="Prompt text for 480p Sample or 1080p Final")
    p.add_argument("--duration", type=int, default=5, help="Duration in seconds (3..45)")
    p.add_argument("--mode", choices=["std", "pro"], default="std", help="std=480p Sample ($0.065/s), pro=1080p Final ($0.25/s)")
    p.add_argument("--aspect-ratio", default="16:9", help="Aspect ratio (16:9, 9:16, 1:1, etc.)")
    p.add_argument("--upgrade-draft", default="", help="Existing 480p sample taskId to upgrade to 1080p within 14 days")
    args = p.parse_args()

    if args.upgrade_draft:
        payload = {"model": "kling-4.5-preview", "draft_task_id": args.upgrade_draft, "mode": "pro"}
    else:
        if not args.prompt:
            sys.exit("Provide a prompt string or --upgrade-draft <taskId>")
        payload = {
            "model": "kling-4.5-preview",
            "prompt": args.prompt,
            "duration": args.duration,
            "mode": args.mode,
            "aspect_ratio": args.aspect_ratio,
        }

    created = api_call("POST", "/video/generations", payload)
    task_id = created.get("id") or created.get("task_id") or created.get("data", {}).get("id")
    print("Submitted:", json.dumps(created, ensure_ascii=False))
    if task_id:
        done = poll(task_id)
        print("Result:", json.dumps(done, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
