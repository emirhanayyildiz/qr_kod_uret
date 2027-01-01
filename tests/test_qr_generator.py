import tempfile
import unittest
from pathlib import Path
from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location(
    "qr_generator",
    Path(__file__).resolve().parents[1] / "qr_kod_uret.py",
)
module = module_from_spec(spec)
spec.loader.exec_module(module)


class QrGeneratorTests(unittest.TestCase):
    def test_creates_png_file(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "code.png"
            result = module.generate_qr_code("https://example.com", output)
            self.assertEqual(result, output)
            self.assertTrue(output.is_file())
            self.assertEqual(output.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")

    def test_rejects_content_that_exceeds_qr_capacity(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "code.png"
            with self.assertRaises(ValueError):
                module.generate_qr_code("漢" * 2048, output)

    def test_rejects_empty_or_oversized_content(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "code.png"
            for value in ("", "   ", "x" * 2049):
                with self.subTest(length=len(value)):
                    with self.assertRaises(ValueError):
                        module.generate_qr_code(value, output)


if __name__ == "__main__":
    unittest.main()
