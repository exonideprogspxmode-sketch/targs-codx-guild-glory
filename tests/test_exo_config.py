import unittest

from app.core.config import generate_nickname


class ExoConfigTests(unittest.TestCase):
    def test_generated_nickname_uses_codex_prefix(self):
        self.assertEqual(generate_nickname(1234), "CODEX-1234")


if __name__ == "__main__":
    unittest.main()
