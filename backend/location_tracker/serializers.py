from rest_framework import serializers
from location_tracker.models import LocationPoint

#######
# INPUT
#######

class LocationPointTypeSerializer(serializers.Serialzer):
	locationType = serializers.ChoiceField(
		choices=LocationPoint.Location.choices
	)

########
# OUTPUT
########
class LocationPointSerializer(serializers.ModelSerializer):
	class Meta:
		model = LocationPoint
		fields = [
			"id",
			"locationType",
			"longitude",
			"latitude",
			"dateTime"
		]