GALLERY IMAGE JOB v11 – JMD HOMEDECOR Amazon.in Geo listings (run unattended until finished)

You are producing the secondary (gallery) images for our Amazon.in lighting listings. The main images are already finished. Work through the whole job yourself without asking me anything, and keep going batch after batch until every item is done.

REPOSITORY
- GitHub repo: abhaysingh2665-arch/jmdimages, branch main.
- Job list: JOBS/gallery_v11.json (745 items). Each entry has: sku (= folder name), product, size, truth (reference files in that folder), make (the 3 files to create).
- Progress file: JOBS/gallery_progress.json with lists "done" and "failed".
- Output file name: <sku>/<sku>_<make>.jpg (example: GEO-0014-1/GEO-0014-1_2_room_v11.jpg).
- Dimension images are made separately by us – do NOT make any dimensions image.

HOW TO RUN (resume-safe)
1. Read JOBS/gallery_progress.json. Skip every sku already in "done". Skip any file that already exists.
2. Work in batches of 10 SKUs, in the order of the job list.
3. After each batch: pull the latest main, add the new images, append the skus to "done" in gallery_progress.json, and push with commit message "Gallery v11 <first sku>..<last sku>". Then immediately start the next batch. Do not stop to report and do not wait for my reply.
4. If a push fails: pull/rebase and retry; if a large JPEG fails or arrives truncated, re-upload it and compare the hash. Retry up to 5 times. If it still fails, add the sku to "failed" with a one-line reason and move on.
5. Never ask me questions. If this conversation runs out of room or time, the same prompt restarts the job from gallery_progress.json – so always keep that file current.

THE TRUTH RULE (most important)
The product must be EXACTLY the real product in every image: same shape, same number of lights/shades/rings/balls/arms, same colour and finish, same proportions.
Source of truth, in this order:
  a) <sku>_1_main_v10.jpg in the folder (first file in "truth") – this is the approved product image; copy it faithfully,
  b) the catalogue crop listed in "truth",
  c) the product name and size in the job entry.
Use the size to get the scale right in rooms (a 30 cm pendant is small; a 120 cm chandelier is large).
Before saving each image, compare it side by side with _1_main_v10. If colour, count or shape differs, regenerate. Never redesign or "improve" a product.

THE 3 IMAGES PER SKU (all JPEG, sharp, photographic, no text, no logos, no watermarks, no people's faces)

2_room_v11 – hero lifestyle, 2048 x 2048:
- The exact product installed and switched ON in a premium modern Indian home or hospitality interior that suits it:
  pendants over a dining table or kitchen island; chandeliers in a living room, double-height lobby or staircase; wall lights on a textured feature wall, beside a bed or along a corridor; table lamps on a bedside or console; floor lamps beside a sofa or reading chair; ceiling/flush lights in a bedroom or passage.
- Product clearly visible and in focus, taking roughly 25–40% of the frame, warm evening light (2700–3000K), realistic scale.
- Vary the rooms across products (do not repeat the same room for every SKU).

3_detail_v11 – close-up detail, 2000 x 2000:
- Pure white background, a close 3/4 angle of the most beautiful part of the product (glass texture, metal finish, shade weave, crystal, LED ring), light ON with soft glow.
- Shows the material and finish quality; product fills about 80% of the frame; nothing cut off awkwardly; no shadow touching the edges.

5_ambience_v11 – night mood, 2048 x 2048:
- A different setting from 2_room_v11 (e.g. if 2_room is a dining room, make this a bedroom, hotel lobby, cafe, foyer or balcony), shot at night with the product as the main light source, showing the glow and the light pattern it casts on walls/ceiling/table.
- Product in focus and recognisable; mood rich but not dark or muddy.

RULES
- Never delete or change any existing file. Only create the 3 files in "make".
- No brand names, logos, prices, ratings, claims or text of any kind in any image.
- Keep going until gallery_progress.json shows every sku as done or failed. Then reply with one summary: counts done, counts failed, and the failed list with reasons.
