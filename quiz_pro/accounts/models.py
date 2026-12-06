from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class UserProfile(models.Model):
    user       = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar     = models.CharField(max_length=50, default='Ditto.png')
    is_teacher = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username}'s profile"

# update UserProfile when User is saved
@receiver(post_save, sender=User)
def create_or_save_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
    else:
        instance.profile.save()

#tracks students to teacher/parent
class StudentRelationship(models.Model):
    """Links a teacher/parent to a student/child."""
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='students')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='teachers')
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('teacher', 'student')

    def __str__(self):
        return f"{self.teacher.username} → {self.student.username}"

#assigned quizzes
class Assignment(models.Model):
    """A quiz assigned by a teacher/parent to a student/child."""
    assigned_by     = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assignments_given')
    assigned_to     = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assignments_received')
    quiz            = models.ForeignKey('quizzes.Quiz', on_delete=models.CASCADE, related_name='assignments')
    created         = models.DateTimeField(auto_now_add=True)
    completed       = models.BooleanField(default=False)
    completed_score = models.FloatField(null=True, blank=True)

    class Meta:
        unique_together = ('assigned_by', 'assigned_to', 'quiz')

    def __str__(self):
        return f"{self.assigned_by.username} → {self.assigned_to.username}: {self.quiz.name}"