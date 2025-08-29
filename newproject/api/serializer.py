
from rest_framework import serializers
from .models import mall_users

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = mall_users
        fields = '__all__'