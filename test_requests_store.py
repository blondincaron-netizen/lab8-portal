import tempfile
import unittest
from pathlib import Path

from main import format_request
from requests_store import create_request, load_requests, open_requests, save_requests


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


class OpenRequestsTest(unittest.TestCase):
    def test_only_new_and_in_progress_are_shown(self):
        requests = []
        for text in ("Перший", "Другий", "Третій"):
            create_request(requests, text, "пошта", "середній")
        requests[1]["status"] = "в роботі"
        requests[2]["status"] = "виконано"
        self.assertEqual([r["number"] for r in open_requests(requests)], [1, 2])

    def test_line_shows_number_description_priority_and_assignee(self):
        request = create_request([], "Помилка входу", "телефон", "високий")
        line = format_request(request)
        for part in ("1", "Помилка входу", "високий", "не призначено"):
            self.assertIn(part, line)
        self.assertIn("Іваненко", format_request({**request, "assignee": "Іваненко"}))


if __name__ == "__main__":
    unittest.main()
