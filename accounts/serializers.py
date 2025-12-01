
from djoser.serializers import UserSerializer, UserCreateSerializer as BaseUserCreateSerializer
from django.contrib.auth import get_user_model
from rest_framework import serializers

class UserCreateSerializer(BaseUserCreateSerializer):
	full_name = serializers.CharField(write_only=True, required=False)

	class Meta(BaseUserCreateSerializer.Meta):
		model = get_user_model()
		fields = ('id', 'username', 'email', 'password', 'full_name')

	def create(self, validated_data):
		full_name = validated_data.pop('full_name', '')
		if full_name:
			parts = full_name.split(' ', 1)
			validated_data['first_name'] = parts[0]
			if len(parts) > 1:
				validated_data['last_name'] = parts[1]
		return super().create(validated_data)
