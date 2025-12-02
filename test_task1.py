#!/usr/bin/env python3
import unittest
import sys
from task1 import binary_search

class TestBinarySearch(unittest.TestCase):
    
    def setUp(self):
        self.test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    
    def test_binary_search_found(self):
        self.assertEqual(binary_search(self.test_array, 7), 3)
        self.assertEqual(binary_search(self.test_array, 1), 0)
        self.assertEqual(binary_search(self.test_array, 19), 9)
    
    def test_binary_search_not_found(self):
        self.assertEqual(binary_search(self.test_array, 0), -1)
        self.assertEqual(binary_search(self.test_array, 20), -1)
        self.assertEqual(binary_search(self.test_array, 8), -1)
    
    def test_binary_search_empty_array(self):
        self.assertEqual(binary_search([], 5), -1)
    
    def test_binary_search_single_element(self):
        self.assertEqual(binary_search([5], 5), 0)
        self.assertEqual(binary_search([5], 3), -1)

if __name__ == '__main__':
    runner = unittest.TextTestRunner(verbosity=2)
    suite = unittest.TestLoader().loadTestsFromTestCase(TestBinarySearch)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)