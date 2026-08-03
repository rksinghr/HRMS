from . import views
from django.urls import path
from .views import (empProfile_view
, empList_view
, profileDetail_view
)

urlpatterns = [
    path("profile/<uuid:uuid>/", profileDetail_view, name="editProfile"),
    path('empProfile', empProfile_view, name='myProfile'),
    path('empList/', empList_view, name='employeeList'),
    ]