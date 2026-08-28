from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.models import User
from rest_framework import serializers


class EmailOrUsernameTokenSerializer(TokenObtainPairSerializer):
    """
    Custom JWT serializer that allows login with either username or email.
    The 'username' field accepts both a username and an email address.
    """
    def validate(self, attrs):
        login_input = attrs.get('username', '')

        # Check if the input looks like an email
        if '@' in login_input:
            try:
                user = User.objects.get(email__iexact=login_input)
                attrs['username'] = user.username  # swap email → username for parent
            except User.DoesNotExist:
                raise serializers.ValidationError(
                    {'username': 'No account found with this email address.'}
                )

        return super().validate(attrs)


class EmailOrUsernameTokenView(TokenObtainPairView):
    serializer_class = EmailOrUsernameTokenSerializer
