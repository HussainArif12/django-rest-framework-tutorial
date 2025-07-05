from rest_framework import viewsets
from .models import Item
from .serializers import ItemSerializer
from rest_framework.decorators import action
from rest_framework.response import Response


class ItemViewSet(viewsets.ModelViewSet):
    lookup_field = "id"
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    # viewsets/items/
    # viewsets/items/<id> wrong
    @action(detail=False, methods=["get"])
    def say_hi(self, request):
        return Response({"message": "Hello from ItemViewSet!"})

    @action(detail=True, methods=["post"])
    def say_hi_id(self, request, id=None):
        """
        Custom action that can be accessed via POST at /viewsets/items/<id>/say_hi_id/
        """
        item = Item.objects.get(pk=id)
        serializer = ItemSerializer(item).data
        if isinstance(serializer, dict):
            return Response(
                {"message": f"Hello from ItemViewSet for item {serializer['name']}!"}
            )
        return Response({"message": f"Hello from ItemViewSet for item {id}!"})


item_list = ItemViewSet.as_view({"get": "list", "post": "create"})
item_detail = ItemViewSet.as_view(
    {"get": "retrieve", "put": "update", "delete": "destroy"}
)
item_custom_action = ItemViewSet.as_view({"get": "say_hi"})
item_custom_action_id = ItemViewSet.as_view({"post": "say_hi_id"})
