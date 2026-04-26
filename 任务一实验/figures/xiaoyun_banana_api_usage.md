# Xiaoyun Banana Image API Usage

Purpose: reusable notes for future windows/agents that need to generate Figure 1
or other research-paper figures through Xiaoyun API.

## Security Rule

Do **not** write the real API key into project files, prompts, logs, or committed
scripts. Pass it through an environment variable:

```bash
export XIAOYUN_API_KEY="sk-..."
```

If a key is accidentally pasted into chat, do not echo it back in outputs.

## Base API

- Provider: Xiaoyun API
- Base URL: `https://www.xiaoyunapi.com/v1`
- Format: OpenAI-compatible
- Image endpoint: `POST /images/generations`
- Model-list endpoint: `GET /models`
- Auth header: `Authorization: Bearer $XIAOYUN_API_KEY`

## Confirmed Working Models

The following were confirmed by `/v1/models` and actual image calls:

- `nano-banana-2-4k`
- `nano-banana-pro-4k`
- `gemini-2.5-flash-image` was used only for smoke testing, not for final paper
  figures.

Useful Banana-family candidates visible in the model list:

- `nano-banana`
- `nano-banana-2`
- `nano-banana-2-2k`
- `nano-banana-2-4k`
- `nano-banana-pro`
- `nano-banana-pro-2k`
- `nano-banana-pro-4k`
- `nano-banana-hd`
- `fal-ai/nano-banana`
- `fal-ai/nano-banana/edit`

For high-ceiling Figure 1 generation, prefer:

1. `nano-banana-pro-4k`
2. `nano-banana-2-4k`
3. `nano-banana-hd` only as a backup style probe

## Pricing Observed From Public Pricing Endpoint

Endpoint checked: `https://www.xiaoyunapi.com/api/pricing`

Observed fields:

- `nano-banana-2-4k`: `model_price = 0.2`
- `nano-banana-pro-4k`: `model_price = 0.4`
- `nano-banana-hd`: `model_price = 0.12`

Interpretation used in this project: roughly RMB per successful image call.
Always verify in the Xiaoyun usage log because disconnected upstream calls may
or may not be billed.

## Minimal Model/Auth Test

```python
import json
import os
import urllib.request

key = os.environ["XIAOYUN_API_KEY"]
req = urllib.request.Request(
    "https://www.xiaoyunapi.com/v1/models",
    headers={
        "Authorization": f"Bearer {key}",
        "User-Agent": "Mozilla/5.0",
    },
)

with urllib.request.urlopen(req, timeout=30) as r:
    obj = json.loads(r.read().decode("utf-8", "ignore"))
    print(r.status, len(obj.get("data", [])))
```

Expected result: HTTP 200 and a large model count.

## Minimal Image Generation Test

Use only for smoke testing. Do not spend strong models on this.

```python
import json
import os
import urllib.request

key = os.environ["XIAOYUN_API_KEY"]
payload = {
    "model": "gemini-2.5-flash-image",
    "prompt": "A minimal flat vector test image: one blue circle on a white background. No text.",
    "n": 1,
    "size": "1024x1024",
    "response_format": "url",
}

req = urllib.request.Request(
    "https://www.xiaoyunapi.com/v1/images/generations",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0",
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=120) as r:
    obj = json.loads(r.read().decode("utf-8", "ignore"))
    print(obj["data"][0]["url"])
    print(obj.get("usage"))
```

## Production Figure Generation Pattern

Use a saved prompt file and save both the generated image and a JSON log.

```python
import json
import os
import time
import urllib.request
from pathlib import Path

key = os.environ["XIAOYUN_API_KEY"]
model = "nano-banana-pro-4k"
prompt_path = Path("任务一实验/figures/prompts/figure1_architecture_prompt_v24_pro_fix.md")
out_dir = Path("任务一实验/figures/candidates")
desktop = Path("/Users/ginger/Desktop")

prompt = prompt_path.read_text(encoding="utf-8").split("## English Prompt", 1)[-1].strip()

payload = {
    "model": model,
    "prompt": prompt,
    "n": 1,
    "size": "4096x2304",
    "response_format": "url",
}

started = time.time()
req = urllib.request.Request(
    "https://www.xiaoyunapi.com/v1/images/generations",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0",
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=300) as r:
    obj = json.loads(r.read().decode("utf-8", "ignore"))

url = obj["data"][0]["url"]
with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=180) as r:
    image_bytes = r.read()

name = "figure1_candidate_nano-banana-pro-4k.png"
(out_dir / name).write_bytes(image_bytes)
(desktop / name).write_bytes(image_bytes)

log = {
    "model": model,
    "elapsed_sec": round(time.time() - started, 2),
    "url": url,
    "usage": obj.get("usage"),
    "bytes": len(image_bytes),
    "estimated_price_rmb": 0.4,
}
(out_dir / "figure1_candidate_generation_log.json").write_text(
    json.dumps(log, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
```

## Current Best Figure 1 Candidate

Best current image:

- `figures/candidates/figure1_v24_profix_nano-banana-pro-4k_2026-05-16.png`
- Desktop copy: `figure1_v24_profix_nano-banana-pro-4k_2026-05-16.png`

Review note:

- `figures/candidates/figure1_banana_generation_review_2026-05-16.md`

Current judgment: this is the best visual base so far. It has a clean three-panel
structure and avoids the previous eye/biology/AI-poster problems. It still needs
final formula and typography QA before insertion into the paper.

## Prompting Lessons

For this paper, strong prompts should:

- say "scientific architecture figure", not "beautiful illustration";
- keep the three-panel narrative: failure -> memory architecture -> computation;
- explicitly ban eyes, brains, biological amygdala, neurons, black holes, planets,
  and 3D hyperbolic surfaces;
- require no duplicate cards or duplicate modules;
- tell the model to put red crosses beside text, not over text;
- minimize formulas to 3 core equations;
- prefer short labels over explanatory paragraphs;
- ask for Illustrator/draw.io/TikZ-style vector output.

## Spend Discipline

Default policy:

1. Write or revise the prompt first.
2. Generate at most 1 image per model per iteration.
3. Review images manually before further calls.
4. Use `nano-banana-pro-4k` when chasing final quality.
5. Use `nano-banana-2-4k` as a structure/style comparison.
6. Record every candidate in `figures/candidates/` with a short judgment note.

