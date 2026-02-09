from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("add/", views.create_listing, name="create_listing"),
    path("update_listing/<str:id>/", views.update_listing, name="update_listing"),
    path("delete_listing/<str:id>/", views.delete_listing, name="delete_listing"),
    path("<str:id>/", views.listing_detail, name="listing_detail"),
]
