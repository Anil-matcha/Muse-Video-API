"""Minimal Python client for the Muse Video 2 API on Muapi.

    from muse_video import MuseVideo
    client = MuseVideo()  # reads MUAPI_API_KEY
    url = client.text_to_video("A chef plates ramen, steam rising. \"Order up!\"", duration=8)
"""
import os
import time
import requests

BASE = "https://api.muapi.ai/api/v1"
RATIOS = ("16:9", "9:16", "1:1", "4:3", "3:4", "21:9")


class MuseVideo:
    def __init__(self, api_key=None, poll_interval=5, timeout=900):
        self.key = api_key or os.environ["MUAPI_API_KEY"]
        self.headers = {"x-api-key": self.key, "Content-Type": "application/json"}
        self.poll_interval = poll_interval
        self.timeout = timeout

    def _submit(self, endpoint, body):
        body = {k: v for k, v in body.items() if v not in (None, "", [])}
        r = requests.post(f"{BASE}/{endpoint}", headers=self.headers, json=body, timeout=60)
        r.raise_for_status()
        return r.json()["request_id"]

    def wait(self, request_id):
        deadline = time.time() + self.timeout
        while time.time() < deadline:
            res = requests.get(f"{BASE}/predictions/{request_id}/result", headers=self.headers, timeout=60).json()
            if res.get("status") == "completed":
                return res["outputs"][0]
            if res.get("status") == "failed":
                raise RuntimeError(f"generation failed: {res}")
            time.sleep(self.poll_interval)
        raise TimeoutError(request_id)

    def text_to_video(self, prompt, aspect_ratio="16:9", duration=5, wait=True):
        rid = self._submit("muse-video-2-text-to-video", {"prompt": prompt, "aspect_ratio": aspect_ratio, "duration": duration})
        return self.wait(rid) if wait else rid

    def image_to_video(self, image_url, prompt, aspect_ratio=None, duration=5, wait=True):
        rid = self._submit("muse-video-2-image-to-video", {"image_url": image_url, "prompt": prompt, "aspect_ratio": aspect_ratio, "duration": duration})
        return self.wait(rid) if wait else rid

    def reference_to_video(self, prompt, images=None, audios=None, aspect_ratio="16:9", duration=5, wait=True):
        rid = self._submit("muse-video-2-reference-to-video", {"prompt": prompt, "images_list": images, "audios_list": audios, "aspect_ratio": aspect_ratio, "duration": duration})
        return self.wait(rid) if wait else rid

    def video_edit(self, video_url, prompt, images=None, audios=None, aspect_ratio=None, wait=True):
        rid = self._submit("muse-video-2-video-edit", {"video_url": video_url, "prompt": prompt, "images_list": images, "audios_list": audios, "aspect_ratio": aspect_ratio})
        return self.wait(rid) if wait else rid

    def video_extend(self, video_url, prompt, duration=5, images=None, audios=None, wait=True):
        rid = self._submit("muse-video-2-video-extend", {"video_url": video_url, "prompt": prompt, "duration": duration, "images_list": images, "audios_list": audios})
        return self.wait(rid) if wait else rid
