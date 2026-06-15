from django.db import models

class URLCheck(models.Model):
    url = models.URLField()
    prediction = models.CharField(max_length=20)
    checked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.url} - {self.prediction}"