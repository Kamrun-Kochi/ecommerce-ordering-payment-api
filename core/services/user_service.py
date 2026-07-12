from apps.users.serializers import RegisterSerializer


class UserService:

    @staticmethod
    def register(data):
        serializer = RegisterSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        return serializer.save()