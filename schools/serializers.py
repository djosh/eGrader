from rest_framework import serializers
from .models import School


class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = ['id', 'name', 'country', 'slug', 'premium', 'domain']
        read_only_fields = ['slug']
