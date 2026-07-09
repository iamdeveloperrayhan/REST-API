from rest_framework import serializers
from .models import BookList
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "email", "password"]
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    
class BookListSerialize(serializers.ModelSerializer):
    class Meta:
        model = BookList
        fields = '__all__'
