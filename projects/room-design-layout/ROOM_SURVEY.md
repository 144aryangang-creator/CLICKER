# Drone Room — Authoritative Room Survey Register

**Status:** FINAL PLAN REFERENCE ACCEPTED; site dimensions/features still require verification  
**Working branch:** `project/room-design-layout`  
**Measurement unit:** feet unless otherwise stated

## 1. Controlling reference

The user explicitly designated the latest hand-drawn plan image `design(1).webp` as the **final reference** for the room layout. It supersedes earlier rough interpretations of wall labels, opening placement and pillar arrangement.

The sketch should be read in landscape orientation after a 90° counter-clockwise rotation:
- **Wall C:** top / long side.
- **Wall A:** bottom / long side.
- **Wall D:** left / short side.
- **Wall B:** right / short side.

This is the drawing orientation only; it does not establish compass north.

## 2. Working room dimensions from the final sketch

| Dimension | Working value | Status |
|---|---:|---|
| Wall A / Wall C (long sides) | 29 ft | User-provided overall length; confirmed working dimension |
| Wall B / Wall D (short sides) | 26.75 ft | Read from final sketch as 12.5 ft + 1.75 ft pillar + 12.5 ft |
| Height | 10.5 ft | User-provided; clear height below beams/soffits still to be checked |

**Superseded earlier value:** The earlier stated 25.5 ft room width is superseded for the working plan by the final sketch's explicit Wall B chain dimension. The short-side value is therefore provisionally **26.75 ft**, pending a site tape measurement. The 1.75 ft annotation is drawn across the Wall B pillar along the wall, between two 12.5 ft wall segments.

Calculated working footprint, assuming a rectangular room:
- Floor area: **776.75 sq ft** (29 × 26.75).
- Perimeter: **111.5 ft**.
- Approximate volume at 10.5 ft height: **8,158 sq ft³**.

These are derived planning values, not an independently verified site survey.

## 3. Final-plan opening and pillar arrangement

### Wall A — bottom / long side
Read from left (Wall D corner) to right (Wall B corner):
1. Wall segment at left.
2. **One door, 4 ft wide**.
3. Wall segment.
4. **Window 1, 5.70 ft wide**.
5. Wall segment.
6. **Window 2**, width not specified.
7. Pillar/column shown near the Wall A–Wall B corner.

The sketch gives only the door width and one window width. Heights, offsets, second-window width, sill height and pillar dimensions remain unmeasured.

### Wall B — right / short side
Read from Wall C corner towards Wall A:
1. **12.5 ft wall segment**.
2. **Central pillar, 1.75 ft along the wall**.
3. **12.5 ft wall segment**.

The Wall B photograph shows two recessed wall bays separated by a central pillar, an upper beam/soffit, overhead projections and low-level outlet clusters. The recess depths, bay heights, pillar depth and beam dimensions remain unmeasured.

### Wall C — top / long side
The final sketch shows **two window openings** along Wall C. Their widths, heights, spacing, offsets and sill levels are not dimensioned. The Wall C photograph also shows a broad upper beam/soffit, right-side projecting beam/boxed return, ceiling fans, light panels and low-level outlets.

### Wall D — left / short side
The final sketch shows Wall D as a continuous wall with **no doorway or window marked**. The Wall D photograph shows an open double-leaf doorway at the far left of the camera view, but the final plan does not mark a separate opening on Wall D. Treat that photograph as a view of the Wall A doorway / adjoining corner until checked on site; **do not create a second door in the 3D model by default**.

The Wall D photograph also shows two broad wall planes separated by a vertical return/change in plane, a horizontal upper soffit, a large overhead beam projection, a low-level outlet, ceiling fans and rectangular light panels. Confirm which elements belong to the Wall D face versus the adjoining Wall A return.

## 4. Wall photographs and visual observations

### Wall A
Direct photograph shows two windows, a doorway and a broad upper beam/soffit. Use the final sketch for their wall assignment and relative order; use the photograph only for appearance and architectural context.

### Wall B
Direct photograph shows two recessed bays, central pillar, horizontal upper soffit, overhead projections and outlet clusters. Model these as distinct features, not as a flat plane.

### Wall C
Direct photograph shows two glazed groups (corresponding to the two windows in the sketch), upper soffit, right-side projecting beam/boxed return, ceiling fans, rectangular light panels and low-level outlets. The exact type of the wider glazed group still requires confirmation.

### Wall D
Direct photograph shows a doorway at the far left of the image, two broad wall areas/planes, a vertical return, upper soffit, large overhead beam projection, low outlet, ceiling fans and light panels. In the final plan, Wall D has no separate opening marked; resolve the image viewpoint against the Wall A corner before modelling any second doorway.

## 5. Furniture and temporary site conditions

The user has confirmed that **all existing movable furniture will be removed**. Existing desks, chairs and storage must not appear in the proposed Drone Room.

Workers, ladders, buckets, tools and loose renovation materials visible in the wall photographs are temporary site conditions and must not be modelled.

This furniture-removal decision does not automatically remove fixed screens, electrical points, fans, lights, AC units, pillars, beams or soffits. Their keep/remove status must be confirmed separately.

## 6. Remaining site measurements

The plan arrangement is now controlled by `design(1).webp`. The remaining measurements are for accurate scale and vertical placement:

- Verify Wall B and Wall D are each 26.75 ft on site.
- Verify the 1.75 ft pillar width and measure pillar depth.
- Measure both Wall A window widths/heights, offsets and sill heights.
- Measure Wall C window widths/heights, offsets and sill heights.
- Measure door height, frame depth, hinge/swing direction and exact offset from the Wall A–Wall D corner.
- Measure the Wall A–Wall B corner pillar dimensions.
- Measure Wall B recess widths/heights/depths and upper beam/soffit section.
- Measure Wall C right-hand return/pier and beam/soffit.
- Measure Wall D vertical wall return and overhead beam/soffit.
- Record ceiling height below the lowest beams, and fan/light centre locations.
- Confirm fixed screens, sockets, switches, AC units, fans and lights to remain.

## 7. Wall survey status

| Wall | Working length | Final-plan openings / structure | Status |
|---|---:|---|---|
| A | 29 ft | 4 ft door, 5.70 ft window, second window, corner pillar | Plan arrangement accepted; detailed sizes/offsets pending |
| B | 26.75 ft | 12.5 ft segment, 1.75 ft central pillar, 12.5 ft segment; two photo-visible recesses | Plan chain accepted; verify on site and measure recess depth |
| C | 29 ft | Two windows | Plan arrangement accepted; detailed sizes/offsets pending |
| D | 26.75 ft | No separate opening marked; wall return/beam visible in photo | Plan assignment accepted; reconcile doorway seen at photo edge |

## 8. Modelling rules for the next 3D revision

1. Use `design(1).webp` as the controlling top-view plan.
2. Use 29 ft × 26.75 ft × 10.5 ft as the working room envelope, marking 26.75 ft as pending tape verification.
3. Model the Wall B central pillar and two recessed bays.
4. Model the Wall A–Wall B corner pillar.
5. Place one Wall A doorway and two Wall A windows according to the plan's relative order.
6. Place two windows on Wall C.
7. Do not add a second Wall D doorway unless site review confirms it.
8. Model Wall C/D returns and beams from the photographs as approximate geometry until measured.
9. Leave all movable furniture out.
10. Keep all poster placement provisional until usable wall elevations have been checked.

## 9. Reference priority

If project records conflict:
1. The user's latest explicitly designated final plan `design(1).webp` controls wall labels, opening arrangement, pillar locations and the Wall B dimension chain.
2. Direct wall photographs control visible appearance and identify architectural features, but not scale.
3. Earlier overall dimensions remain historical unless they agree with or are re-measured against the final plan.
4. Site tape measurements will supersede all provisional dimensions when supplied by the user.
