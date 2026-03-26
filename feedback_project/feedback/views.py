from django.shortcuts import render
from django.http import JsonResponse
from .models import Feedback
# Create your views here.

def home(request):
    feedbacks = Feedback.objects.all()
    return render(request,"home.html",{"feedbacks" : feedbacks})

def submit_feedback(request):
    if request.method == "POST":
        name = request.POST.get("name")
        message = request.POST.get("message")

        new_feedback = Feedback.objects.create(name=name,message=message)

        return JsonResponse({
            "name": new_feedback.name,
            "message": new_feedback.message
        })
