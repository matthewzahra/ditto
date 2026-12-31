from drf_spectacular.utils import extend_schema
from rest_framework.decorators import api_view
from ditto.core.http_handling import api_response, validate, ApiResponseSerializer
from location_tracker.serializers import LocationPointTypeSerializer, LocationPointSerializer
from location_tracker.models import LocationPoint

def record_location():
	...

def delete_location():
	...

def edit_location():
	...

'''
Get all location points of a specific type for a given user.
'''
@extend_schema(
	tags=['locationTracker'],
	request=LocationPointTypeSerializer,
	response=ApiResponseSerializer
)
@api_view(['GET'])
def get_locations(request):
	data = validate(LocationPointTypeSerializer, request.query_params)
	locationType = data.get("locationType")
	user = request.user

	points = LocationPoint.filter(user=user, locationType=locationType)
	serializer = LocationPointSerializer(points)

	return api_response(True, data=serializer.data)