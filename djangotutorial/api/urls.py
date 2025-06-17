from django.urls import path
from . import views
from . import class_views
from . import mixin_views  
from . import generic_views 
from rest_framework.urlpatterns import format_suffix_patterns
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
    #items/1 items/2 items/3 etc.
]

urlpatterns = format_suffix_patterns(urlpatterns) #unnecessary