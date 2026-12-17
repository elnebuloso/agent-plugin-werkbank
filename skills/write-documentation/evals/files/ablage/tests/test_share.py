import unittest
from app.share import ShareError, create_share, revoke_share


class ShareTest(unittest.TestCase):
    def test_days_limit(self):
        with self.assertRaises(ShareError):
            create_share({}, "a", "f", days=31)

    def test_revoke_is_immediate(self):
        s = {}
        token = create_share(s, "a", "f").rsplit("/", 1)[1]
        revoke_share(s, "a", token)
        self.assertEqual(s, {})
