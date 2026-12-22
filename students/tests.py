from rest_framework.test import APITestCase
from rest_framework import status
from .models import Student

# Create your tests here.
class StudentListTest(APITestCase):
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

    def test_delete_student(self):
        student = Student.objects.create(
            first_name="Ram",
            last_name="Sharma",
            email="ram@example.com",
            date_of_birth="2002-05-15",
            address="Kathmandu",
            enrollment_date="2026-01-01",
            course="CSIT"
        )

        response = self.client.delete(f"/api/students/{student.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Student.objects.count(), 0)