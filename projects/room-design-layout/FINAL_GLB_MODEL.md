# Drone Room — White Walls / Distributed Posters GLB (Revision 2)

**Model:** `Drone_Room_White_Walls_Distributed_Posters_v2.glb`  
**Complete kit:** `Drone_Room_White_Walls_Distributed_Posters_v2_Kit.zip`  
**Status:** Preview revision delivered; user review pending.

## Changes in revision 2
- Wall A doorway moved to the opposite end of Wall A compared with the previous preview, toward the Wall B corner in the working plan.
- All walls are white.
- All 18 original poster artworks are embedded unchanged.
- All 16 posters with stated source page dimensions are allocated first.
- Only after known-size posters are placed, DR-P01 and DR-P02 are fitted into remaining clear spaces preserving their source aspect ratios. Their fit boxes are not verified physical print dimensions.
- Posters are distributed across all four walls, with mixed subjects rather than one wall per topic.

## Wall allocation
| Wall | Poster IDs | Count |
|---|---|---:|
| A | DR-P03, DR-P10, DR-P15, DR-P18, DR-P01* | 5 |
| B | DR-P04, DR-P11, DR-P16, DR-P09 | 4 |
| C | DR-P05, DR-P12, DR-P17, DR-P02* | 4 |
| D | DR-P06, DR-P07, DR-P13, DR-P08, DR-P14 | 5 |

*Physical dimensions for DR-P01 and DR-P02 are unknown. Display boxes are fit-only visual placements; do not order prints from these dimensions.*

## Known source page dimensions used
- DR-P03–P08: 11.70 × 16.50 in portrait.
- DR-P09: 41.67 × 19.79 in landscape.
- DR-P10–P14: 12 × 16 in portrait.
- DR-P15–P17: 16.54 × 11.69 in landscape.
- DR-P18: 23.39 × 33.11 in portrait.

These are source PDF page dimensions. Confirm print shop scaling is 100% if exact page dimensions are intended.

## Files delivered
- `Drone_Room_White_Walls_Distributed_Posters_v2.glb`
- `Drone_Room_White_Walls_Distributed_Posters_v2_Kit.zip`
- `Drone_Room_Distributed_Poster_Wall_Elevations.png`
- `Drone_Room_Distributed_Posters_Review_Board.png`
- `Drone_Room_Distributed_Poster_Plan_v2.png`
- `Drone_Room_Distributed_Poster_Placement_v2.csv`

## Validation
- GLB reloaded via trimesh.
- 156 geometry objects.
- 18 poster texture surfaces found.
- ZIP contains 51 files and passes integrity validation.
- Working envelope: 29 × 26.75 × 10.5 ft; verify 26.75 ft onsite.

## Open in Blender
1. Install Blender from https://www.blender.org/download/.
2. Open Blender.
3. File → Import → glTF 2.0 (.glb/.gltf).
4. Select `Drone_Room_White_Walls_Distributed_Posters_v2.glb`.
5. Press Home to frame the room.
6. Middle mouse rotates; scroll zooms; Shift+middle mouse pans.

## Browser viewer
Extract the ZIP, open a terminal in that folder and run `python -m http.server 8000`. Open `http://localhost:8000/Drone_Room_Viewer.html` in Chrome/Edge. The viewer loads a component from a CDN, so internet is required; Blender opens the GLB offline.

## Model limitations
This is a visual concept, not an as-built or construction drawing. The 26.75 ft short side, exact door/window offsets and heights, Wall B recess/pillar depths, beam/soffit sizes, wall returns, ceiling fixture coordinates and poster mounting heights require site verification.
