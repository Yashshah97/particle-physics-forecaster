import unittest
from particle_physics_forecaster import utils

class TestUtils(unittest.TestCase):
    def test_calculate_mean(self):
        data = [1, 2, 3, 4, 5]
        self.assertAlmostEqual(utils.calculate_mean(data), 3)

    def test_calculate_std_dev(self):
        data = [1, 2, 3, 4, 5]
        mean = utils.calculate_mean(data)
        self.assertAlmostEqual(utils.calculate_std_dev(data, mean), 1.4142135623730951)

    def test_split_data(self):
        data = [(1, 2), (3, 4), (5, 6)]
        train, test = utils.split_data(data)
        self.assertEqual(len(train), 3)
        self.assertEqual(len(test), 0)

if __name__ == '__main__':
    unittest.main()
