from rest_framework import viewsets
from rest_framework import mixins
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Item
from .serializers import ItemSerializer


class ItemViewSet(viewsets.ReadOnlyModelViewSet):
    """
    A simple ViewSet for listing or retrieving items.
    """
    lookup_field = 'id'  # Use 'id' instead of 'pk' for URL lookups
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


    @action(detail=False, methods=["post"])
    def say_hi(self, request,id=None, *args, **kwargs):
        """
        A custom action that can be accessed via a GET request.
        """
        # This action does not return any data, just an empty response
        return Response({"message": "Hi!"})
    
    @action(detail=True, methods=["get"])
    def say_hi_item(self, request, id=None, *args, **kwargs):
        """
        A custom action that can be accessed via a GET request for a specific item.
        """
        # This action does not return any data, just an empty response
        item = Item.objects.get(pk=id)  # Get the item instance based on the provided id
        serializer = ItemSerializer(item).data
        if isinstance(serializer, dict):
            # If the serializer returns a dictionary, we can access its fields directly
            return Response({"message": f"Hi item {serializer["name"]} of id {serializer["id"]}!"})
      # Print the 'name' field from the serialized data
        # Access the 'name' field from the serialized data
        return Response({"message": "An error occurred while retrieving the item."})
# viewset for creating, updating , deleting and viewing items
class ItemWriteViewSet(viewsets.ModelViewSet):
    """
    A ViewSet for creating, updating, and deleting items.
    """
    lookup_field = 'id'  # Use 'id' instead of 'pk' for URL lookups
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

## Custom viewset only for writing
class CustomItemWriteViewSet(mixins.CreateModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    """
    A custom ViewSet for creating, updating, and deleting items.
    """
    lookup_field = 'id'  # Use 'id' instead of 'pk' for URL lookups

class SecondItemWriteViewSet(CustomItemWriteViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer


item_list = ItemViewSet.as_view({'get': 'list', 'post':'say_hi'})
item_detail = ItemViewSet.as_view({'get': 'retrieve'})
item_detail_say_hi = ItemViewSet.as_view({'get': 'say_hi_item'})
#item_create = ItemWriteViewSet.as_view({'post': 'create', 'put':'update', 'delete': 'destroy'})
item_create = SecondItemWriteViewSet.as_view({'post': 'create', 'put':'update', 'delete': 'destroy'})

