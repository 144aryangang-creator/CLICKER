# Drone Room — Design Brief and Input Checklist

**Status:** Draft 3D concept created; wall/site validation pending  
**Project branch:** `project/room-design-layout`

## 1. Confirmed brief
- Convert an existing room into a Drone Room.
- Prepare a PowerPoint presentation.
- Prepare a 3D room design.
- Place the supplied poster artwork on the room walls.
- Accuracy is critical.

## 2. Confirmed room dimensions
Provided by the user:
| Dimension | Value |
|---|---:|
| Length | 29 ft |
| Width | 25.5 ft (25 ft 6 in) |
| Height | 10.5 ft (10 ft 6 in) |

Reference calculations assuming a rectangular footprint: 739.5 sq ft floor area; 7,764.75 cu ft approximate volume; 109 ft perimeter. These calculations do not establish usable wall areas.

## 3. Existing-room photo source
The uploaded `dronroom.zip` contains five JPEG photographs. Visible items include doors/openings, windows with blinds, wall-mounted displays, desks/chairs, storage, ceiling fans, lights, tiled flooring and beam/soffit projections. The photos do not establish reliable measurements or map each feature to a labelled wall.

## 4. Poster artwork source
Eighteen distinct poster designs/pages have been catalogued across nine files. See [POSTER_INVENTORY.md](POSTER_INVENTORY.md) and [sources/original/SOURCE_REGISTER.md](sources/original/SOURCE_REGISTER.md).

The source PDFs provide canvas dimensions for many posters. The raster poster files DR-P01 and DR-P02 do not provide confirmed physical print sizes.

## 5. Draft 3D concept
A 3D GLB concept with all 18 poster faces placed on four topic-grouped walls has been generated. See [PROPOSED_3D_LAYOUT.md](PROPOSED_3D_LAYOUT.md) for the full schedule and modelling notes.

| Wall | Model label | Proposed content |
|---|---|---|
| A | North, 29 ft | Drone configurations, Quadcopter Anatomy, Beyond Gravity |
| B | East, 25.5 ft | Six aircraft/drone posters from A3 Size Print.pdf |
| C | South, 29 ft | Five LiPo / Li-ion posters |
| D | West, 25.5 ft | Four Forces of Flight and three aerodynamics posters |

The wall-direction labels are only for model navigation and are not confirmed compass directions. The wall grouping is an AI-proposed arrangement because the user did not supply a wall-by-wall plan. It is not yet approved.

## 6. Provisional display sizes
- DR-P01: 6 ft × 3 ft, interpreting “36x72” as inches (72 in wide × 36 in high). Confirm the units and orientation.
- DR-P02: 24 × 18 in, selected to preserve the 4:3 source image ratio. Actual print size is not known.
- All other poster display sizes use the source PDF page dimensions. Confirm actual printer scaling before printing.

## 7. Model construction and limitations
- The shell uses 29 ft × 25.5 ft × 10.5 ft and standard glTF metre units.
- The ceiling is omitted so the user can inspect the interior and all four walls.
- Walls are uninterrupted because exact door, window, display, beam, soffit, socket and other feature coordinates have not been mapped to each wall.
- No furniture or drone equipment has been fixed in place because keep/remove and equipment requirements have not been specified.
- Poster artwork and aspect ratios are preserved in the model.
- The downloadable GLB and browser viewer are delivered in the current project conversation; the binary is not stored in GitHub.

## 8. Required user/site validation
1. Confirm which physical wall corresponds to A, B, C and D.
2. Map each door, window, display, beam/soffit, socket and switch to a labelled wall with offsets from a corner.
3. Confirm DR-P01 and DR-P02 physical print sizes and print-shop scaling for all posters.
4. Review and approve or change the proposed poster groupings.
5. Review Battery poster DR-P12. Its original disposal instructions involve concentrated salt water and burial; do not treat them as endorsed guidance until checked against authoritative battery-waste and safety instructions.
6. Recalculate poster positions and produce approved wall elevations before installation.

## 9. Next step
Review the proposed 3D layout and confirm the actual wall mapping. Then record wall-feature measurements, revise the model and proceed to the PowerPoint after the layout is approved.
