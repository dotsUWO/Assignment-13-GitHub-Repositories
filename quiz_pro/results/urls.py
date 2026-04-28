from django.urls import path
from .views import results_view, scores_view

app_name = 'results'

urlpatterns = [
    path('', results_view, name='results'),
    path('scores/', scores_view, name='scores'),
]