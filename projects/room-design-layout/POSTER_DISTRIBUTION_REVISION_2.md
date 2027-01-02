# Poster Distribution — Revision 2

**Status:** Revised preview prepared; user review pending  
**Date:** 2 January 2027

## User corrections applied
1. Wall A's door has been moved to the opposite end of the wall compared with the previous 3D preview (toward the Wall B corner in the working plan coordinates). Its exact offset remains provisional.
2. All 18 supplied original posters are distributed across all four walls.
3. Posters with stated source page dimensions were allocated first. The two posters without confirmed physical print dimensions were fitted only after all known-size posters had been positioned.
4. Walls remain white and the supplied poster artwork is unchanged.

## Poster distribution
| Wall | Poster IDs | Count |
|---|---|---:|
| A | DR-P03, DR-P10, DR-P15, DR-P18, DR-P01* | 5 |
| B | DR-P04, DR-P11, DR-P16, DR-P09 | 4 |
| C | DR-P05, DR-P12, DR-P17, DR-P02* | 4 |
| D | DR-P06, DR-P07, DR-P13, DR-P08, DR-P14 | 5 |
| **Total** | **DR-P01–DR-P18** | **18** |

The topics are deliberately mixed across all four walls; no wall is used as a single large poster bank for one subject.

* DR-P01 (Rotorcraft / Fixed Wing / Hybrid) and DR-P02 (Quadcopter Drone Anatomy) have no confirmed physical print dimensions. Their artwork is shown proportionally in fit-only display boxes to use available wall areas. Those display boxes are not declared print sizes and must not be used to order prints.

## Known-size poster allocation first
The first 16 entries in `Poster_Wall_Placement.csv` are the posters with stated source page dimensions:
- DR-P03–DR-P08: 11.70 × 16.50 in portrait A3 source pages.
- DR-P09: 41.67 × 19.79 in landscape PDF page.
- DR-P10–DR-P14: 12 × 16 in PDF pages.
- DR-P15–DR-P17: 16.54 × 11.69 in landscape A3 PDF pages.
- DR-P18: 23.39 × 33.11 in portrait A1 PDF page.

The source page sizes are used at 100% scale in the model. Actual print-shop scaling should be set/checked before production.

## Revision 2 deliverables
- `Drone_Room_White_Walls_Distributed_Posters_v2.glb`
- `Drone_Room_White_Walls_Distributed_Posters_v2_Kit.zip`
- `Drone_Room_Distributed_Poster_Wall_Elevations.png`
- `Drone_Room_Distributed_Posters_Review_Board.png`
- `Drone_Room_Distributed_Poster_Plan_v2.png`
- `Drone_Room_Distributed_Poster_Placement_v2.csv`

The GLB contains 18 embedded original poster image textures. The package ZIP includes the GLB, all 18 poster images, 4 wall elevation previews, review board, plan, placement CSV and software instructions.

## Model validation
- GLB successfully reloaded with trimesh.
- 156 geometry objects.
- 18 poster texture surfaces found.
- ZIP integrity test passed (51 files).
- Working room envelope remains 29 × 26.75 × 10.5 ft; verify 26.75 ft onsite.
- All wall positions/heights are proposals and require site review before installation.
