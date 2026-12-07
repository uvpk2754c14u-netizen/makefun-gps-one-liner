from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from main import ENTRY, validate_entry, write_entry


class EntryPointTests(unittest.TestCase):
    def test_rejects_blank_entry(self) -> None:
        with self.assertRaises(ValueError):
            validate_entry(" \t ")

    def test_rejects_carriage_return_and_line_feed(self) -> None:
        for text in ("first\rsecond", "first\nsecond"):
            with self.subTest(text=repr(text)):
                with self.assertRaises(ValueError):
                    validate_entry(text)

    def test_rejects_entry_over_200_utf8_bytes(self) -> None:
        with self.assertRaises(ValueError):
            validate_entry("é" * 101)

    def test_accepts_entry_of_exactly_200_utf8_bytes(self) -> None:
        text = "é" * 100
        self.assertEqual(len(validate_entry(text)), 200)

    def test_writes_exact_utf8_bytes_in_temporary_directory(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            output_path = Path(temporary_directory) / "entry.txt"
            write_entry(output_path)

            self.assertEqual(output_path.read_bytes(), ENTRY.encode("utf-8"))

    def test_output_is_nonblank_single_line_and_within_byte_limit(self) -> None:
        with TemporaryDirectory() as temporary_directory:
            output_path = Path(temporary_directory) / "entry.txt"
            write_entry(output_path)

            content = output_path.read_bytes().decode("utf-8")
            self.assertTrue(content.strip())
            self.assertNotIn("\n", content)
            self.assertNotIn("\r", content)
            self.assertLessEqual(len(content.encode("utf-8")), 200)


if __name__ == "__main__":
    unittest.main()
