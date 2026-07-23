from rest_framework import serializers
from .models import TestModel

class TestModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestModel
        fields = '__all__'

    def validate_id(self, value):
        if value <= 0:
            raise serializers.ValidationError("ID must be a positive integer.")
        return value