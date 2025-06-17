from .models import Item
from .serializers import ItemSerializer
from rest_framework import generics

class ItemListGeneric(generics.ListCreateAPIView):
    queryset = Item.objects.all()  # List of items in the database
    serializer_class = ItemSerializer  # Serializer to convert the model to JSON

class ItemDetailGeneric(generics.RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    lookup_field = 'id'  # Default is 'pk', but we want to use 'id' for our URLs
