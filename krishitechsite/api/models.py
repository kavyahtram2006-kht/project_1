from django.db import models
from django.contrib.auth.models import User

class Crop(models.Model):
    name = models.CharField(max_length=100, unique=True)
    categories = models.JSONField(default=list)
    soil = models.JSONField(default=list)
    climate = models.JSONField(default=list)
    districts = models.JSONField(default=list)
    water = models.JSONField(default=list)
    season = models.CharField(max_length=100)
    months = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def to_dict(self):
        return {
            "crop": self.name,
            "categories": self.categories,
            "soil": self.soil,
            "climate": self.climate,
            "districts": self.districts,
            "water": self.water,
            "season": self.season,
            "months": self.months
        }

class Farmer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, unique=True)
    rtc = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.first_name} ({self.rtc})"

class Sale(models.Model):
    crop = models.CharField(max_length=100)
    quantity = models.FloatField()
    location = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.quantity}kg of {self.crop} at {self.location}"
