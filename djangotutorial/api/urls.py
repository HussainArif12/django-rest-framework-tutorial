from django.urls import path
from django.urls import include
from rest_framework.routers import DefaultRouter
from . import views
from . import class_views
from . import mixin_views  
from . import generic_views 
from . import view_sets


urlpatterns = [
    path("", views.index),
    path("post", views.index_post),
    path("items", views.get_all_items),
    path("items/create", views.create_item),
    path("items/<int:id>", views.update_or_delete_item),
    path("class", class_views.ClassView.as_view()),
    path("class/items", class_views.ItemListView.as_view()),
    path("class/items/<int:id>", class_views.ItemDetailView.as_view()),
    path("mixin/items", mixin_views.ItemListMixin.as_view()),  # Mixin view for listing and creating items
    path("mixin/items/<int:id>", mixin_views.ItemDetailMixin.as_view()),  
    path("generics/items/", generic_views.ItemListGeneric.as_view()),  # Generic view for listing and creating items
    path("generics/items/<int:id>/", generic_views.ItemDetailGeneric.as_view()),  # Generic view for retrieving, updating, and deleting items
    path("viewsets/items/", view_sets.item_list, name='item-list'),
    path("viewsets/items/say_hi", view_sets.item_list, name='item-list-say-hi'),  # ViewSet for listing items
    path("viewsets/items/<int:id>/", view_sets.item_detail, name='item-detail'),  # ViewSet for retrieving a specific item
    path("viewsets/items/<int:id>/say_hi_item", view_sets.item_detail_say_hi, name='item-list-say-hi-item'),  # ViewSet for retrieving a specific item
    path("viewsets/items/create/", view_sets.item_create, name='item-create'),
    path("viewsets/items/create/<int:id>/", view_sets.item_create, name='item-create'),  # ViewSet for creating, updating, and deleting items
    #items/1 items/2 items/3 etc.
]

router = DefaultRouter()
router.register(r'viewsets', view_sets.ItemViewSet, basename='item')
router.register(r'write', view_sets.SecondItemWriteViewSet, basename='write')

urlpatterns = [
    path('', include(router.urls)),  # Include the router URLs
]
