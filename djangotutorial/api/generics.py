from .models import Item
from .serializers import ItemSerializer
from rest_framework import generics


class ItemListGenericView(generics.ListCreateAPIView):
    """
    Generic view for listing and creating items.
    """

    queryset = Item.objects.all()
    serializer_class = ItemSerializer


class ItemDetailGenericView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    lookup_field = "id"
