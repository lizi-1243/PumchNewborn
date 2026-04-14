from django.contrib.auth.models import Group, Permission
from django.contrib.auth.hashers import make_password
from rest_framework import serializers
from .models import Hospital, User


class HospitalSerializer(serializers.ModelSerializer):
    """医院序列化"""
    class Meta:
        model = Hospital
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    """用户序列化"""
    password = serializers.CharField(write_only=True, required=False)
    hospital = serializers.CharField(source="hospital.name", read_only=True)
    hospital_id = serializers.IntegerField()
    full_name = serializers.CharField(read_only=True)
    role = serializers.CharField()

    def create(self, validated_data):
        validated_data["password"] = make_password(validated_data["password"])
        return super().create(validated_data)

    class Meta:
        model = User
        fields = '__all__'


class GroupSerializer(serializers.ModelSerializer):
    """组序列化"""
    class Meta:
        model = Group
        fields = '__all__'


class PermissionSerializer(serializers.ModelSerializer):
    """权限序列化"""
    class Meta:
        model = Permission
        fields = '__all__'
