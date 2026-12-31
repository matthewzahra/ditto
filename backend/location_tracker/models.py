from django.db import models
from django.conf import settings

LOCATION_TYPES = []

class LocationPoint(models.Model):
	class Location(models.TextChoices):
		TOILET = "TOILET", "Toilet"

	# User that owns a given location point.
	user = models.ForeignKey(
		to=settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name="location"
	)

	locationType = models.CharField(
		max_length=20,
		choices=Location.choices
	)

	latitude = models.FloatField()
	longitude = models.FloatField()

	dateTime = models.DateField()