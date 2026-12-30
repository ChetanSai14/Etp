from django.contrib import admin
from django.urls import path, re_path
from myapp import views
urlpatterns = [
    path("admin/", admin.site.urls),
    re_path(r"^orders/(?P<order_id>\d+)/$", views.order_detail, name="order-detail"),
    path("reserve/<int:restaurant_id>/", views.reserve, name="reserve"),
]

