from django.shortcuts import render
from .models import Question
from django.http import HttpResponse


def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html", context)



def detail(request, question_id):
    return HttpResponse(f"Bu {question_id} nömrəli sualdır.")

def results(request, question_id):
    return HttpResponse(f"{question_id} sualının nəticələri.")

def vote(request, question_id):
    return HttpResponse(f"{question_id} sualına səs verirsiniz.")

