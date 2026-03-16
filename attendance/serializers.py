from rest_framework import serializers
from .models import Group, Student, Attendance

class GroupSerializers(serializers.ModelSerializer):
    class Meta:
        model = Group 
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = '__all__'