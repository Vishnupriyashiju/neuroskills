from django.urls import path
from .views import login_page, upload_page

urlpatterns = [
    path("login/", login_page, name="lesson-login"),
    path("upload/", upload_page, name="lesson-upload-page"),
]
