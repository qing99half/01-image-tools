import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from image_tools import PROJECT


class ProjectBoundaryTest(unittest.TestCase):
    def test_boundary_is_explicit(self) -> None:
        self.assertEqual(PROJECT["name"], "基础图片工具")
        self.assertGreaterEqual(len(PROJECT["capabilities"]), 5)
        self.assertIn("AI 去水印", PROJECT["excluded"])


if __name__ == "__main__":
    unittest.main()
