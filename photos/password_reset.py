from django.contrib.auth import get_user_model
User = get_user_model()
from django.core.mail import send_mail
from django.utils.crypto import get_random_string
from rest_framework import serializers, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.conf import settings

RESET_CODE_LENGTH = 6

class PasswordResetRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()

class PasswordResetConfirmSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=RESET_CODE_LENGTH)
    new_password = serializers.CharField(write_only=True)

# In-memory store for reset codes (for demo; use a model or cache in production)
RESET_CODES = {}

class PasswordResetRequestView(APIView):
    permission_classes = []
    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'detail': 'If the email exists, a reset code will be sent.'}, status=status.HTTP_200_OK)
        code = get_random_string(RESET_CODE_LENGTH, allowed_chars='0123456789')
        RESET_CODES[email] = code
        send_mail(
            'Your Password Reset Code',
            f'Your password reset code is: {code}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=True,
        )
        return Response({'detail': 'If the email exists, a reset code will be sent.'}, status=status.HTTP_200_OK)

class PasswordResetConfirmView(APIView):
    permission_classes = []
    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        code = serializer.validated_data['code']
        new_password = serializer.validated_data['new_password']
        if RESET_CODES.get(email) != code:
            return Response({'detail': 'Invalid reset code.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            user = User.objects.get(email=email)
            user.set_password(new_password)
            user.save()
            RESET_CODES.pop(email, None)
            return Response({'detail': 'Password has been reset.'}, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'detail': 'User not found.'}, status=status.HTTP_400_BAD_REQUEST)
