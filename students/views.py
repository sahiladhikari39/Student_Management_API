from rest_framework.viewsets import ModelViewSet
from .models import Student
from .serializers import StudentSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.

class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["is_active", "course"]
    search_fields = ["first_name", "last_name", "email", "course"]
    ordering = ["-created_at"]