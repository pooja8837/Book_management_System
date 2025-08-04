
from rest_framework.views import APIView   
from rest_framework.response import Response
from .serializers import BookapiSerializer   
from .models import Bookapi

class BookViewSet(APIView):
    def get(self, request):
        books = Bookapi.objects.all()
        serializer = BookapiSerializer(books, many=True)
        return Response(serializer.data)
