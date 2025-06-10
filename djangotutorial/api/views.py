from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.parsers import JSONParser
from .models import Item
from .serializers import ItemSerializer
# Create your views here.

@api_view(["GET"])
def index(request):
    return Response({"message": "Goodbye, world!"})

@api_view(["POST"])
def index_post(request):
    return Response({"message": "A post request was made!"})

@api_view(["GET"])
def get_all_items(request):
    items = Item.objects.all()
    serializer = ItemSerializer(items, many=True)
    return JsonResponse(serializer.data, safe=False)

@api_view(["POST"])
def create_item(request):
    data = JSONParser().parse(request)
    serializer = ItemSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@api_view(["PUT", "DELETE"])
def update_or_delete_item(request, id):
    try:
        item = Item.objects.get(pk=id)
    except Item.DoesNotExist:
        return Response(status=404)

    if request.method == "PUT":
        data = JSONParser().parse(request)
        serializer = ItemSerializer(item, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == "DELETE":
        item.delete()
        return Response(status=204)