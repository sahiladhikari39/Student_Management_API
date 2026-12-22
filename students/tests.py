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