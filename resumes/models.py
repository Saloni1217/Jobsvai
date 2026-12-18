
from django.db import models
from django.conf import settings


class WebResume(models.Model):

    candidate = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='resumes'
    )

    title = models.CharField(max_length=200)
    resume_file = models.FileField(upload_to='resumes/')
    skills = models.TextField(blank=True)
    experience = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'web_resumes'
