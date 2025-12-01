from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model
User = get_user_model()
from rest_framework_simplejwt.exceptions import AuthenticationFailed
from rest_framework import serializers
class EmailOrUsernameTokenObtainPairSerializer(TokenObtainPairSerializer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['login'] = serializers.CharField(required=False, help_text='Username or email')
        self.fields['email'] = serializers.CharField(required=False)
        self.fields['username'] = serializers.CharField(required=False)

    def validate(self, attrs):
        login = attrs.get('login', None)
        email = attrs.get('email', None)
        username = attrs.get('username', None)
        password = attrs.get('password')

        identifier = login or email or username
        if not identifier or not password:
            raise AuthenticationFailed('Must include either "login", "email", or "username" and "password".')

        user = None
        if username:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                pass
        if user is None and email:
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                pass
        if user is None and login:
            # Try login as username first, then as email
            try:
                user = User.objects.get(username=login)
            except User.DoesNotExist:
                try:
                    user = User.objects.get(email=login)
                except User.DoesNotExist:
                    pass
        if user is None:
            raise AuthenticationFailed('No active account found with the given credentials')

        credentials = {
            'username': user.username,
            'password': password
        }
        user = authenticate(**credentials)
        if user is None:
            raise AuthenticationFailed('No active account found with the given credentials')

        refresh = self.get_token(user)
        data = {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }
        return data
