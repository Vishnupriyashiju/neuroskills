from django.urls import path
from .views import LessonListAPIView, LessonUploadAPIView

urlpatterns = [
    path('', LessonListAPIView.as_view(), name='lesson-list'),
    path('upload/', LessonUploadAPIView.as_view(), name='lesson-upload'),
]
