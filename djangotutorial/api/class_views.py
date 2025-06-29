from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Item
from .serializers import ItemSerializer
from rest_framework.parsers import JSONParser


class ClassView(APIView):
    def get(self, request):
        return Response({"message": "Hello from ClassView GET!"})

    def post(self, request):
        return Response({"message": "Hello from ClassView POST!"})


class ItemListView(APIView):
    def get(self, request):
        items = Item.objects.all()
        serializer = ItemSerializer(items, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = JSONParser().parse(request)
        serializer = ItemSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


class ItemDetailView(APIView):
    def get_object(self, id):
        try:
            return Item.objects.get(pk=id)

        except Item.DoesNotExist:
            return None

    def get(self, request, id):
        item = self.get_object(id)
        if item is None:
            return Response(status=404)

        serializer = ItemSerializer(item)
        return Response(serializer.data)

    def put(self, request, id):
        item = self.get_object(id)
        if item is None:
            return Response(status=404)

        data = JSONParser().parse(request)
        serializer = ItemSerializer(item, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, id):
        item = self.get_object(id)
        if item is None:
            return Response(status=404)

        item.delete()
        return Response(status=204)
