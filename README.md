# Muse Video 2 API

Python, JavaScript and curl examples for **Meta Muse Video 2** on Muapi: text-to-video, image-to-video, reference-to-video, video edit and video extend, with native synchronized audio (dialogue, sound effects, music) in 720p, up to 30 seconds per clip.

[Muse Video 2 API landing page](https://muapi.ai/muse-video) · [API reference](https://muapi.ai/docs/api-reference) · [Playground](https://muapi.ai/playground/muse-video-2-text-to-video) · [Create an API key](https://muapi.ai/access-keys) · [muapi.ai](https://muapi.ai)

<!-- packages:start -->
## 📦 Install

| Model | Use | Install |
| --- | --- | --- |
| Muse Video 2 | JavaScript / TypeScript | [`npm install muse-video-2-api`](https://www.npmjs.com/package/muse-video-2-api) |
| Muse Video 2 | n8n | community node [`n8n-nodes-muse-video-2-api`](https://www.npmjs.com/package/n8n-nodes-muse-video-2-api) |

These call MuAPI's hosted API, which needs a [key](https://muapi.ai/access-keys); every run is billed.
<!-- packages:end -->

## Related Projects

- [Muse Video API on Hugging Face](https://huggingface.co/Muapi/Muse-Video-API)
- [MuAPI](https://muapi.ai) — Unified API for image, video, and audio generation across hundreds of AI models.
- [awesome-ai-video-models](https://github.com/Anil-matcha/awesome-ai-video-models) — model, API and price comparison list for AI video
- [AI-Video-API](https://github.com/Anil-matcha/AI-Video-API) — compare AI video endpoints on Muapi
- [Image-to-Video-API](https://github.com/Anil-matcha/Image-to-Video-API) — image-to-video endpoints on Muapi
- [AI-Video-Editing-API](https://github.com/Anil-matcha/AI-Video-Editing-API) — video editing endpoints on Muapi
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) — open-source generative media studio built on Muapi
- [muapi-cli](https://github.com/SamurAIGPT/muapi-cli) — call Muapi models from the terminal

## Endpoints

All endpoints are `POST https://api.muapi.ai/api/v1/<endpoint>` with an `x-api-key` header.

| Endpoint | Mode | Key fields |
|---|---|---|
| `muse-video-2-text-to-video` | Text to video | `prompt`, `aspect_ratio`, `duration` |
| `muse-video-2-image-to-video` | Image to video | `image_url`, `prompt`, `aspect_ratio` (optional), `duration` |
| `muse-video-2-reference-to-video` | Reference to video | `prompt`, `images_list` (up to 20), `audios_list` (up to 5), `aspect_ratio`, `duration` |
| `muse-video-2-video-edit` | Video edit | `prompt`, `video_url` (4 to 30 s), `images_list`, `audios_list`, `aspect_ratio` (optional) |
| `muse-video-2-video-extend` | Video extend | `prompt`, `video_url` (4 s or longer), `images_list`, `audios_list`, `duration` (length of the new segment) |

- `duration`: 4 to 30 seconds, default 5.
- `aspect_ratio`: `16:9` (default), `9:16`, `1:1`, `4:3`, `3:4`, `21:9`. For image-to-video, edit and extend, leave it unset to match the closest ratio of your input media.
- Output: 720p MP4 with audio.
- Reference media by order in the prompt: `@Image1` to `@Image20`, `@Audio1` to `@Audio5`.
- Put spoken dialogue in double quotes inside the prompt; describe sound effects and ambience in plain words.

## Pricing

| | Rate |
|---|---|
| Text, image and reference to video | $0.09 per second of output video |
| Video edit and video extend | $0.09 per second of input video plus output video |

| Duration | 5 s | 10 s | 20 s | 30 s |
|---|---|---|---|---|
| Text, image, reference to video | $0.45 | $0.90 | $1.80 | $2.70 |

Check the [landing page](https://muapi.ai/muse-video) for current prices.

## Quick start

Muapi is asynchronous: submit a request, keep the returned `request_id`, then poll the result endpoint.

```bash
curl -X POST https://api.muapi.ai/api/v1/muse-video-2-text-to-video \
  -H "Content-Type: application/json" \
  -H "x-api-key: $MUAPI_API_KEY" \
  -d '{
    "prompt": "A chef plates ramen in a tiny night kitchen, steam rising. He says \"Order up!\" Sizzling pans and soft jazz.",
    "aspect_ratio": "16:9",
    "duration": 8
  }'

curl https://api.muapi.ai/api/v1/predictions/$REQUEST_ID/result \
  -H "x-api-key: $MUAPI_API_KEY"
```

The response to the first call is `{"request_id": "...", "status": "processing"}`. The poll returns `status` (`processing`, `completed`, `failed`) and, when completed, `outputs` with the video URL.

### Python client

```python
from muse_video import MuseVideo

client = MuseVideo()  # reads MUAPI_API_KEY

# Text to video
url = client.text_to_video('A drone shot over a misty fjord at sunrise, gentle orchestral music', duration=10)

# Image to video
url = client.image_to_video("https://example.com/portrait.jpg", "She turns and smiles at the camera")

# Reference to video: @Image1 and @Audio1 follow list order
url = client.reference_to_video(
    '@Image1 walks through a neon market and speaks in the voice of @Audio1: "We made it."',
    images=["https://example.com/hero.png"],
    audios=["https://example.com/voice.mp3"],
    duration=8,
)

# Edit and extend
url = client.video_edit("https://example.com/clip.mp4", "Change the scene to a snowy evening")
url = client.video_extend("https://example.com/clip.mp4", "Continue as the camera pulls back", duration=8)
```

Pass `wait=False` to any method to get the `request_id` back immediately and poll later with `client.wait(request_id)`. You can also set a webhook with the `?webhook=<url>` query parameter on submit.

Runnable scripts are in [`examples/`](examples):

```bash
pip install -r requirements.txt
export MUAPI_API_KEY=your_key
python3 examples/text_to_video.py "a cat surfing a wave at sunset"
python3 examples/image_to_video.py https://example.com/portrait.jpg "she smiles"
python3 examples/reference_to_video.py IMAGE_URL AUDIO_URL
python3 examples/video_edit.py VIDEO_URL "make it snowy"
python3 examples/video_extend.py VIDEO_URL "continue the shot"
node examples/text_to_video.mjs "a cat surfing a wave at sunset"
```

## Choosing a mode

| You have | Use |
|---|---|
| Only an idea | `muse-video-2-text-to-video` |
| A still image to animate | `muse-video-2-image-to-video` |
| Characters, products or a voice to keep consistent | `muse-video-2-reference-to-video` |
| A clip to restyle or change | `muse-video-2-video-edit` |
| A clip to continue | `muse-video-2-video-extend` |

## Resources

- Landing page: <https://muapi.ai/muse-video>
- API reference: <https://muapi.ai/docs/api-reference>
- Playground: <https://muapi.ai/playground/muse-video-2-text-to-video>
- AI video API comparison: <https://muapi.ai/ai-video-api>
