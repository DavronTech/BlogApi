from rest_framework.exceptions import ValidationError
from rest_framework import status, serializers
from django.contrib.auth import authenticate
from .models import CustomUser
from rest_framework_simplejwt.tokens import RefreshToken


def validate_username_format(value):
    if not value:
        raise ValidationError({
            'msg': 'Username bo‘sh bo‘lishi mumkin emas',
            'status': status.HTTP_400_BAD_REQUEST
        })

    if value[0].isdigit():
        raise ValidationError({
            'msg': 'Username raqam bilan boshlanmasligi kerak',
            'status': status.HTTP_400_BAD_REQUEST
        })

    if len(value) < 3:
        raise ValidationError({
            'msg': 'Username kamida 3 ta belgidan iborat bo‘lishi kerak',
            'status': status.HTTP_400_BAD_REQUEST
        })

    return value


class SignUpSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)
    conf_password = serializers.CharField(write_only=True)
    id = serializers.IntegerField(read_only=True)
    photo = serializers.ImageField(required=False)

    class Meta:
        model = CustomUser
        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'photo',
            'password',
            'conf_password'
        ]

    def validate_email(self, value):
        if CustomUser.objects.filter(email=value).exists():
            raise ValidationError({
                'msg': 'Bu email bilan foydalanuvchi allaqachon ro‘yxatdan o‘tgan',
                'status': status.HTTP_400_BAD_REQUEST
            })

        return value


    def validate_username(self, value):
        validate_username_format(value)

        if CustomUser.objects.filter(username=value).exists():
            raise ValidationError({
                'msg': 'Bu foydalanuvchi nomi allaqachon band',
                'status': status.HTTP_400_BAD_REQUEST
            })

        return value


    def validate(self, attrs):
        if attrs.get('password') != attrs.get('conf_password'):
            raise ValidationError({
                'msg': 'Kiritilgan parollar bir-biriga mos emas',
                'status': status.HTTP_400_BAD_REQUEST
            })

        return attrs


    def create(self, validated_data):

        validated_data.pop('conf_password')

        password = validated_data.pop('password')

        user = CustomUser(**validated_data)

        user.set_password(password)

        user.save()

        return user


class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


    def validate_username(self, value):
        return validate_username_format(value)


    def validate(self, attrs):

        username = attrs.get('username')
        password = attrs.get('password')

        if not CustomUser.objects.filter(username=username).exists():
            raise ValidationError({
                'msg': 'Bunday foydalanuvchi mavjud emas',
                'status': status.HTTP_400_BAD_REQUEST
            })
        user = authenticate(
            username=username,
            password=password
        )

        if not user:
            raise ValidationError({
                'msg': 'Foydalanuvchi nomi yoki parol noto‘g‘ri',
                'status': status.HTTP_400_BAD_REQUEST
            })

        refresh = RefreshToken.for_user(user)


        attrs['user'] = user
        attrs['refresh'] = str(refresh)
        attrs['access'] = str(refresh.access_token)


        return attrs


    def to_representation(self, instance):

        return {
            'msg': 'Login qilindi',
            'status': status.HTTP_200_OK,

            'user': {
                'id': instance['user'].id,
                'username': instance['user'].username
            },

            'refresh': instance['refresh'],
            'access': instance['access']
        }

class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = CustomUser

        fields = [
            'id',
            'username',
            'first_name',
            'last_name',
            'email',
            'photo'
        ]

        read_only_fields = ['id']


    def validate_email(self, value):

        if CustomUser.objects.filter(email=value).exclude(
            id=self.instance.id
        ).exists():

            raise ValidationError({
                'msg': 'Bu email allaqachon ishlatilmoqda',
                'status': status.HTTP_400_BAD_REQUEST
            })


        return value

    def validate_username(self, value):

        validate_username_format(value)


        if CustomUser.objects.filter(username=value).exclude(
            id=self.instance.id
        ).exists():

            raise ValidationError({
                'msg': 'Bu foydalanuvchi nomi allaqachon band',
                'status': status.HTTP_400_BAD_REQUEST
            })


        return value

    def update(self, instance, validated_data):

        for attr, value in validated_data.items():

            setattr(instance, attr, value)


        instance.save()

        return instance

