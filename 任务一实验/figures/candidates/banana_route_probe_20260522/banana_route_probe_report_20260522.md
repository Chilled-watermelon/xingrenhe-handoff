# Banana Route Probe Report 2026-05-22

Purpose: determine how Xiaoyun currently exposes Banana / Nano Banana image
models before generating more paper figures.

## 1. `/v1/models` Result

Endpoint:
`GET https://www.xiaoyunapi.com/v1/models`

Observed model count: 841.

Exact model presence:

| Model id | Present |
| --- | ---: |
| `nano-banana-pro-4k` | no |
| `nano-banana-pro` | no |
| `nano-banana-2-4k` | no |
| `nano-banana-2` | no |
| `gemini-3-pro-image-preview` | yes |
| `gemini-3.1-flash-image-preview` | yes |
| `gemini-2.5-flash-image` | yes |

Literal Banana / nano image matches:
- none

Gemini image matches:
- `gemini-2.5-flash-image`
- `gemini-2.5-flash-image-preview`
- `gemini-3-pro-image-preview`
- `gemini-3.1-flash-image-preview`

## 2. OpenAI Images Endpoint Tests

Endpoint:
`POST https://www.xiaoyunapi.com/v1/images/generations`

| Test | Payload model | Result |
| --- | --- | --- |
| `nano-banana-pro-4k`, `size=4096x2304` | `nano-banana-pro-4k` | `503 model_not_found` |
| `nano-banana-pro`, `size=4K` | `nano-banana-pro` | `503 model_not_found` |
| `gemini-3-pro-image-preview`, `size=4096x2304` | `gemini-3-pro-image-preview` | `500 get_channel_failed` |

Conclusion:
- Xiaoyun's OpenAI-style `/v1/images/generations` route does not currently expose
  Banana Pro under the tested aliases or under `gemini-3-pro-image-preview`.

## 3. Gemini Native Endpoint Tests

Endpoint:
`POST https://www.xiaoyunapi.com/v1beta/models/{model}:generateContent`

Alias tests:

| Model id | Result |
| --- | --- |
| `nano-banana-pro-4k` | `503 model_not_found` |
| `nano-banana-pro` | `503 model_not_found` |
| `nano-banana-2-4k` | `503 model_not_found` |
| `nano-banana-2` | `503 model_not_found` |

Working model test:

| Model id | Request | Result |
| --- | --- | --- |
| `gemini-3-pro-image-preview` | `responseModalities=["IMAGE"]`, `imageSize=4K`, `aspectRatio=16:9` | image returned, actual size `1408x768`, not 4K |

Saved probe JSON:
- `figures/candidates/banana_route_probe_20260522/banana_route_probe_20260522_130650.json`
- `figures/candidates/banana_route_probe_20260522/native_alias_probe_20260522_130748.json`

## Conclusion

Under the current Xiaoyun key and `auto` group:

1. `nano-banana-pro-4k` is not discoverable in `/v1/models`.
2. Literal `nano-banana-*` aliases fail on both `/v1/images/generations` and
   Gemini-native `generateContent`.
3. The only working Pro-like route is:
   `gemini-3-pro-image-preview` via
   `/v1beta/models/gemini-3-pro-image-preview:generateContent`.
4. That route returns images, but the observed output was `1408x768` despite
   requesting `imageSize=4K`.

Practical implication:
- If the requirement is "use Xiaoyun's documented Nano Banana Pro route", then
  `gemini-3-pro-image-preview` is the currently callable route.
- If the requirement is "literal `nano-banana-pro-4k` model id" or "verified
  4K pixel output", the current Xiaoyun `auto` group does not satisfy it.

Recommended next step:
- Do not generate paper candidates until the route is accepted.
- If the user wants true Banana 4K, ask Xiaoyun which model id / group exposes
  Nano Banana Pro 4K, or whether the key must be switched to a Banana-specific
  group/channel.
