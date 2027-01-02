# Drone Room — Enhanced Design Finish and GLB Notes

**Current model:** `Drone_Room_Enhanced_Design.glb`  
**Package:** `Drone_Room_Enhanced_Design_Kit.zip`  
**Status:** Concept visualization; all unmeasured features remain provisional.

## What changed from the neutral model
- Added a coherent interior colour scheme.
- Added satin-aluminium outer mats and charcoal inner frames around the original poster artwork.
- Added cyan top accents to poster frames.
- Added small poster ID/title captions beneath the artwork.
- Added dark navy feature surfaces to both Wall B recessed bays.
- Added a navy feature panel to the broad Wall D poster zone.
- Added a cyan accent detail to the Wall B central pillar.
- Added cyan/orange restrained floor-zone markings.
- Changed baseboards, wall trim, beam/soffit finish and ceiling light bezels to coordinate with the palette.

## Colour palette

| Finish | Use | Approximate RGB |
|---|---|---|
| Warm ivory | Main wall surfaces | 241, 239, 231 |
| Aviation navy | Feature walls, poster frames, baseboards | 26, 48, 70 |
| Mist grey-blue | Secondary wall surfaces | 226, 234, 239 |
| Satin silver | Poster mount frames, beams and soffits | 170, 184, 192 / 194, 202, 208 |
| Cyan | Poster accents, recess trim and floor zone | 36, 177, 198 |
| Safety orange | Small floor markers | 232, 133, 54 |
| Light grey | Tile floor | 157, 165, 169 |

## Actual poster artwork
All **18 original poster designs** supplied by the user are embedded as image textures in the GLB:
- DR-P01 to DR-P18.
- Each artwork is preserved as its supplied poster image; captions and frame details are separate additional objects.
- The package also contains the poster image assets separately under `assets/` for reference.

## Proposed wall assignment
| Wall | Poster IDs | Theme |
|---|---|---|
| A | DR-P18, DR-P15, DR-P16, DR-P17 | Flight forces and aerodynamics |
| B | DR-P03 to DR-P08 | Aircraft and drone types |
| C | DR-P10 to DR-P14 | Battery knowledge |
| D | DR-P01, DR-P02, DR-P09 | Drone configurations and identity |

This is a visual proposal. It is not a user-approved hanging schedule.

## Model verification
- GLB reloaded successfully using trimesh.
- 298 geometry objects.
- 40 textured surfaces: 18 original poster images, 18 poster captions and four wall-heading plaques.
- Package ZIP integrity test passed.
- Working room envelope: 29 × 26.75 × 10.5 ft (26.75 ft still to be tape-verified).

## Open in Blender
1. Install Blender: https://www.blender.org/download/
2. Open Blender.
3. Choose **File → Import → glTF 2.0 (.glb/.gltf)**.
4. Open `Drone_Room_Enhanced_Design.glb`.
5. Press **Home** to frame the model.
6. Use middle mouse to orbit, scroll to zoom and Shift + middle mouse to pan.

The GLB opens locally and Blender can be used offline.

## Open in the browser
1. Extract the complete ZIP.
2. Open a terminal in the extracted folder.
3. Run `python -m http.server 8000`.
4. Open `http://localhost:8000/Drone_Room_Viewer.html` in Chrome/Edge.

The HTML viewer loads its viewer library from a CDN and requires internet; the GLB itself is local.

## Assumptions still present
Door/window offsets and heights, second Wall A window width, Wall C window dimensions, recess depths, pillar depth, beam/soffit dimensions, ceiling fixture coordinates and poster mounting coordinates are not fully surveyed. The model is not an as-built or construction drawing.
