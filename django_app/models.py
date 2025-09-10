from django.db import models
from django.utils import timezone as dtz


class TestTable(models.Model):
    name = models.CharField(max_length=100)
    attribute1=models.CharField(max_length=100)
    attribute2=models.CharField(max_length=100)
    created_at = models.DateTimeField(default=dtz.now)
    def __str__(self):
        return self.name