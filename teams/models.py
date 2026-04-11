from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=255)
    logo = models.URLField(max_length=600)
    coach_name = models.CharField(max_length=255)
    stadium = models.CharField(max_length=100)
    about = models.TextField()

    color_1 = models.CharField(max_length=200)
    color_2 = models.CharField(max_length=200)
    color_3 = models.CharField(max_length=200)

    def __str__(self):
        return self.name