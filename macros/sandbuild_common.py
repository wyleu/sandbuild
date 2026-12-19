"""Shared paths, constants, and unit/angle conversions for sandbuild FreeCAD macros."""

from pathlib import Path
import json

INCH = 25.4  # FreeCAD internal unit is millimetres

CLOCK_DEG = {
    12: 90.0,
    3: 0.0,
    6: 270.0,
    9: 180.0,
}

# Sandbells cable colours (RGB 0..1) for bells 1..8:
# red, orange, yellow, green, blue, purple, pink, grey
BELL_COLOURS = {
    1: (0.85, 0.18, 0.18),
    2: (0.92, 0.48, 0.12),
    3: (0.90, 0.78, 0.12),
    4: (0.18, 0.68, 0.28),
    5: (0.18, 0.44, 0.85),
    6: (0.58, 0.28, 0.78),
    7: (0.90, 0.42, 0.66),
    8: (0.52, 0.54, 0.56),
}


def find_data_file(macro_file: str) -> Path:
    """Locate data/sandbach-bells.json relative to the repo or ~/Code/sandbuild."""
    here = Path(macro_file).resolve()
    candidates = [
        here.parent.parent / "data" / "sandbach-bells.json",
        Path.home() / "Code" / "sandbuild" / "data" / "sandbach-bells.json",
    ]
    for path in candidates:
        if path.is_file():
            return path
    tried = ", ".join(str(p) for p in candidates)
    raise FileNotFoundError(f"Could not find sandbach-bells.json (tried: {tried})")


def load_data(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def save_data(path: Path, data: dict) -> None:
    with path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)
        fh.write("\n")


def tower_to_mm(x_in: float, y_in: float, z_in: float, x_positive_left: bool) -> tuple:
    x_mm = (-x_in if x_positive_left else x_in) * INCH
    return (x_mm, y_in * INCH, z_in * INCH)


def mm_to_tower(x_mm: float, y_mm: float, z_mm: float, x_positive_left: bool) -> tuple:
    x_in = (-x_mm if x_positive_left else x_mm) / INCH
    return (round(x_in, 2), round(y_mm / INCH, 2), round(z_mm / INCH, 2))


def z_deg_to_clock(z_deg: float) -> int:
    """Map a Z rotation angle in degrees to the nearest clock-face hour (12, 3, 6, 9)."""
    norm = z_deg % 360.0
    best_ori = 3
    best_err = 999.0
    for ori, deg in CLOCK_DEG.items():
        diff = abs(((norm - deg) + 180.0) % 360.0 - 180.0)
        if diff < best_err:
            best_err = diff
            best_ori = ori
    return best_ori
