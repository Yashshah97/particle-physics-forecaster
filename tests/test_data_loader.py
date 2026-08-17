import unittest
from particle_physics_forecaster import data_loader

class TestDataLoader(unittest.TestCase):
    def test_load_data(self):
        file_path = "data.csv"
        with open(file_path, 'w') as file:
            writer = csv.writer(file)
            writer.writerow(["key1", "key2"])
            writer.writerow([10.0, 20.0])
        
        data = data_loader.load_data(file_path)
        self.assertEqual(len(data), 1)
        self.assertEqual(list(data[0].keys()), ["key1", "key2"])
        self.assertIsInstance(data[0]["key1"], float)

    def test_preprocess_data(self):
        file_path = "data.csv"
        with open(file_path, 'w') as file:
            writer = csv.writer(file)
            writer.writerow(["key1", "key2"])
            writer.writerow([10.0, 20.0])
        
        data = data_loader.load_data(file_path)
        preprocessed_data = data_loader.preprocess_data(data)
        self.assertEqual(len(preprocessed_data), 1)
        self.assertEqual(list(preprocessed_data[0].keys()), ["key1", "key2"])
        self.assertIsInstance(preprocessed_data[0]["key1"], float)

if __name__ == "__main__":
    unittest.main()
