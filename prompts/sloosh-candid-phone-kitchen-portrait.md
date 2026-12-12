# Anti-Plastic Candid Phone Snapshot (Structured Field Labels)

去 AI 味真实手机抓拍人像（结构化标签 + 明确瑕疵指令）

ID: `sloosh-candid-phone-kitchen-portrait` · Mode: `text-to-image`

Role: designers_product_teams · Task: image_editing_restoration_localization
Output: `single_image` · Tags: object-isolation-edit, photorealism, candid, anti-plastic, portrait

Creator: @sloosh_ai · [Source and rights](../ATTRIBUTION.md)

Status: Blueprint · execution availability unverified

## Prompt / 提示词

```text
PHOTO: a candid phone picture, 4:5, taken by a friend.
PERSON: a man in his sixties with a grey beard, laughing mid-sentence, flour on one cheek.
PLACE: a small home kitchen on a rainy afternoon, dough on a worn wooden table.
LIGHT: flat grey daylight from one window on the left. No flash.
CAMERA: held slightly crooked, a little blur on his moving hand, fine grain.
AVOID: smooth skin, studio lighting, posed smile, text, logos.
```

## Notes / 说明

Field-tested by Sloosh on Dec 8 2026: labeling PHOTO / PERSON / PLACE / LIGHT / CAMERA / AVOID isolates variables and prevents plastic studio smoothing.

Sloosh 于 12 月 8 日实测发布：用分段标签隔离主体、光影与相机微小瑕疵（歪斜构图、手部微糊），有效消除 AI 棚拍塑料感。
