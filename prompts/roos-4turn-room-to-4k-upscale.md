# 3-Turn Interior Staging Sequence + Final 4K Upscale Discipline

低成本多轮家装搭建（1K 连续加软装后终版升 4K）

ID: `roos-4turn-room-to-4k-upscale` · Mode: `upsample`

Role: designers_product_teams · Task: image_editing_restoration_localization
Output: `single_image` · Tags: upsample-perception, multi-turn, upsample, interior, cost-control

Creator: @roosnewsletter · [Source and rights](../ATTRIBUTION.md)

Status: Blueprint · execution availability unverified

## Prompt / 提示词

```text
[Workflow Master -> Upsample 4K] Step 1 (1K text-to-image): An empty modern living room, white walls, oak floor, large window on the left, eye-level camera. Step 2 (1K edit): Add a green velvet sofa against the back wall. Keep the room, window, floor and camera angle unchanged. Step 3 (1K edit): Add a brass floor lamp to the right of the sofa, switched on, warm light. Keep the sofa, room and camera angle unchanged. Step 4 (upsample to 4K): Submit the approved master URL in image_urls with resolution='4K' and zero prompt overrides.
```

## Notes / 说明

Roo's Newsletter workflow: draft room + green velvet sofa + brass lamp across 1K turns (~$0.0336/turn Google), then send the approved 2K/master image to upsample (no text prompt parameter on fal upsample).

先在 1K 分辨率用「单轮只加一物+Keep Clause」低成本搭好硬装、绿丝绒沙发与黄铜落地灯，最后把定稿图送入 upsample 端点升 4K（注意 fal upsample 不接收文本 prompt）。
