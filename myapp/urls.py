from django.urls import path
from myapp import views

urlpatterns = [
    path('', views.home,name='my_home'),
    path('about/', views.about,name='my_about'),
    path('contact/', views.contact,name='my_contact'),
    path('services/',views.services,name='my_services' ),
    path('product',views.product,name='my_product')
]