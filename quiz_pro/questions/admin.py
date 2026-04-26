from django.contrib import admin
from .models import Question, Answer

#show answers inline
class AnswerInline(admin.TabularInline):
    model = Answer

#attach inline answers to question
class QuestionAdmin(admin.ModelAdmin):
    inlines = [AnswerInline]

#register both models
admin.site.register(Question, QuestionAdmin)
admin.site.register(Answer)