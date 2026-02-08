from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Lesson


def login_page(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )

        if user is not None:
            login(request, user)
            return redirect("lesson-upload-page")
        else:
            return render(request, "lessons/login.html", {
                "error": "Invalid username or password"
            })

    return render(request, "lessons/login.html")


@login_required
def upload_page(request):
    if request.method == "POST":
        Lesson.objects.create(
            title=request.POST.get("title"),
            uploaded_by=request.user,
            status="PENDING"
        )

    return render(request, "lessons/upload.html")
