# test_neuraldevacademy.py
"""
Tests for NeuralDevAcademy module.
"""

import unittest
from neuraldevacademy import NeuralDevAcademy

class TestNeuralDevAcademy(unittest.TestCase):
    """Test cases for NeuralDevAcademy class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralDevAcademy()
        self.assertIsInstance(instance, NeuralDevAcademy)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralDevAcademy()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
