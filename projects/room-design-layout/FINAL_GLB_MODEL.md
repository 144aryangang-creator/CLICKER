# Final Reference GLB — Model Notes

## Delivered files
- `Drone_Room_Final_Reference.glb` — 20.3 MB GLB with embedded poster textures.
- `Drone_Room_Final_Reference_3D_Kit.zip` — complete package with model, poster assets, viewer, plan preview and opening notes.
- `Drone_Room_Viewer.html` — optional browser viewer.
- `Final_Reference_Plan_3D_Model.png` — schematic plan preview.
- `Poster_Wall_Placement.csv` — poster placement schedule.

## Opening the GLB in Blender
1. Install Blender from https://www.blender.org/download/.
2. Open Blender.
3. Select **File → Import → glTF 2.0 (.glb/.gltf)**.
4. Choose `Drone_Room_Final_Reference.glb`.
5. Press **Home** in the 3D viewport to frame the model.
6. Use middle mouse to orbit, scroll to zoom, and Shift + middle mouse to pan.

The GLB is in metres, following glTF convention. Blender opens it locally/offline.

## Browser viewer
1. Extract the ZIP package.
2. Open Command Prompt in the extracted folder.
3. Run `python -m http.server 8000`.
4. Open `http://localhost:8000/Drone_Room_Viewer.html` in Chrome or Edge.

The HTML viewer loads its viewer library from a CDN, so internet is required. The GLB itself is local.

## Working geometry
- Walls A/C: 29 ft.
- Walls B/D: 26.75 ft from final sketch (12.5 + 1.75 central pillar + 12.5); site tape verification is required.
- Height: 10.5 ft.
- Working floor area: 775.75 sq ft.

## Included
- Wall A: one 4 ft doorway, two window openings (first width 5.70 ft), upper soffit.
- Wall B: two recessed bays, 1.75 ft central pillar, upper soffit and low outlets.
- Wall C: two window openings, upper soffit and right-side return/projection.
- Wall D: no separate doorway by default; wall return and upper projection.
- A/B corner pillar.
- Tiled floor; three provisional ceiling fans and six provisional rectangular LED panels.
- All 18 original poster designs embedded and placed on the four walls as a concept.

## Explicit assumptions
- Door offset/height, leaf arrangement and second Wall A window width.
- Wall C window width/offset/height.
- Window sill/head heights.
- Wall B recess depth and pillar depth.
- Wall C/D beam, soffit and return cross-sections.
- Ceiling fixture count/positions.
- Poster wall positions and mount heights.
- DR-P01 at 6 × 3 ft (filename interpreted as inches); DR-P02 at 2 × 1.5 ft (ratio-preserving assumption). Other sizes use PDF page sizes.

## Caution
The model is a provisional visual reconstruction, not an as-built or construction model. Confirm the 26.75 ft short side and all opening, pillar, recess, beam, soffit and electrical positions on site before building or installing posters.
