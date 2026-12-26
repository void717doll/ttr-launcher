import os
import unittest
from unittest.mock import Mock, patch

import updates


class Updates(unittest.TestCase):
    @patch.dict(os.environ, TTR_RELEASE_REPO="owner/launcher", TTR_BUILD="1.5.11-9")
    def test_release(self):
        get = Mock()
        for tag in ("v1.5.10-99", "v1.5.11-9", "v1.5.11-1"):
            get.return_value.json.return_value = {"tag_name": tag}
            self.assertIsNone(updates.check(get))
        get.return_value.json.return_value = {"tag_name": "v1.5.11-10"}
        self.assertEqual(updates.check(get), "v1.5.11-10")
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
