from django.db import models

class Preference(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Attraction(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='attractions/')
    category = models.ForeignKey(Preference, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.name

    @property
    def type_name(self):
        return "Attraction"

class Business(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='businesses/')
    category = models.ForeignKey(Preference, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

    @property
    def type_name(self):
        return "Business"
