from rest_framework import serializers
from .models import SchoolSession


class SchoolSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolSession
        fields = ['id', 'school', 'name', 'start_date', 'end_date', 'holidays']
        read_only_fields = ['school']
