
from django.db import models
from django.conf import settings


class WebCompany(models.Model):

    class Meta:
        db_table = 'web_companies'

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='companies'
    )

    company_name = models.CharField(max_length=200)

    email = models.EmailField(unique=True)

    phone = models.CharField(max_length=15, blank=True)

    website = models.URLField(blank=True)

    address = models.TextField(blank=True)

    description = models.TextField(blank=True)

    logo = models.ImageField(
        upload_to='company_logos/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.company_name
