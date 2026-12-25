from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"
    def validate(self, attrs):
        dob = attrs.get("date_of_birth")
        enrollment = attrs.get("enrollment_date")
        if dob and enrollment and enrollment<=dob:
            raise serializers.ValidationError(
                "Enrollment date cannot be before you're born"
            )
        return attrs
