from django.urls import path
from .views import (
    register_view, login_view, logout_view,
    profile_view, avatar_view,
    add_student_view, remove_student_view,
    assign_quiz_view, unassign_quiz_view,
    student_scores_view,
)

app_name = 'accounts'

urlpatterns = [
    path('register/',                                   register_view,        name='register'),
    path('login/',                                      login_view,           name='login'),
    path('logout/',                                     logout_view,          name='logout'),
    path('profile/',                                    profile_view,         name='profile'),
    path('avatar/',                                     avatar_view,          name='avatar'),
    path('students/add/',                               add_student_view,     name='add_student'),
    path('students/<int:student_pk>/remove/',           remove_student_view,  name='remove_student'),
    path('students/<int:student_pk>/assign/',           assign_quiz_view,     name='assign_quiz'),
    path('students/<int:student_pk>/scores/',           student_scores_view,  name='student_scores'),
    path('assignments/<int:assignment_pk>/remove/',     unassign_quiz_view,   name='unassign_quiz'),
]