# Handoff — Wall A Door Correction and Poster Distribution Revision 2

**Date:** 2 January 2027  
**Project branch:** `project/room-design-layout`

## User corrections
- Wall A door is on the other side of the wall. The previous model showed it at one end; the door is now moved to the opposite end, toward the Wall B corner in working plan coordinates.
- Posters should be spread across the room walls rather than grouped together or concentrated on one wall.
- Posters with stated dimensions should be placed first; unknown-dimension posters fitted afterward.

## Work completed
- Updated the 4 ft Wall A door opening position in the GLB source model.
- Moved Wall A windows into separate open spans to avoid overlap with the revised door; the second window width and exact offsets remain provisional.
- Kept all walls white and original poster artwork unchanged.
- Reallocated all 18 posters across four walls: 5 / 4 / 4 / 5.
- Added all 16 posters with stated source PDF page sizes first. DR-P01 and DR-P02 were added last, in aspect-ratio-preserving fit-only boxes because no physical print dimensions are known.
- Created actual-artwork wall elevations and a review board.
- Exported GLB and complete kit ZIP.
- Verified GLB via trimesh: 156 geometry objects, all 18 original poster texture surfaces present.
- Verified ZIP: 51 files, integrity test passed.

## Deliverables
- `Drone_Room_White_Walls_Distributed_Posters_v2.glb`
- `Drone_Room_White_Walls_Distributed_Posters_v2_Kit.zip`
- `Drone_Room_Distributed_Poster_Wall_Elevations.png`
- `Drone_Room_Distributed_Posters_Review_Board.png`
- `Drone_Room_Distributed_Poster_Plan_v2.png`
- `Drone_Room_Distributed_Poster_Placement_v2.csv`

Delivered as conversation download artifacts; binaries are not stored in GitHub.

## Remaining limitations
- Door exact offset and height are not surveyed.
- 26.75 ft short dimension needs onsite verification.
- Window sizes/offsets, recess/pillar depths, beams/soffits and ceiling fixtures still have assumed dimensions.
- The unknown poster fit boxes are not physical print dimensions.
- Proposed poster wall positions need user review and site clearance checks.

## Next step
Have the user review the four-wall poster elevation board. Make any placement changes in previews first, then export the updated GLB only after approval.
