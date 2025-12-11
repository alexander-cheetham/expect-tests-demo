import unittest
from expecttest import TestCase, assert_expected_inline

class TestBasic(TestCase):
    def test_simple_string(self):
        """
        Demonstrates the classic TestCase integration.
        The empty string in assertExpectedInline will be populated when running
        with EXPECTTEST_ACCEPT=1.
        """
        result = "Hello " + "World!"
        self.assertExpectedInline(result, """""")

    def test_multiline_string(self):
        """
        Demonstrates multiline string support.
        """
        result = "\n".join(["Line 1", "Line 2", "Line 3"])
        self.assertExpectedInline(result, """""")

def test_functional_assertion():
    """
    Demonstrates usage with pytest using the standalone function.
    """
    result = {"a": 1, "b": 2}
    # expecttest works with strings, so we typically format the output first
    assert_expected_inline(str(result), """""")
