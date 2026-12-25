from rest_framework.test import APITestCase
from rest_framework import status
from .models import Student
from django.contrib.auth.models import User

# Create your tests here.
class StudentListTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123"
        )
        self.client.force_authenticate(user=self.user)

    def test_get_students(self):

        Student.objects.create(
            first_name="Ram",
            last_name="Sharma",
            email="ram@example.com",
            phone_number="9800000000",
            date_of_birth="2002-05-15",
            address="Kathmandu",
            enrollment_date="2026-01-01",
            course="CSIT",
        )

        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)

    def test_create_student(self):
        response = self.client.post("/api/students/", {
            "first_name": "Ram",
            "last_name": "Sharma",
            "email": "ram@example.com",
            "phone_number": "9800000000",
            "date_of_birth": "2002-05-15",
            "address": "Kathmandu",
            "enrollment_date": "2026-01-01",
            "course": "CSIT",
            "is_active": True
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Student.objects.count(), 1)

    def test_get_single_student(self):

        student = Student.objects.create(
            first_name="Ram",
            last_name="Sharma",
            email="ram@example.com",
            phone_number="9800000000",
            date_of_birth="2002-05-15",
            address="Kathmandu",
            enrollment_date="2026-01-01",
            course="CSIT",
            is_active=True
        )

        response = self.client.get(f"/api/students/{student.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["first_name"], "Ram")

    def test_update_student(self):
        student = Student.objects.create(
            first_name="Ram",
            last_name="Sharma",
            email="ram@example.com",
            phone_number="9800000000",
            date_of_birth="2002-05-15",
            address="Kathmandu",
            enrollment_date="2026-01-01",
            course="CSIT",
            is_active=True
        )

        response = self.client.put(
            f"/api/students/{student.id}/",
            {
                "first_name": "Rahul",
                "last_name": "Sharma",
                "email": "ram@example.com",
                "phone_number": "9800000000",
                "date_of_birth": "2002-05-15",
                "address": "Kathmandu",
                "enrollment_date": "2026-01-01",
                "course": "CSIT",
                "is_active": True
            }
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        student.refresh_from_db()
        self.assertEqual(student.first_name, "Rahul")

    def test_partial_update_student(self):
        student = Student.objects.create(
            first_name="Ram",
            last_name="Sharma",
            email="ram@example.com",
            date_of_birth="2002-05-15",
            address="Kathmandu",
            enrollment_date="2026-01-01",
            course="CSIT"
        )

        response = self.client.patch(
            f"/api/students/{student.id}/",
            {"first_name": "Rahul"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        student.refresh_from_db()
        self.assertEqual(student.first_name, "Rahul")

    def _create_student(self):
        return Student.objects.create(
            first_name="Ram",
            last_name="Sharma",
            email="ram@example.com",
            date_of_birth="2002-05-15",
            address="Kathmandu",
            enrollment_date="2026-01-01",
            course="CSIT"
        )

    def test_delete_student_forbidden_for_normal_user(self):
        student = self._create_student()

        response = self.client.delete(f"/api/students/{student.id}/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Student.objects.count(), 1)

    def test_delete_student_allowed_for_superuser(self):
        student = self._create_student()
        admin = User.objects.create_superuser(
            username="admin",
            password="adminpass123"
        )
        self.client.force_authenticate(user=admin)

        response = self.client.delete(f"/api/students/{student.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Student.objects.count(), 0)

    def test_get_students_requires_login(self):
        self.client.force_authenticate(user=None)

        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_student_with_invalid_email(self):
        response = self.client.post(
            "/api/students/",
            {
                "first_name": "Ram",
                "last_name": "Sharma",
                "email": "ram123",
                "date_of_birth": "2002-05-15",
                "address": "Kathmandu",
                "enrollment_date": "2026-01-01",
                "course": "CSIT"
            }
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Student.objects.count(), 0)

    def test_get_nonexistent_student(self):
        response = self.client.get("/api/students/99999/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_create_student_with_duplicate_email(self):
        Student.objects.create(
            first_name="Ram",
            last_name="Sharma",
            email="ram@example.com",
            date_of_birth="2002-05-15",
            address="Kathmandu",
            enrollment_date="2026-01-01",
            course="CSIT"
        )

        response = self.client.post("/api/students/",
            {
                "first_name": "Hari",
                "last_name": "Sharma",
                "email": "ram@example.com",
                "date_of_birth": "2003-05-15",
                "address": "Pokhara",
                "enrollment_date": "2026-01-01",
                "course": "BCA"
            })

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Student.objects.count(), 1)