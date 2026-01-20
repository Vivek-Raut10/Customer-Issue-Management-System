
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Complaint, ComplaintSource

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ('username','password','is_staff')

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class ComplaintSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComplaintSource
        fields = '__all__'

class ComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = '__all__'
        read_only_fields = ('customer','assigned_to','status')
