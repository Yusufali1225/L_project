from django.db import models

class About(models.Model):
    way = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)

    def __str__(self):
        return self.way
