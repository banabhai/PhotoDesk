# Photo Desk features (version 3.3.0)

## Workspace

The workspace is laid out like a photo editing program. It has a dark work area, a menu bar, a tool column next to the photo, an options bar for the current tool, and docked panels.

**Panels**
- Photos list, with the Layers panel under it (left)
- Photo and tools (middle)
- Colours, Name, Retouch, Add label texts and Export (right)
- The options bar for the current tool runs across the top

**Menu bar:** File, Edit, Image, Layer, Background, View, Window and Help.

**Window menu:** hide or show each panel. Tab hides or shows all panels at once, and Reset workspace puts everything back.

**Help menu:** How to use Photo Desk (Shift+F1), Download the user guide, Keyboard shortcuts (F1), What's new, Check for updates.

**Settings (Ctrl+K):** updates, privacy, the update log and Erase my data.

## New file and text

- **New file (Ctrl+Alt+N):** a blank page, by default the same size as the photo. Presets: square, portrait and story sizes, Full HD, 4K, link preview, A4, A5, Letter, 6×4 in, or your own size. Background: white, black, see-through, page colour or any colour.
- **Type tool (X):** click the photo or page to add text. Font, size, colour, bold, italic, alignment, outline and shadow, with a live preview.
- **Text is a layer:** move, size, turn, fade and reorder it. Double-click it, or use Layer › Edit text…, to change it.
- **Colours panel:** text colour and page colour, a swap button and swatches. A swatch recolours the selected text.
- **Open file (Ctrl+O):** opens a saved project (`.pdproj`, or a zip with photos) or pictures. Blank pages come back by themselves.

## Drawing, snapping and alignment

- **Paint brush (P):** paints with the Text colour. Strokes join the selected paint layer, or start a new one.
- **Shapes (U):** line, arrow, rectangle or ellipse, outline or filled, with a size slider.
- **Fill bucket (K):** fills the whole page, or a same-coloured area (with a tolerance slider), with the Text colour.
- **Gradient (G):** straight or round fade from the Text colour to see-through or to the Page colour.
- **New empty layer:** a see-through layer the size of the page, to paint on.
- **Snapping:** a dragged layer snaps to the middle and the edges of the page, shown with a guide line. Hold Alt to move freely.
- **Align:** left, centre across, right, top, centre up and down, bottom, and centre on the page, from the Layers panel or the Layer menu.
- **Panels:** top-bar buttons hide or show Photos, Layers, Colours and the settings panel. The Layers panel can be made taller by dragging its corner.

## Photos and folders

- **Adding photos:** add single photos or a whole folder. HEIC photos are converted.
- **Folders:** sort photos into your own folders inside the program. Exports keep the folders.
- **Duplicate and remove:** duplicate a photo with Ctrl+J, or remove it from the list with Delete.
- **Selecting:**
  - Select all with Ctrl+A, deselect with Ctrl+D, invert with Ctrl+Shift+I.
  - Select photos in a folder from the Edit menu.

## Naming

**Name parts are your own.** Use Name › Customise name parts to:
- tick which parts are used
- rename them
- order them
- add new parts (up to 20 of your own)
- choose the separator: space, `_`, `-` or `.`

**Lists**
- Every part has its own list.
- Use "+ Add a new entry…" to fill a list.
- Lists start empty, and None is the default, which leaves that part out of the name.
- If all parts are None, the original file name is kept.

**Typing a name**
- "Type or paste a name" uses the name exactly as written.
- Saved names remembers every name used, so you can pick one and edit it.
- Duplicate names get ` (2)`, ` (3)` and so on.

## Retouching

**Quick fixes:**
- Auto fix colour
- Clean background
- Dark fabric background
- White background
- Remove background
- Web ready (1600 px, sharp)
- Square post 1080
- Reset retouching

**Colour correction:**
- Auto levels
- Exposure, contrast, highlights, shadows, saturation, warmth, tint
- Sharpen and reduce shine
- Match all layers to the photo's colour

**Background:**
- **Modes:** Auto (check, then rebuild), Dark fabric, Grey canvas, Plain colour, Your own background picture, Transparent, Clean up around the subject, or Keep as photographed.
- **Cut-out controls:** edge sensitivity, fill holes, shrink or grow the edge, and soften the edge.
- Centre the subject with a border (default 14%).
- Keep small separate items next to the subject.

**Size, crop and rotate:**
- **Output sizes:** Original size, 1600 px wide, 1920 × 1080, 1080 × 1080, 1080 × 1350, 1080 × 1920, 1200 × 628, 800 × 600, or a custom size.
- Fit or fill, margin, rotation slider, 90° turns, flip, perspective and stretch.

**Saving edits:** nothing is processed until a photo is selected and Save edits (Ctrl+Enter) is pressed.

**Copying edits:** Copy edits (Ctrl+Shift+C) and Paste edits (Ctrl+Shift+V) copy the retouching of one photo to other photos.

**Show original** compares the edited photo with the original. It is ticked by default.

## Tools (with keys)

| Tool | Key | What it does |
|---|---|---|
| Pointer | Esc | Selects layers: click a layer to select and drag it, or click outside the layers to select the photo |
| Move and resize the subject | V | Drag the subject, or drag a corner to resize it; arrow keys nudge |
| Rectangle area | M | Remove or keep an area |
| Lasso | L | Remove or keep an area |
| Magic wand | W | Remove or keep areas of the same colour |
| Crop | C | Crop the photo, or the selected layer |
| Warp | T | Reshape the subject by its corners |
| Eyedropper | I | Use a colour from the photo as a plain background |
| Spot healing | J | Fill specks and marks from their surroundings |
| Clone stamp | S | Alt-click a source, then paint |
| Brush (keep) | B | Paint parts back |
| Eraser (remove) | E | Rub parts out |
| Hand | H, or hold Space | Move around a zoomed photo |
| Zoom | Z | Click to zoom in; Alt-click zooms out |

Use `[` and `]` to change the brush size. Undo is Ctrl+Z and redo is Ctrl+Y, and both work for every change.

## Layers

**Adding a layer:** use Layer › New layer from a picture (Ctrl+Shift+N), or Add a layer at the top of the Retouch tab. This puts a picture on top of the photo.

**Background removal:** the layer's plain background is removed automatically. Adjust it with Edge sensitivity, or switch it off.

**Selecting:** click a layer on the photo with the Pointer, or click it in the Layers panel. "The photo" selects the photo itself.

**Changing a layer's place and size**
- Drag it to move it. It snaps to the centre; hold Alt to move freely.
- Drag a corner, or use the mouse wheel, to size it.
- Drag the round handle to turn it. Hold Shift for 15° steps.
- Arrow keys nudge it, and Shift with an arrow key moves it 10× further.

**Panel controls:** Size, Turn, Opacity, Flip, Centre, and Reset size and turn.

**Editing the selected layer**
- Eraser (E) rubs parts out, and Brush (B) brings them back.
- Rectangle (M), Lasso (L) and Magic wand (W) remove or keep whole areas.
- Crop (C) keeps only the part you frame.

**Layer colour**
- Brightness, contrast, saturation and warmth.
- "Match the photo's colour" blends the layer's colour tone with the photo.

**Managing layers**
- Clear layer edits, Reset colour and Clear crop.
- Hide a layer with its eye button. Duplicate with Ctrl+J and delete with Delete.
- Bring a layer forward with Ctrl+] or send it backward with Ctrl+[.

**Where layers apply:** layers take effect at once (they don't wait for Save edits). They are part of the exported photo, and they are saved in the project together with their pictures.

## Label bar ("Add label texts" tab)

- An optional coloured bar under the photo.
- Choose your own title, colour and list of texts.
- The bar is off by default.
- It appears only on the saved photo, never in the preview.

## Export

**Export menu**
- Photos plus an Excel list as one .zip (Ctrl+E)
- Photos into a folder (Ctrl+Shift+E)
- The Excel list only

**File types:** JPG, PNG, WebP, AVIF, TIFF, BMP, GIF, PDF, or the same as the original.

**Size limit:** there is a maximum file size (default 1 MB). JPG quality stays at 0.80 or higher; the image shrinks in pixels instead.

**Excel list**
- Columns: number, new file name (with a link), photo thumbnail, original name, one column per name part, label texts and folder.
- A second sheet lists the label texts.

**Privacy:** EXIF, GPS and other hidden data are removed from exported photos.

## Projects

**Autosave:** your work is kept in the browser automatically. Continue picks it up again.

**Save project (Ctrl+S):** writes a small named .pdproj file of a few KB. It has the names, edits, folders and layers, but not the photos. When you open it somewhere else, you choose the photo folder and the photos are found by file name. Older .mprproj files still open.

**Save project with photos (Ctrl+Alt+S):** writes one full file that includes the photos.

**Open project:** Ctrl+O.

## Updates

- Install a signed .mprupdate file from Settings. Only genuine updates are accepted.
- Your open project carries over when you update.

## Website, phone and updates (3.1.0)

- **Website:** https://banabhai.github.io/PhotoDesk/ works on computers, tablets and phones and can be added to the home screen. It works offline after the first visit.
- **Phone layout:** below 820 px wide the panels stack in one column: Photos, then the photo with its tools, then Name, Retouch, Add label texts and Export. The menu bar scrolls sideways.
- **Automatic updates (website):** checks on open, when you come back to the app and every hour. A new version installs in the background and a notice offers Restart. Help › Check for updates, or Settings › Check for updates, checks at once and restarts on the new version. Restart saves the open work first.
- **Signed update files (saved program file):** File › Install an update, then pick the .mprupdate file.
- **Security:** strict Content Security Policy on the website; fonts and helpers are served from the site itself.
- **HEIC:** Safari opens HEIC photos by itself; other browsers use the built-in converter.
