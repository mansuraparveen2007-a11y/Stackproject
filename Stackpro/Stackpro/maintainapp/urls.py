from django.urls import path
from maintainapp import views

urlpatterns=[
    path("", views.add_product, name="add_product"),
    path("show/", views.show_products, name="show_products"),
    path("update/<str:id>/", views.update_product, name="update_product"),
    path("delete/<str:id>/", views.delete_product, name="delete_product"),

]