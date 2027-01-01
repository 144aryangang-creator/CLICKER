# Room Design and Layout

**Status:** ACTIVE — Drone Room concept model created; site validation pending  
**Working branch:** `project/room-design-layout`

## Purpose
Plan and present an accurate conversion of the selected room into a Drone Room, based on verified room measurements, existing site conditions and the user's intended poster placement.

## Project specialist roles
- **Master Architect** — spatial feasibility, room planning, circulation, safety and architectural coordination.
- **Layout Designer** — measured floor plan, wall elevations, furniture/equipment zoning and precise poster placement.
- **Analyst** — requirements capture, measurement checks, poster inventory, constraint tracking and accuracy validation.
- **Creator** — visual concepts, 3D presentation views and final PowerPoint narrative.

## Intended deliverables
1. Existing-room measured plan and verified wall elevations.
2. Drone Room layout proposal and functional zoning.
3. Poster placement schedule preserving the selected artwork, dimensions, sequence and positions.
4. 3D room design views and an editable 3D model.
5. PowerPoint presentation covering the brief, measured room, floor plan, wall elevations, poster layout, 3D views, materials/lighting and open decisions.

## Confirmed room dimensions
User-provided: length **29 ft**, width **25.5 ft** (25 ft 6 in), height **10.5 ft** (10 ft 6 in). Calculated rectangular-footprint reference: **739.5 sq ft** floor area.

## Poster artwork received
**18 distinct poster designs/pages** are catalogued across nine source files. See [Poster Inventory](POSTER_INVENTORY.md).

## Draft 3D concept created
A GLB 3D room concept has been built with all 18 supplied poster pages placed on four topic-grouped walls. The wall groupings and two raster-only poster display sizes are provisional. The model intentionally omits the ceiling for inspection and does not yet map the room's doors, windows, screens, beams or soffits because their exact positions have not been surveyed.

See:
- [Proposed 3D Layout and Poster Placements](PROPOSED_3D_LAYOUT.md)
- [Design Brief](DESIGN_BRIEF.md)
- [Poster Inventory](POSTER_INVENTORY.md)
- [Original Source Register](sources/original/SOURCE_REGISTER.md)

The downloadable GLB, browser viewer, wall elevations and opening instructions have been supplied in the current project conversation. The 20 MB GLB binary is not stored in GitHub; the model specification is recorded in the layout document.

## Accuracy rules
- Do not estimate/invent wall measurements, poster sizes, wall assignments, poster order or hanging positions.
- Preserve supplied poster artwork. Do not crop, recolour, rewrite or substitute without approval.
- Distinguish measured facts, source page dimensions, image pixel dimensions and provisional proposals.
- Validate every wall elevation against openings and fixed features before final installation.
- Battery poster DR-P12 includes disposal instructions that require authoritative safety review; do not present them as endorsed guidance without that review.

## Current next step
Review the proposed wall groupings and confirm the physical wall mapping. Then measure door/window/screen/beam offsets so the 3D concept can be revised to match the actual room.


---

## 1. Model dimensions
- Room length: 29 ft
- Room width: 25.5 ft
- Room height: 10.5 ft
- glTF model units: metres
- Floor area reference: 739.5 sq ft

## 2. Proposed wall naming and content groups
The direction labels below are assigned for model navigation only. They are not confirmed compass directions for the real room.

| Wall label | Model label | Length | Proposed poster group |
|---|---|---:|---|
| A | North | 29 ft | Drone configurations, Quadcopter Anatomy, Beyond Gravity / Sky Journey |
| B | East | 25.5 ft | Six A3 aircraft/drone posters: Jet Engine, RC Jet, Quadcopter, Build and Fly Adventures, FPV Drone, LCA Tejas |
| C | South | 29 ft | Five LiPo / Li-ion battery posters |
| D | West | 25.5 ft | Four Forces of Flight, Parts of an Aeroplane, How a Wing Creates Lift, Roll / Pitch / Yaw |

## 3. Dimensioned poster schedule
Measurement convention: stand inside the room facing the named wall. The “centre from left” value is measured along the wall from its visible left corner. Centre height is measured upward from finished floor level.

| Wall | Poster ID | Poster | Display W × H (ft) | Centre from left (ft) | Centre height (ft) |
|---|---|---|---:|---:|---:|
| A | DR-P01 | Rotorcraft / Fixed Wing / Hybrid Configuration | 6.000 × 3.000 | 11.014 | 6.300 |
| A | DR-P02 | Quadcopter Drone Anatomy | 2.000 × 1.500 | 15.764 | 6.300 |
| A | DR-P09 | Beyond Gravity / Design Build Fly | 3.473 × 1.649 | 19.250 | 6.300 |
| B | DR-P03 | Jet Engine | 0.975 × 1.375 | 11.295 | 7.178 |
| B | DR-P04 | RC Jet | 0.975 × 1.375 | 12.750 | 7.178 |
| B | DR-P05 | Quadcopter | 0.975 × 1.375 | 14.205 | 7.178 |
| B | DR-P06 | Build and Fly Adventures | 0.975 × 1.375 | 11.295 | 5.323 |
| B | DR-P07 | FPV Drone | 0.975 × 1.375 | 12.750 | 5.323 |
| B | DR-P08 | Fighter Jet / LCA Tejas | 0.975 × 1.375 | 14.205 | 5.323 |
| C | DR-P10 | LiPo / Li-ion Battery Voltage | 1.000 × 1.333 | 11.260 | 6.250 |
| C | DR-P11 | 4S Battery Voltage Calculation | 1.000 × 1.333 | 12.880 | 6.250 |
| C | DR-P12 | Battery Information and Handling | 1.000 × 1.333 | 14.500 | 6.250 |
| C | DR-P13 | Li-ion vs LiPo Comparison | 1.000 × 1.333 | 16.120 | 6.250 |
| C | DR-P14 | Li-ion vs LiPo Pros and Cons | 1.000 × 1.333 | 17.740 | 6.250 |
| D | DR-P18 | Four Forces of Flight | 1.949 × 2.759 | 11.786 | 6.150 |
| D | DR-P15 | Parts of an Aeroplane | 1.378 × 0.974 | 14.000 | 7.404 |
| D | DR-P16 | How a Wing Creates Lift | 1.378 × 0.974 | 14.000 | 6.150 |
| D | DR-P17 | Roll / Pitch / Yaw | 1.378 × 0.974 | 14.000 | 4.896 |

## 4. Provisional size assumptions
- **DR-P01:** shown at 6 ft × 3 ft, interpreting the filename “36x72” as inches, with 72 in width and 36 in height. Confirm units/orientation before printing.
- **DR-P02:** shown at 24 × 18 in to preserve its 4:3 image ratio. The actual print size has not been provided.
- All other displayed sizes follow the page canvas dimensions of the supplied PDF files. Print-shop scaling can change the actual physical output.

## 5. Model construction notes
- The room shell is modelled using the supplied 29 ft × 25.5 ft × 10.5 ft dimensions.
- The ceiling is omitted so the viewer can inspect the interior and all four wall elevations.
- Wall surfaces are uninterrupted in this draft because door, window, display screen, beam, soffit and other fixed-feature coordinates have not yet been mapped to specific walls.
- No additional furniture or drone equipment was fixed in place because the user has not specified which items must remain or be added.
- Posters retain their source artwork and aspect ratios. The GLB includes embedded poster textures.
- The browser viewer is a convenience. Blender can open the GLB locally and offline.

## 6. Required validation before installation
1. Confirm which physical walls correspond to A, B, C and D.
2. Map door/window/screen/beam positions and clearances onto dimensioned wall elevations.
3. Confirm DR-P01 and DR-P02 print sizes and confirm all PDF print scaling.
4. Review the proposed poster groupings and order with the user.
5. Review Battery poster DR-P12: it contains original disposal instructions involving concentrated salt water and burial. Do not display that as endorsed guidance until checked against authoritative battery-waste/safety instructions.
6. Update wall coordinates if required, then issue an approved installation elevation.

## 7. Delivery status
A concept delivery bundle has been generated in the current ChatGPT conversation:
- `Drone_Room_Concept.glb`
- `Drone_Room_Viewer.html`
- `README_How_to_Open.txt`
- `Poster_Wall_Placement_Schedule.csv`
- `Poster_Wall_Placement_Schedule.md`
- `Proposed_Room_Plan.png`
- `Wall_Elevations_Contact_Sheet.png`
- individual wall elevation preview PNGs

The 3D binary is delivered as a downloadable artifact in the conversation and has not been committed as a 20 MB binary to the GitHub repository. This document is the durable repository record of the model specification and provisional placements.
