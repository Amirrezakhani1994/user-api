from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User
from .serializers import UserSerializer
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator


class UserListView(APIView):
    @method_decorator(cache_page(60 * 15))  # کش برای ۱۵ دقیقه
    def get(self, request):
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)
