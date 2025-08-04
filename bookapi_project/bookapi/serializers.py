from rest_framework import serializers
from .models import Bookapi

class BookapiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bookapi
        fields = '__all__'
