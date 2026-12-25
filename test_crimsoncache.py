# test_crimsoncache.py
"""
Tests for CrimsonCache module.
"""

import unittest
from crimsoncache import CrimsonCache

class TestCrimsonCache(unittest.TestCase):
    """Test cases for CrimsonCache class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CrimsonCache()
        self.assertIsInstance(instance, CrimsonCache)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CrimsonCache()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
