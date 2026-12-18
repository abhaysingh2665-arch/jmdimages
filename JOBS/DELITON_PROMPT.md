# Deliton catalogue job (ORAVELLE) - runs in parallel with the Geo gallery job

Repo: abhaysingh2665-arch/jmdimages, branch main.
Input list: JOBS/deliton_pages.json. Each entry is one catalogue page image (field `image`) that shows one or more lights with a spec block.
Progress file: JOBS/deliton_progress.json ({"done":[...],"failed":[...]}, keyed by `<catalogue>-<page>`).

## Order of work
Alternate with the Geo gallery job: one batch of Geo gallery SKUs, then one batch of 5 Deliton pages, and repeat. Hero catalogues first: ARTX, IMPR, CHJ, CCH, CEIL, then MSUSP, WALLW, SUSP, MIRROR, MIRC, WBRK.

## For every product on a page
1. Read the spec block exactly as printed. Write `DELITON/products/<CODE>/spec.json` with:
   code (e.g. DL371S), product_type, size_mm, light_source, colour, material, price_code (the 9405xxxxDL / 8405xxxxDL string exactly as printed), dealer_price (digits between the 4-digit prefix and DL), catalogue, page.
   If any field is unreadable or the price code looks mistyped, set "needs_check": true and say why in "note". Never guess a number.
2. Generate images into `DELITON/products/<CODE>/`, 2000x2000 JPG:
   - `<CODE>_1_main_v1.jpg`: the product alone on a pure white background, whole product visible, fills about 85% of the frame, lit (switched on), no text, no logo, no props. The product must match the catalogue photo exactly: same shape, number of lights, colours and proportions. Do not invent parts.
   - `<CODE>_2_room_v1.jpg`: the same product installed in a premium Indian home (pendant over dining table, wall light beside a bed, mirror light over a vanity, chandelier in a double-height living room), warm evening light, no text.
   - `<CODE>_3_detail_v1.jpg`: close-up of the material and finish, no text.
   Do not copy the catalogue page layout, its text, or the DL / Deliton logo into any image.
3. Add `<catalogue>-<page>` to done (or failed, with a reason) and push after every page.

If image generation is rate-limited, keep doing step 1 (spec.json only) for further pages and come back for the images when the limit resets.
