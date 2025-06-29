from django.urls import path
from . import views
from . import class_views
from . import mixin_views
from . import generics

urlpatterns = [
    path("", views.index),
    path("post", views.index_post),
    path("items", views.get_all_items),
    path("items/create", views.create_item),
    path("items/<int:id>", views.update_or_delete_item),
    path("class", class_views.ClassView.as_view()),  # Class-based view for /class
    path(
        "class/items", class_views.ItemListView.as_view()
    ),  # Class-based view for /class/items
    path(
        "class/items/<int:id>", class_views.ItemDetailView.as_view()
    ),  # Class-based view for
    path(
        "mixin/items", mixin_views.ItemListMixin.as_view()
    ),  # Mixin view for /mixin/items
    path(
        "mixin/items/<int:id>", mixin_views.ItemDetailMixin.as_view()
    ),  # Mixin view for /mixin/items/<pk>
    path(
        "generics/items", generics.ItemListGenericView.as_view()
    ),  # Generic view for /generics/items
    path(
        "generics/items/<int:id>", generics.ItemDetailGenericView.as_view()
    ),  # Generic view for /generics/items/<pk>
    # items/1 items/2 items/3 etc.
]
