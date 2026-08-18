class StudentManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(StudentManager, cls).__new__(cls)
            cls._instance.students = []
        return cls._instance

    def add_student(self, student):
        self.students.append(student)

    def get_students(self):
        return self.students

    def find_student(self, student_id):
        for student in self.students:
            if student["id"] == student_id:
                return student
        return None

    def remove_student(self, student_id):
        student = self.find_student(student_id)

        if student is not None:
            self.students.remove(student)
            return True

        return False