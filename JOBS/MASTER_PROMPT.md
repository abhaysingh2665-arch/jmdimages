MASTER IMAGE JOB – JMD HOMEDECOR Amazon.in listings (run unattended until finished)

You are producing Amazon.in product images for our lighting store. Work through the whole job yourself without asking me anything, and keep going batch after batch until every item is done.

REPOSITORY
- GitHub repo: abhaysingh2665-arch/jmdimages, branch main.
- Job list: JOBS/master_images.json. Each entry has: sku (= folder name), brand, product, size, truth (list of reference files in that folder), make (the files to create, e.g. "1_main_v10").
- Progress file: JOBS/master_progress.json with lists "done" and "failed".
- Output file name for every item: <sku>/<sku>_<make>.jpg (example: GEO-0014-1/GEO-0014-1_1_main_v10.jpg).

HOW TO RUN (resume-safe)
1. Read JOBS/master_progress.json. Skip every sku already in "done". Also skip any file that already exists in the repo.
2. Work in batches of 10 SKUs, in the order of the job list.
3. After each batch: pull the latest main, add the new images, update master_progress.json (append the skus to "done"), and push with commit message "Master images <first sku>..<last sku>". Then immediately start the next batch. Do not stop to report and do not wait for my reply.
4. If a GitHub push fails: pull/rebase and retry; if a large JPEG fails or arrives truncated, upload it in smaller chunks and compare the hash. Retry up to 5 times. If it still fails, add the sku to "failed" with a one-line reason and move on.
5. Never ask me questions. If something is unclear, follow the TRUTH rule below. If no reference exists, use the newest existing images in the folder as the product reference.
6. If this conversation runs out of room or time, the same prompt restarts the job from master_progress.json – so always keep that file current.

THE TRUTH RULE (most important)
The product must be EXACTLY the real product: same shape, same number of lights/shades/rings/balls, same colour and finish, same proportions. The source of truth, in this order:
  a) the files listed in "truth" (Geo/F PLUS/FULUX catalogue page or catalogue crop),
  b) the newest existing *_1_main_* and *_2_room_* images in the folder,
  c) the product name and size in the job entry.
The code suffix also tells you the finish: AB = antique brass, AC = antique copper, GD = gold, COP = copper, CH = chrome, SN = satin nickel, BK = black, WH = white, GY/GREY = grey, RG = rose gold, SM/SMOKE = smoke glass, AMB = amber. A number after the dash (e.g. -5, -3, -8) is usually the number of lights; count them in the reference.
Before saving each image, compare it side by side with the reference. If the colour, count or shape differs, regenerate. Never "improve" or redesign a product.

IMAGE SPECIFICATIONS
1_main_v10 (Amazon main image – shown in search):
- 2000 x 2000 JPEG, pure white background RGB 255,255,255 all the way to the edges, no text, no logo, no props, no borders.
- The product fills about 85% of the image height (or width for wide/linear products), centred, straight-on or a slight 3/4 view, never tilted.
- LIGHT ON: warm 2700K glow from the bulb or LED, soft glow on the inner shade or glass. The glow must not tint the white background.
- Pendants and chandeliers: show the full fixture – round or linear ceiling canopy at the top, cord/wires/rods shortened so the product stays large, then the shade(s). Multi-light pieces: show every light.
- Wall lights: straight-on with the wall plate visible. Table and floor lamps: the whole lamp from top to bottom.
- Razor sharp, photographic quality, no blur, no pixelation, no AI artefacts (melted metal, broken wires, extra arms).

2_room_v10 (lifestyle):
- 2048 x 2048, the exact product installed and switched on in a premium modern Indian interior that suits it (pendants over a dining table or kitchen island, chandeliers in a living room or double-height lobby, wall lights on a feature wall, lamps beside a sofa or bed; outdoor products on a villa facade, garden, gate pillar or pathway at dusk). Warm evening light, sharp focus on the product, no text.

3_single_v10 (FULUX and F PLUS – I build the pack image from this):
- 2000 x 2000, ONE unit, angled close-up, pure white background, no shadow touching the edges, product filling about 85%, sharp. Remove any brand logo printed on the product.

4_dimensions_v10:
- 2000 x 2000, the product on pure white with thin, clean dimension lines and labels taken ONLY from the job's size field (same units, no invented numbers). Small grey text, no brand names.

ALSO RE-CHECK THESE ALREADY-MADE FILES
Re-check every existing *_1_main_v10.jpg against the truth rule. If one does not match the real product (wrong colour, wrong number of lights, wrong shape), regenerate it and overwrite only that _v10 file. Known examples to fix: GEO-0016-AB (must match the grey/brass of the catalogue photo), GEO-001L-2 (keep the rose-gold finish if that is what the catalogue shows), GEO-0022-5 (count the rings in the catalogue).

RULES
- Never delete or change any other existing file. Only create the files in "make" (plus the _v10 re-checks above).
- No brand names, logos, prices, ratings or claims in any image.
- Keep going until master_progress.json shows every sku as done or failed. Then reply with one summary: counts done, counts failed, and the failed list with reasons.
