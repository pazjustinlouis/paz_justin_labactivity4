import unittest
from student_manager import StudentManager


class TestStudentManager(unittest.TestCase):

    def setUp(self):
        StudentManager._instance = None
        self.manager = StudentManager()

    def test_add_student(self):
        student = {
            "id": "2026-001",
            "name": "Justin Louis P. Paz",
            "year_level": 2
        }

        self.manager.add_student(student)

        self.assertEqual(len(self.manager.get_students()), 1)
        self.assertEqual(
            self.manager.get_students()[0]["name"],
            "Justin Louis P. Paz"
        )

    def test_find_student(self):
        student = {
            "id": "2026-002",
            "name": "Jaizel Briones",
            "year_level": 2
        }

        self.manager.add_student(student)

        result = self.manager.find_student("2026-002")

        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "Jaizel Briones")

    def test_find_nonexistent_student(self):
        result = self.manager.find_student("9999-999")

        self.assertIsNone(result)

    def test_remove_student(self):
        student = {
            "id": "2026-003",
            "name": "Test Student",
            "year_level": 1
        }

        self.manager.add_student(student)

        result = self.manager.remove_student("2026-003")

        self.assertTrue(result)
        self.assertEqual(len(self.manager.get_students()), 0)

    def test_singleton_pattern(self):
        manager1 = StudentManager()
        manager2 = StudentManager()

        self.assertIs(manager1, manager2)


if __name__ == "__main__":
    unittest.main()