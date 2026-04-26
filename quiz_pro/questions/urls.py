from django.urls import path
from .views import quiz_take_view

app_name = 'questions'

urlpatterns = [
    path('<int:pk>/take/', quiz_take_view, name='take'),
]