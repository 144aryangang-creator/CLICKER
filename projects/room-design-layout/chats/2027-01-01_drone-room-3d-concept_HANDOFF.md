# Handoff — Drone Room 3D Concept Created

**Date:** 1 January 2027  
**Project branch:** `project/room-design-layout`

## Purpose
Create a viewable 3D room model with all supplied posters placed on four walls and provide software/run instructions.

## Context and sources
- Current room dimensions supplied by user: 29 ft × 25.5 ft × 10.5 ft.
- Five room photographs from `dronroom.zip`.
- Eighteen poster designs/pages across nine supplied files; see `POSTER_INVENTORY.md`.
- Existing project README, MASTER_CONTEXT, DESIGN_BRIEF and source register.

## Work completed
- Generated `Drone_Room_Concept.glb` with all 18 poster artwork textures embedded.
- Generated `Drone_Room_Viewer.html` for interactive browser viewing.
- Generated `README_How_to_Open.txt` with local browser and Blender instructions.
- Generated `Poster_Wall_Placement_Schedule.csv` and `.md`.
- Generated `Proposed_Room_Plan.png`, `Wall_Elevations_Contact_Sheet.png`, individual wall elevation renders and an isometric room preview.
- Assembled `Drone_Room_3D_Kit.zip` and verified ZIP integrity.
- Imported the GLB through a local 3D renderer and rendered all four wall elevations to check poster face orientation and visibility.

## Proposed poster grouping
- Wall A (North, 29 ft): DR-P01, DR-P02, DR-P09.
- Wall B (East, 25.5 ft): DR-P03 to DR-P08, in 3 columns × 2 rows.
- Wall C (South, 29 ft): DR-P10 to DR-P14, in one row.
- Wall D (West, 25.5 ft): DR-P18 plus DR-P15 to DR-P17.

This grouping is an AI-proposed layout because the user requested placement but did not supply a wall-wise arrangement. It is not yet approved.

## Provisional size assumptions
- DR-P01: modelled at 72 × 36 in based on interpreting “36x72” as inches; confirm units and orientation.
- DR-P02: modelled at 24 × 18 in to preserve 4:3 aspect ratio; physical size not supplied.
- Other posters use PDF page canvas dimensions; final print scaling must be confirmed.

## Model limitations
- Open-top model; ceiling omitted for visibility.
- Walls are unbroken because door/window/display/screen/beam/soffit coordinates have not been measured and mapped.
- No furniture/equipment layout fixed yet.
- Battery poster DR-P12 contains disposal guidance requiring authoritative review before endorsement.
- Model is a concept and not suitable as an installation drawing until measured wall elevations are verified.

## Software and run instructions
- Recommended offline application: Blender. Import `Drone_Room_Concept.glb` via File → Import → glTF 2.0 (.glb/.gltf).
- Companion browser viewer: extract ZIP, run `python -m http.server 8000` in the extracted folder, then open `http://localhost:8000/Drone_Room_Viewer.html` in Chrome/Edge. The HTML viewer loads model-viewer from a CDN and therefore needs internet; the GLB opens in Blender offline.

## Delivery storage
The 3D binary and viewer bundle were delivered as downloadable files in the current conversation. The 20 MB GLB was not committed to GitHub; the specification and poster coordinates are preserved in this branch's documentation.

## Next steps
1. User reviews the four-wall grouping.
2. Identify actual physical walls and map room openings/fixed features.
3. Confirm DR-P01 and DR-P02 print sizes and all print scaling.
4. Revise 3D layout and poster elevations after site measurements.
5. Create the requested PowerPoint from the approved design.
