from django.urls import path

from .views import (
    ProductListView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
)

urlpatterns = [

    path("",ProductListView.as_view(),name="products"),
    path("create/",ProductCreateView.as_view(),name="create-product"),
    path("<int:pk>/update/", ProductUpdateView.as_view(), name="update-product"),
    path("<int:pk>/delete/", ProductDeleteView.as_view(), name="delete-product"),

]