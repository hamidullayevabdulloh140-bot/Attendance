from django.contrib import admin
from .models import Group, Student, Attendance

admin.site.register(Group)
admin.site.register(Student)  

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'created_at', 'is_present')
    list_filter = ('is_present', 'created_at')

    def created_at_display(self, obj):
        return obj.created_at.strftime('%Y-%m-%d %H:%M:%S')
    created_at_display.short_description = 'Sana va Vaqt'

    def group_name(self, obj):
        return obj.student.group_id.name
    group_name.short_description = 'Guruhi'
    

