from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        # Force all web-based registrations to be 'user'
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role='user' 
        )
        return user

class Profileserializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fiealds = '__all__'    