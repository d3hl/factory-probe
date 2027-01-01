import unittest


class RedMain(unittest.TestCase):
    def test_fails_on_purpose(self):
        self.fail("a red main for a test of the precheck")
