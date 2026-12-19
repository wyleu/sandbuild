import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "macros"))

from sandbuild_common import (
    CLOCK_DEG,
    find_data_file,
    load_data,
    mm_to_tower,
    tower_to_mm,
    z_deg_to_clock,
)


class TestSandbuildCommon(unittest.TestCase):
    def test_data_file_loads_8_bells(self):
        p = find_data_file(str(ROOT / "macros" / "sandbuild_build.FCMacro"))
        data = load_data(p)
        self.assertEqual(len(data["bells"]), 8)
        self.assertEqual([b["num"] for b in data["bells"]], list(range(1, 9)))

    def test_roundtrip_coords_x_positive_left(self):
        for x, y, z in [(0.0, -72.0, 0.0), (60.0, 30.0, 4.5), (-60.0, -48.0, -2.25)]:
            mm = tower_to_mm(x, y, z, x_positive_left=True)
            back = mm_to_tower(*mm, x_positive_left=True)
            self.assertEqual(back, (x, y, z))

    def test_clock_orientation_roundtrip(self):
        for ori, deg in CLOCK_DEG.items():
            self.assertEqual(z_deg_to_clock(deg), ori)
            self.assertEqual(z_deg_to_clock(deg - 360.0), ori)
            self.assertEqual(z_deg_to_clock(deg + 2.0), ori)


if __name__ == "__main__":
    unittest.main()
