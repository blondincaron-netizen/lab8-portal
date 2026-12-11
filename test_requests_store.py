import tempfile
import unittest
from pathlib import Path

from requests_store import create_request, load_requests, save_requests


class CreateRequestTest(unittest.TestCase):
    def test_new_request_gets_number_and_appears_in_list(self):
        requests = []
        first = create_request(requests, "Не відкривається розклад", "пошта", "високий")
        second = create_request(requests, "Помилка входу", "телефон", "середній")
        self.assertEqual((first["number"], second["number"]), (1, 2))
        self.assertEqual(requests, [first, second])
        self.assertEqual(first["status"], "новий")

    def test_description_is_required(self):
        requests = []
        with self.assertRaises(ValueError):
            create_request(requests, "   ", "пошта", "високий")
        self.assertEqual(requests, [])

    def test_unknown_channel_and_priority_are_rejected(self):
        with self.assertRaises(ValueError):
            create_request([], "Опис", "факс", "високий")
        with self.assertRaises(ValueError):
            create_request([], "Опис", "пошта", "терміново")

    def test_requests_survive_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "requests.json"
            self.assertEqual(load_requests(path), [])
            requests = []
            create_request(requests, "Не відкривається розклад", "пошта", "високий")
            save_requests(path, requests)
            self.assertEqual(load_requests(path), requests)


if __name__ == "__main__":
    unittest.main()
