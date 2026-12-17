HERO IMAGE JOB v1 – ORAVELLE hero listings on Amazon.in (run unattended, do this BEFORE the gallery job)

These 10 products are our best sellers. Each live listing has only ONE small image today, so they need a full image set first. Work through the whole job without asking me anything.

REPOSITORY
- GitHub repo: abhaysingh2665-arch/jmdimages, branch main.
- Job list: JOBS/hero_v1.json (10 items). Each entry has: sku (= folder name), product, size, truth (the reference photo in that folder), make (files to create).
- Progress file: JOBS/hero_progress.json with lists "done" and "failed".
- Output file name: <sku>/<sku>_<make>.jpg (example: ORV-GEO3-BLK/ORV-GEO3-BLK_1_main_v1.jpg).
- Do NOT make any dimensions image.

HOW TO RUN (resume-safe)
1. Read JOBS/hero_progress.json. Skip every sku in "done". Skip any file that already exists.
2. Do one SKU at a time, in list order. After each SKU: pull latest main, add the new images, append the sku to "done", push with commit message "Hero v1 <sku>". Then go straight to the next SKU.
3. If a push fails: pull/rebase and retry up to 5 times; if it still fails add the sku to "failed" with a one-line reason and move on.
4. When all 10 are done or failed, go straight back to the gallery job (JOBS/GALLERY_PROMPT.md, resume from JOBS/gallery_progress.json; the list has been re-ordered so the most urgent SKUs come first) and keep going.

THE TRUTH RULE (most important)
The product must be EXACTLY the real product: same shape, same number of shades/lights, same colours and finish, same proportions. The reference photo <sku>_ref_live.jpg is the truth; the "product" and "size" text explain it. The reference is small (500 px) – recreate it sharp and high-resolution, but never redesign or "improve" the product. Compare every image with the reference before saving; if count, colour or shape differs, regenerate.

IMAGES PER SKU (JPEG, sharp, photographic, no text, no logos, no watermarks, no people)
- 1_main_v1 – 2000 x 2000, PURE WHITE background (255,255,255), the complete product including ceiling plate and cord, light ON with a soft warm glow, product fills about 85% of the frame, nothing cropped, no props.
- 2_room_v1 – 2048 x 2048, the product installed and ON in a premium modern Indian home (pendants over a dining table or kitchen island; cluster pendants in a living room, stairwell or foyer; wall lights beside a bed or on a feature wall). Product in focus, 25–40% of frame, warm evening light, realistic scale.
- 3_detail_v1 – 2000 x 2000, white background, close 3/4 view of the most beautiful part (glass, metal finish, pattern), light ON.
- 5_ambience_v1 – 2048 x 2048, a different room from 2_room, at night, product as the main light source showing its glow and light pattern.
Only where "make" lists them (A+ content images, no text):
- aplus_header_v1 – 970 x 600, wide room scene with the product on the right third and calm empty wall on the left.
- aplus_room2_v1 – 970 x 300, wide banner room scene, product centred.
- aplus_detail1_v1 and aplus_detail2_v1 – 300 x 300 each, two different close-ups of materials/finish.

RULES
- Never delete or change an existing file. Only create the files in "make".
- Never ask me questions. Reply only at the very end with counts done / failed.
