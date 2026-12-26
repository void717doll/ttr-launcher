import os
import unittest
from unittest.mock import Mock, patch

import updates


class Updates(unittest.TestCase):
    @patch.dict(os.environ, TTR_RELEASE_REPO="owner/launcher", TTR_BUILD="0.1.4.9")
    def test_release(self):
        get = Mock()
        for tag in ("v0.1.3.99", "v0.1.4.9", "v0.1.4"):
            get.return_value.json.return_value = {"tag_name": tag}
            self.assertIsNone(updates.check(get))
        get.return_value.json.return_value = {"tag_name": "v0.1.4.10"}
        self.assertEqual(updates.check(get), "v0.1.4.10")
        get.return_value.json.return_value = {"tag_name": "other"}
        with self.assertRaises(ValueError):
            updates.check(get)

    @patch.dict(os.environ, TTR_RELEASE_REPO="", TTR_REVISION="a" * 64)
    def test_upstream(self):
        get = Mock()
        get.return_value.text = "a" * 64 + "\n"
        self.assertIsNone(updates.check(get))
        get.return_value.text = "b" * 64
        self.assertEqual(updates.check(get), "upstream")
        get.return_value.text = ""
        with self.assertRaises(ValueError):
            updates.check(get)


if __name__ == "__main__":
    unittest.main()
