import unittest
from src.greeting import greet, farewell

class GreetingTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greet("Vetharis"), "Hello, Vetharis!")

    def test_another_name(self):
        self.assertEqual(greet("Player"), "Hello, Player!")

    def test_farewell(self):
        self.assertEqual(farewell("Vetharis"), "Goodbye, Vetharis!")

    def test_farewell_another_name(self):
        self.assertEqual(farewell("Player"), "Goodbye, Player!")

if __name__ == "__main__":
    unittest.main()
