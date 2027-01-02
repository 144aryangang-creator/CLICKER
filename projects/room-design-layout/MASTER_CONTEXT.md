# Room Design and Layout — Master Context

**Last updated:** 2 January 2027  
**Status:** ACTIVE — final-reference GLB concept generated; site verification pending

## Objective
Convert the selected room into a Drone Room and create a PowerPoint plus an accurate, viewable 3D design. The user supplied room dimensions, original room photos, 18 poster designs/pages, direct photos of Walls A–D and a hand-drawn plan. The latest image `design(1).webp` was explicitly designated by the user as the final room plan reference.

## Specialist roles
- **Master Architect:** spatial feasibility, room planning, circulation, safety and architectural coordination.
- **Layout Designer:** measured floor plan, wall elevations, furniture/equipment zoning and exact poster placement.
- **Analyst:** requirements capture, measurement checks, poster inventory, constraint tracking and accuracy validation.
- **Creator:** visual concepts, 3D presentation views and PowerPoint narrative.

These are project working roles, not claims of professional registration or certification.

## Controlling plan and orientation
The latest user-designated plan `design(1).webp` controls wall labels and relative feature arrangement. Read it rotated 90° counter-clockwise:
- Wall C: top / long side.
- Wall A: bottom / long side.
- Wall D: left / short side.
- Wall B: right / short side.

Drawing orientation is not compass north.

## Working dimensions
- Long sides A/C: 29 ft.
- Short sides B/D: **26.75 ft**, read from the final plan as 12.5 ft + 1.75 ft pillar + 12.5 ft.
- Height: 10.5 ft (user-provided).

The earlier 25.5 ft width is superseded for the working plan by the final designated sketch. The 26.75 ft short side must be tape-verified on site before an as-built model. Working rectangular area: **775.75 sq ft**; perimeter: **111.5 ft**; approximate volume: **8,145.375 cu ft**.

## Final-plan arrangement
- **Wall A:** from Wall D corner: one 4 ft doorway, a 5.70 ft wide window, a second window of unspecified width, and a pillar near the A/B corner.
- **Wall B:** 12.5 ft segment + 1.75 ft central pillar + 12.5 ft segment. The photo shows two recessed bays, upper soffit and low outlet clusters.
- **Wall C:** two windows. Photo shows upper soffit, right-side projection/return, ceiling fans/lights and low outlets.
- **Wall D:** no separate opening marked on the final plan. Door visible at the far left of its photo is treated as the Wall A doorway at/near the A/D corner unless site review confirms otherwise.

## Latest GLB concept generated
File: `Drone_Room_Final_Reference.glb`  
Package: `Drone_Room_Final_Reference_3D_Kit.zip`

The model uses glTF metres and a working envelope of 29 ft × 26.75 ft × 10.5 ft. It is an open-top model and includes:
- Four wall faces with the final-plan opening arrangement.
- Wall A 4 ft doorway with illustrative double leaves; two windows (the 5.70 ft first window and a provisional second-window width).
- Two Wall C windows.
- Wall B two recessed bays and the 1.75 ft central pillar between 12.5 ft segments.
- Wall A/B corner pillar and Wall D wall-plane return.
- Upper wall soffits, two overhead projections, provisional fans and LED panels.
- Grey tiled floor and baseboards.
- All 18 supplied poster artworks embedded as textures, with proposed groupings on Walls A–D.
- Existing movable furniture and temporary renovation materials excluded.

The model file was reloaded through trimesh after export. It contains 160 geometry nodes, including 22 textured surfaces (18 poster artworks plus four wall heading plaques). The GLB package ZIP integrity check passed.

## Important assumptions / limitations
The model is a concept, not a measured as-built model:
- 26.75 ft short-side dimension is read from the final sketch and requires tape verification; earlier 25.5 ft value is superseded for the working interpretation.
- Exact door offset/height/swing and second Wall A window width are assumed.
- Wall C window widths/offsets and all window sill/head heights are assumed.
- Wall B recess depth, pillar depth, beam sections and all wall-return/soffit depths are assumed.
- Ceiling fan count/positions and rectangular light locations are approximate visual placements.
- The Wall D photo doorway is not modelled as a separate doorway; the final plan shows one 4 ft doorway on Wall A.
- Fixed screens/electrical points are not fully modelled because their keep/remove decisions and exact positions remain unconfirmed.
- Poster wall groups and exact mounting positions are proposed, not approved installation coordinates.
- DR-P01 display size assumes 72 × 36 in from filename; DR-P02 is provisionally 24 × 18 in. Other poster sizes use source PDF page dimensions.
- Ceiling plane is omitted for visibility, but beams and some ceiling fixtures are represented.

## Poster and PowerPoint records
18 poster pages are catalogued across nine original files. A 13-slide PowerPoint concept has been delivered previously; exact poster positions should be corrected after the wall dimensions are verified.

## Next action
Have the user inspect the GLB in Blender or the included browser viewer, collect correction requests, then tape-verify the 26.75 ft short wall and measure openings, recesses, pillars, beams and ceiling clear heights before finalizing the model.
