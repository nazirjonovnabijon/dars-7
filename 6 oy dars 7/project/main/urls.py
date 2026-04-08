from django.urls import path 

from.views import *

urlpatterns = [
    path("" , home , name="home"),
    path("detail/<int:car_id>/" , detail , name='detail'),
    path("brand/<int:brand_id>" , car_by_brand , name="car_by_brand")

]
