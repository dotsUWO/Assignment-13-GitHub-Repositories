from django.urls import path
from .views import QuizListView, quiz_detail_view

app_name = 'quizzes'

urlpatterns = [
    path('', QuizListView.as_view(), name='list'),
    path('<int:pk>/', quiz_detail_view, name='detail'),
]