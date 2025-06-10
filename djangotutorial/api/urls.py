from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
    path("post", views.index_post),
    path("items", views.get_all_items),
    path("items/create", views.create_item),
    path("items/<int:id>", views.update_or_delete_item)
    #items/1 items/2 items/3 etc.
]