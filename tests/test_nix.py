import unittest
from unittest.mock import MagicMock, patch
import io
import sys
import os

# Add the plugins directory to the path so we can import the plugins
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'plugins')))

from calc import calculate
from info import display_info

class TestNixPlugins(unittest.TestCase):

    def test_calculate_plugin(self):
        # Test addition
        args = MagicMock()
        args.expression = "2 + 2"
        with patch('sys.stdout', new=io.StringIO()) as fake_stdout:
            calculate(args)
            self.assertEqual(fake_stdout.getvalue().strip(), "4")

        # Test multiplication
        args.expression = "3 * 7"
        with patch('sys.stdout', new=io.StringIO()) as fake_stdout:
            calculate(args)
            self.assertEqual(fake_stdout.getvalue().strip(), "21")

        # Test with an error
        args.expression = "1 / 0"
        with patch('sys.stdout', new=io.StringIO()) as fake_stdout:
            calculate(args)
            self.assertIn("Error evaluating expression", fake_stdout.getvalue())

    def test_info_plugin(self):
        args = MagicMock()
        with patch('sys.stdout', new=io.StringIO()) as fake_stdout:
            display_info(args)
            output = fake_stdout.getvalue()
            self.assertIn("System Information:", output)
            self.assertIn("System:", output)
            self.assertIn("Node Name:", output)

if __name__ == '__main__':
    unittest.main()
