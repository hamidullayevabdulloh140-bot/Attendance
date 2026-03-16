from django.db import models

class Group(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    group_id = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return self.full_name

class Attendance(models.Model):
    student_id = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')
    created_at = models.DateTimeField(auto_now_add=True)
    is_present = models.BooleanField(default=False) 

    def __str__(self):
        return f"{self.student_id.full_name} - {self.created_at}"