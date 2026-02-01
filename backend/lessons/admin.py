from django.contrib import admin
from .models import Lesson

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'lesson_type', 'status', 'uploaded_by', 'created_at')
    list_filter = ('lesson_type', 'status')
    search_fields = ('title',)

