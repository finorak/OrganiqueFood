from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=50)
    img = models.ImageField(upload_to="media")
    desription = models.TextField()

    def __str__(self):
        return self.title