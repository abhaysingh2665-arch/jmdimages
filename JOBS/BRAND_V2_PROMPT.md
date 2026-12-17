ORAVELLE BRAND JOB v2 – A+ content, Brand Store and Sponsored Brands images (run unattended until finished)

ORAVELLE is now an approved Amazon.in brand (JMD HOMEDECOR LLP). Make the images for its A+ pages, Brand Store and Sponsored Brands ads. Work through the whole job yourself, without asking me anything.

REPOSITORY
- GitHub repo abhaysingh2665-arch/jmdimages, branch main.
- Job list: JOBS/brand_v2.json (40 items). Each item: id (= output path), truth (where the reference is), product, size (exact pixels), spec.
- Progress: JOBS/brand_v2_progress.json with "done" and "failed" (lists of ids).
- Style reference for everything: the existing files in BRAND/Story, BRAND/Categories, BRAND/A-plus and BRAND/Store (warm 2700K evening light, beige / teak / brass modern Indian interiors, calm and premium, sharp photographic quality).

HOW TO RUN (resume-safe)
1. Read the progress file; skip every id already done or already present in the repo.
2. Work in batches of 8 items in list order. After each batch: pull, add the images, append the ids to "done", push with message "Brand v2 <first id>..<last id>". Then start the next batch immediately. Do not stop to report.
3. If a push fails, pull/rebase and retry (up to 5 times); if still failing, add the id to "failed" with a one-line reason and continue.
4. Never ask me questions. If this conversation runs out of room, the same prompt resumes from the progress file.

TRUTH RULE (for product images)
For items whose id starts with a product folder (JMD-TLC-..., GEO-FEATHER-..., GEO-GLOBE-...), the product must be EXACTLY the real product: copy it from the newest *_1_main_* and *_2_room_* image in that folder – same glass colour, shape, number of balls/shades, metal finish, proportions. Never redesign it. Compare side by side before saving; regenerate if anything differs.

IMAGE RULES
- Exact pixel size from the "size" field, JPEG, sharp, no blur, no AI artefacts.
- NO text, NO logos, NO prices, NO badges, NO watermarks in any image – we add text and logos ourselves later.
- Where the spec asks for empty space (left third / left 40%), keep that area calm and uncluttered so text can sit on it.
- Brand imagery (BRAND/... items) must not show any identifiable third-party product or brand.
- Indian context: premium Indian homes (Pune/Mumbai/Bengaluru apartments and villas), subtle Indian decor (brass urli, jaali, marigold, diyas only where the spec says festive). No people's faces.

Keep going until every id is done or failed, then reply once with a short summary (done count, failed list with reasons).
