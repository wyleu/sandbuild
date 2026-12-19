# sandbuild

Parametric 3D tower model and canonical layout data for the 8 bells at St Mary's, Sandbach.

## Structure

- `data/sandbach-bells.json` — single source of truth (inches, `+X` left, `+Y` up, `Z = 0` at main bearing plane).
- `macros/sandbuild_build.FCMacro` — builds the `Sandbach_Bells` document in FreeCAD from the JSON file.
- `macros/sandbuild_export.FCMacro` — writes GUI `Placement` edits from the active FreeCAD document back into `data/sandbach-bells.json`.
- `macros/sandbuild_common.py` — shared paths and unit/angle conversions.

## FreeCAD setup (one time)

Point FreeCAD's **User macros location** (under **Macro → Macros…**) to `~/Code/sandbuild/macros`, **or** symlink the files from `~/Code/sandbuild/macros/` into `~/.local/share/FreeCAD/Macro/`:

```bash
ln -s ~/Code/sandbuild/macros/sandbuild_* ~/.local/share/FreeCAD/Macro/
```

## Day-to-day workflow

1. Run `sandbuild_build.FCMacro` to load the tower from `data/sandbach-bells.json`.
2. Move or rotate any `Bell_<n>_<note>` part (or its `Bell_<n>_<note>_Swing` sub-part) in FreeCAD's GUI.
3. Run `sandbuild_export.FCMacro` to save those positions back into `data/sandbach-bells.json`.
4. Check `git diff data/sandbach-bells.json` and commit.
